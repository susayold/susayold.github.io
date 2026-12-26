# CRD.PI | Release rehearsal

[Quarterly explorer](https://susayold.github.io/labs/mlops/?lang=en) · [Results](report.json)

From ops_lab in Python 3.12, run the following with a fresh local store.

    python -m pip install -r requirements.txt
    python -m pytest -q
    python lab.py report
    python lab.py train --seed 41
    python lab.py approve --version 1 --reviewer analyst
    uvicorn lab:app --host 127.0.0.1

Use the actual version returned by train. Open /docs, or from another shell in this directory run

    curl -H 'Content-Type: application/json' -d '{"dti":0.4,"utilization":0.6,"delinquencies":1}' http://127.0.0.1:8000/score
    python lab.py train --seed 42
    python lab.py approve --version 2 --reviewer analyst
    python lab.py train --seed 43 --stress
    python lab.py approve --version 3 --reviewer analyst
    python lab.py rollback --version 1 --reviewer analyst

The third approval should fail. The last line restores the previous version. For containers, use docker compose up --build -d and prefix each training or approval command with docker compose exec api. The container has its own volume and serves only the simulation. Run the historical report from the full checkout.

## Evidence boundaries

The report reads Block E quarterly_performance, feature_psi and BLOCK_E_DECISION_PATCHED. Compare observed events with predicted counts weighted by quarterly volumes. Only 9 of 79 features have measured PSI. Investigate missing values before extrapolating. Preserve all model-use restrictions. No training on 2017 OOT.

All registry models are separate synthetic CatBoost demonstrations. Each run stores its seed, stress flag and metrics in MLflow SQLite. Model files stay local and require the same absolute store path. Held-out seed 990 measures discrimination and Brier, seed 991 supplies a separate unlabeled drift batch. PSI uses training score deciles with 0.5 smoothing. Stress shifts utilization in that batch only. Investigate before retraining. Training only assigns candidate.

The illustrative gate requires AUC ≥ 0.65, PSI < 0.20, AUC deterioration ≤ 0.01 and Brier increase ≤ 0.002 against champion. Rollback checks absolute gates on the prior approved version. SHA-256 is checked before loading. SHAP contributions add to the raw logit with the intercept. Positive drivers describe this simulation only.

Use a trusted single writer. Reviewer names are self-declared. Alias changes and the audit file are separate writes. Reconcile after interruption. No authentication, production deployment, automated lending decision or approval authority is implied.

[MLflow registry](https://mlflow.org/docs/latest/registry/) · [CatBoost SHAP](https://catboost.ai/docs/en/concepts/shap-values)
