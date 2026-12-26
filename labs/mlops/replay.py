"""Synthetic release rehearsal. Run in an isolated working directory."""

from pathlib import Path
import os
import json
import hashlib
import tempfile
from datetime import datetime, timezone
from functools import lru_cache
import numpy as np
from catboost import CatBoostClassifier, Pool
from sklearn.metrics import roc_auc_score, brier_score_loss
from scipy.special import expit
from mlflow import MlflowClient
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

NAME = "CRD-PI-Synthetic"


class Inputs(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, strict=True)
    dti: float = Field(ge=0, le=1)
    utilization: float = Field(ge=0, le=1)
    delinquencies: int = Field(ge=0, le=25)


COLS = list(Inputs.model_fields)


def sample(seed, n, stress=False):
    rng = np.random.default_rng(seed)
    x = np.column_stack(
        [rng.beta(2, 4, n), rng.beta(5 if stress else 2, 3, n), rng.poisson(0.5, n)]
    )
    y = rng.binomial(1, expit(-4 + 2 * x[:, 0] + 3 * x[:, 1] + 0.6 * x[:, 2]))
    return x, y


def drift(a, b):
    cuts = np.unique(np.quantile(a, np.arange(1, 10) / 10))

    def freq(x):
        counts = np.bincount(np.searchsorted(cuts, x), minlength=len(cuts) + 1) + 0.5
        return counts / counts.sum()

    p, q = freq(a), freq(b)
    return float(((q - p) * np.log(q / p)).sum())


def gate(metrics, base=None):
    return bool(
        metrics["auc"] >= 0.65
        and metrics["psi"] < 0.2
        and (
            not base
            or (
                metrics["auc"] >= base["auc"] - 0.01
                and metrics["brier"] <= base["brier"] + 0.002
            )
        )
    )


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Registry:
    def __init__(self, path):
        self.path = Path(path).resolve()
        self.path.mkdir(exist_ok=True, parents=True)
        uri = "sqlite:///" + str(self.path / "registry.db")
        self.client = MlflowClient(tracking_uri=uri, registry_uri=uri)
        if not self.client.search_registered_models(filter_string=f"name = '{NAME}'"):
            self.client.create_registered_model(NAME)

    def alias(self, name):
        return self.client.get_registered_model(NAME).aliases.get(name)

    def load(self, v):
        meta = self.client.get_model_version(NAME, str(v))
        file = Path(meta.source) / "model.cbm"
        if digest(file) != meta.tags["sha256"]:
            raise ValueError("Checksum mismatch")
        m = CatBoostClassifier()
        m.load_model(str(file))
        return m, json.loads(meta.tags["metrics"])

    def train(self, seed, stress=False):
        x, y = sample(seed, 6000)
        test, target = sample(990, 3000)
        batch, _ = sample(991, 3000, stress)
        model = CatBoostClassifier(
            iterations=50,
            depth=4,
            random_seed=seed,
            verbose=False,
            allow_writing_files=False,
            thread_count=2,
        )
        model.fit(Pool(x, y, feature_names=COLS))
        pred = lambda z: model.predict_proba(z, thread_count=2)[:, 1]
        p = pred(test)
        metrics = dict(
            auc=roc_auc_score(target, p),
            brier=brier_score_loss(target, p),
            psi=drift(pred(x), pred(batch)),
        )
        folder = Path(tempfile.mkdtemp(dir=self.path))
        file = folder / "model.cbm"
        model.save_model(str(file))
        run = self.client.create_run("0")
        rid = run.info.run_id
        self.client.log_param(rid, "seed", str(seed))
        self.client.log_param(rid, "stress", str(stress))
        for key, val in metrics.items():
            self.client.log_metric(rid, key, float(val))
        self.client.set_terminated(rid)
        v = self.client.create_model_version(
            NAME,
            str(folder),
            run_id=rid,
            tags={
                "metrics": json.dumps(metrics),
                "sha256": digest(file),
                "scope": "synthetic only",
            },
        ).version
        self.client.set_registered_model_alias(NAME, "candidate", v)
        return v, metrics

    def release(self, v, reviewer, rollback=False):
        if not reviewer.strip():
            raise ValueError("Reviewer required")
        current = self.alias("champion")
        if v != self.alias("previous" if rollback else "candidate") or v == current:
            raise ValueError("Stale version")
        _, metrics = self.load(v)
        base = self.load(current)[1] if current and not rollback else None
        if not gate(metrics, base):
            raise ValueError("Hold for investigation")
        if current:
            self.client.set_registered_model_alias(NAME, "previous", current)
        self.client.set_registered_model_alias(NAME, "champion", v)
        if self.alias("candidate") == v:
            self.client.delete_registered_model_alias(NAME, "candidate")
        with (self.path / "audit.jsonl").open("a") as f:
            f.write(
                json.dumps(
                    dict(
                        time=datetime.now(timezone.utc).isoformat(),
                        reviewer=reviewer,
                        old=current,
                        new=v,
                        rollback=rollback,
                        metrics=metrics,
                    )
                )
                + "\n"
            )


@lru_cache
def registry():
    return Registry(os.getenv("LAB_STORE", ".store"))


app = FastAPI(title="CRD.PI synthetic lab")


@app.get("/health")
def health():
    return dict(scope="synthetic", champion=registry().alias("champion"))


@app.post("/score")
def score(row: Inputs):
    reg = registry()
    v = reg.alias("champion")
    if not v:
        raise HTTPException(503, "No approved version")
    m, _ = reg.load(v)
    pool = Pool([[row.model_dump()[k] for k in COLS]], feature_names=COLS)
    s = m.get_feature_importance(pool, type="ShapValues", thread_count=2)[0]
    p = m.predict_proba(pool, thread_count=2)[0, 1]
    if not np.isclose(expit(s.sum()), p):
        raise HTTPException(503, "Attribution mismatch")
    return dict(
        version=v,
        synthetic=True,
        probability=float(p),
        base_logit=float(s[-1]),
        contributions=dict(zip(COLS, s[:-1])),
        risk_drivers=[COLS[i] for i in np.argsort(-s[:-1]) if s[i] > 0],
    )


def replay():
    with tempfile.TemporaryDirectory() as tmp:
        r = Registry(tmp)
        a, first = r.train(41)
        r.release(a, "simulation")
        b, second = r.train(42)
        r.release(b, "simulation")
        _, stressed = r.train(43, True)
        if gate(stressed, second):
            raise ValueError("Expected stress hold")
        r.release(a, "simulation", True)
        return dict(
            initial=first,
            challenger=second,
            stress=stressed,
            restored=r.alias("champion") == a,
        )


if __name__ == "__main__":
    measured = replay()
    expected = json.loads(Path(__file__).with_name("report.json").read_text())[
        "simulation"
    ]
    assert measured["restored"]
    for arm in ("initial", "challenger", "stress"):
        for key, value in measured[arm].items():
            np.testing.assert_allclose(value, expected[arm][key], atol=1e-5)
    print(json.dumps(measured, indent=2))
