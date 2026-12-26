import pytest
from fastapi.testclient import TestClient
from lab import app, registry, gate, history, NAME
from pathlib import Path
from scipy.special import expit


def test_history():
    d = history()
    assert sum(r["n"] for r in d["quarters"] if r["window"].startswith("2017")) == 44221
    assert (len(d["psi"]), d["features"], d["authorized"]) == (9, 79, False)


def test_limits():
    base = dict(auc=0.76, brier=0.1, psi=0.02)
    assert gate(base)
    for key, v in [("psi", 0.2), ("auc", 0.74), ("brier", 0.103)]:
        assert not gate({**base, key: v}, base)


def test_release(tmp_path, monkeypatch):
    monkeypatch.setenv("LAB_STORE", str(tmp_path))
    registry.cache_clear()
    r = registry()
    client = TestClient(app)
    x = dict(dti=0.45, utilization=0.81, delinquencies=2)
    post = lambda payload: client.post("/score", json=payload)
    assert post(x).status_code == 503
    for extra in [
        dict(dti=-1),
        dict(utilization=1.1),
        dict(id=2),
        dict(delinquencies=1.2),
    ]:
        assert post({**x, **extra}).status_code == 422
    a, _ = r.train(41)
    with pytest.raises(ValueError):
        r.release(a, " ")
    with pytest.raises(ValueError, match="Stale version"):
        r.release(str(a+1), "review")
    r.release(str(a), "review")
    result = post(x).json()
    assert expit(
        result["base_logit"] + sum(result["contributions"].values())
    ) == pytest.approx(result["probability"])
    b, _ = r.train(42)
    assert post(x).json() == result
    r.release(b, "review")
    c, _ = r.train(43, True)
    with pytest.raises(ValueError):
        r.release(c, "review")
    assert client.get("/health").json()["champion"] == b
    r.release(str(a), "review", True)
    assert post(x).json() == result
    assert len((tmp_path / "audit.jsonl").read_text().splitlines()) == 3
    file = Path(r.client.get_model_version(NAME, a).source) / "model.cbm"
    file.write_bytes(b"corrupt")
    with pytest.raises(ValueError):
        r.load(a)
    registry.cache_clear()
