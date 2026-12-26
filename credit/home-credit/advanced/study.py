"""Historical audit and separate, paired LightGBM experiment. No customer exports."""

import json
from pathlib import Path
import numpy as np
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    log_loss,
)
from scipy.special import expit

ROOT = Path(__file__).resolve().parents[1]
def add_v3_features(frame):
    data = frame.copy()
    if set(EXT).issubset(data):
        for op in ["mean", "min", "max"]:
            data["V3_EXT_SOURCE_" + op.upper()] = data[EXT].agg(op, axis=1)
        data["V3_EXT_SOURCE_2_x_EXT_SOURCE_3"] = data[EXT[1]] * data[EXT[2]]
    for name, num, den in [
        ("ANNUITY_CREDIT", "AMT_ANNUITY", "AMT_CREDIT"),
        ("GOODS_CREDIT", "AMT_GOODS_PRICE", "AMT_CREDIT"),
        ("CREDIT_INCOME", "AMT_CREDIT", "AMT_INCOME_TOTAL"),
    ]:
        data["V3_" + name + "_RATIO"] = data[num] / data[den].replace(0, np.nan)
    if "V3_EXT_SOURCE_MEAN" in data:
        data["V3_EXT_MEAN_X_CREDIT_BURDEN"] = (
            data.V3_EXT_SOURCE_MEAN * data.V3_ANNUITY_CREDIT_RATIO
        )
    return data


EXT = ["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]
BASE = [
    "AMT_CREDIT",
    "AMT_INCOME_TOTAL",
    "AMT_ANNUITY",
    "AMT_GOODS_PRICE",
    "DAYS_BIRTH",
    "DAYS_EMPLOYED",
    "CNT_CHILDREN",
]


def history():
    def read(name):
        return pd.read_csv(ROOT / "outputs/final" / (name + ".csv"))

    bands = read("decision_bands")
    if bands.customers.sum() != 61504 or bands.defaults.sum() != 5763:
        raise ValueError("Reconcile model card")
    rows = []
    for r in bands.itertuples():
        n, k = r.customers, r.defaults
        p = k / n
        z = 1.96
        c = (p + z * z / (2 * n)) / (1 + z * z / n)
        d = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
        rows.append(
            dict(
                band=r.presentation_label,
                n=n,
                events=k,
                rate=p,
                score=r.avg_score,
                lower=c - d,
                upper=c + d,
            )
        )
    features = read("shap_importance").merge(
        read("psi_feature_summary"), on="feature", validate="one_to_one"
    )
    return dict(
        bands=rows,
        weighted_abs_gap=sum(abs(r["events"] - r["score"] * r["n"]) for r in rows)
        / 61504,
        overlap=features.sort_values("psi_fit_vs_validation", ascending=False).to_dict(
            "records"
        ),
        scores=read("psi_summary").psi.tolist(),
        models=read("model_comparison")[
            ["model_name", "roc_auc", "brier_score", "log_loss"]
        ]
        .head(4)
        .to_dict("records"),
    )


def sample():
    rng = np.random.default_rng(42)
    n = 8000
    x = pd.DataFrame(rng.uniform(0.05, 0.95, (n, 3)), columns=EXT)
    x["AMT_INCOME_TOTAL"] = rng.lognormal(12, 0.4, n)
    x["AMT_CREDIT"] = rng.lognormal(13, 0.55, n)
    x["AMT_GOODS_PRICE"] = x.AMT_CREDIT * 0.95
    x["AMT_ANNUITY"] = x.AMT_CREDIT / 18
    x["DAYS_BIRTH"] = -rng.integers(7300, 24000, n)
    x["DAYS_EMPLOYED"] = -rng.integers(10, 4000, n)
    x["CNT_CHILDREN"] = rng.integers(0, 4, n)
    x["CODE_GENDER"] = rng.choice(["F", "M"], n)
    x["TARGET"] = rng.binomial(
        1,
        expit(
            -2.4 + 5 * (0.5 - x.EXT_SOURCE_2) + 0.14 * x.AMT_CREDIT / x.AMT_INCOME_TOTAL
        ),
    )
    return x.iloc[:4800], x.iloc[4800:6400], x.iloc[6400:]


def matrices(parts, include):
    # Restrict inputs before deriving ratios so no external-score proxy survives ablation.
    cols = BASE + (EXT if include else [])
    out = []
    for part in parts:
        x = add_v3_features(part[cols].copy()).replace([np.inf, -np.inf], np.nan)
        x.loc[x.DAYS_EMPLOYED == 365243, "DAYS_EMPLOYED"] = np.nan
        if not include and any("EXT_" in c for c in x):
            raise ValueError("External-score lineage")
        out.append(x)
    return out


def metrics(y, p):
    return dict(
        auc=roc_auc_score(y, p),
        ap=average_precision_score(y, p),
        brier=brier_score_loss(y, p),
        logloss=log_loss(y, p),
    )


def compare(parts, reps):
    train, cal, val = parts
    y = val.TARGET.to_numpy()
    predictions = []
    results = {}
    for include in [True, False]:
        a, b, c = matrices(parts, include)
        m = LGBMClassifier(
            n_estimators=100,
            num_leaves=15,
            learning_rate=0.05,
            random_state=42,
            n_jobs=2,
            verbosity=-1,
        ).fit(a, train.TARGET)
        raw = m.predict(c, raw_score=True)
        lr = LogisticRegression(C=1000).fit(
            m.predict(b, raw_score=True)[:, None], cal.TARGET
        )
        p = lr.predict_proba(raw[:, None])[:, 1]
        predictions.append(p)
        s = m.predict(c, pred_contrib=True)
        np.testing.assert_allclose(s.sum(axis=1), raw, atol=1e-7)
        stability = {}
        for col in a:
            edges = np.unique(a[col].dropna().quantile(np.arange(1, 10) / 10))

            def freq(v):
                bins = np.where(v.isna(), len(edges) + 1, np.searchsorted(edges, v))
                return (np.bincount(bins, minlength=len(edges) + 2) + 0.5) / (
                    len(v) + 0.5 * (len(edges) + 2)
                )

            u, v = freq(a[col]), freq(c[col])
            stability[col] = float(((v - u) * np.log(v / u)).sum())
        results["with_ext" if include else "without_ext"] = dict(
            raw=metrics(y, expit(raw)),
            platt=metrics(y, p),
            psi=stability,
            mean_abs_shap=dict(zip(c.columns, abs(s[:, :-1]).mean(axis=0))),
        )
    rng = np.random.default_rng(123)
    groups = [np.flatnonzero(y == j) for j in [0, 1]]
    draws = []
    for _ in range(reps):
        idx = np.concatenate([rng.choice(g, len(g)) for g in groups])
        draws.append([roc_auc_score(y[idx], p[idx]) for p in predictions])
    draws = np.array(draws)
    results["paired_auc_delta_95"] = np.quantile(
        draws[:, 0] - draws[:, 1], [0.025, 0.975]
    ).tolist()
    results["replicates"] = reps
    results["groups"] = {}
    flagged = np.zeros(len(y), bool)
    flagged[np.argsort(-predictions[0], kind="stable")[: len(y) // 5]] = True
    for label in ["F", "M"]:
        mask = val.CODE_GENDER.eq(label).fillna(False).to_numpy(dtype=bool)
        pos = mask & (y == 1)
        neg = mask & (y == 0)
        if min(pos.sum(), neg.sum()) >= 20:
            results["groups"][label] = dict(
                n=int(mask.sum()),
                review=flagged[mask].mean(),
                tpr=flagged[pos].mean(),
                fpr=flagged[neg].mean(),
            )
    return results


if __name__ == "__main__":
    data = dict(history=history(), experiment=compare(sample(),500), population="synthetic")
    Path("report.json").write_text(json.dumps(data,allow_nan=False,indent=2)+"\n")
