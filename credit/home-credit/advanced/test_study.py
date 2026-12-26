import study
import pytest
import numpy as np


def test_history():
    d = study.history()
    assert len(d["overlap"]) == 22
    assert d["weighted_abs_gap"] == pytest.approx(0.005893115)
    for r in d["bands"]:
        assert r["lower"] < r["rate"] < r["upper"]


def test_lineage():
    parts = study.sample()
    for x in study.matrices(parts, False):
        assert not any(
            "EXT_" in col or col in ["TARGET", "CODE_GENDER", "SK_ID_CURR"]
            for col in x.columns
        )
    assert "V3_EXT_MEAN_X_CREDIT_BURDEN" in study.matrices(parts, True)[0]


def test_experiment():
    parts = study.sample()
    r = study.compare(parts, 30)
    assert r["paired_auc_delta_95"][0] > 0
    assert sum(g["n"] for g in r["groups"].values()) == 1600
    assert all(np.isfinite(v) and v >= 0 for v in r["with_ext"]["psi"].values())


def test_partitions():
    fit, cal, holdout = study.sample()
    assert (len(fit),len(cal),len(holdout)) == (4800,1600,1600)
    assert len(set(fit.index) | set(cal.index) | set(holdout.index)) == 8000
