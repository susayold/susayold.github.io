# CRD.PI | Credit risk monitoring and model releases

[Portfolio](https://susayold.github.io/showcase/financial-risk-analytics-portfolio/#overview) · [Interactive monitoring](https://susayold.github.io/labs/mlops/?lang=en) · [CI results](https://github.com/susayold/susayold.github.io/actions/workflows/credit-public.yml)

**Should the risk team replace the model or review calibration first?** Across 44,221 out-of-time loans in 2017, the observed default rate was 13.32% against a volume-weighted forecast of 15.15%. Review calibration first. The historical model stays frozen.

## Power BI V2 · CRD.PI · Portfolio Intelligence

Across 44,221 out-of-time loans, the observed default rate was 13.32% against a 15.15% forecast. The quarterly comparison explains why the first step is to review calibration.

[![CRD.PI · Portfolio Intelligence · Calibration](../../powerbi/crdpi/01.png)](https://susayold.github.io/?bi=crdpi#power-bi)

[**View all 4 dashboards ↗**](https://susayold.github.io/?bi=crdpi#power-bi)

<details>
<summary>More dashboard screenshots</summary>

**02 · Model monitoring**

[![CRD.PI · Portfolio Intelligence · Model monitoring](../../powerbi/crdpi/02.png)](../../powerbi/crdpi/02.png)

**03 · Loan vintages**

[![CRD.PI · Portfolio Intelligence · Loan vintages](../../powerbi/crdpi/03.png)](../../powerbi/crdpi/03.png)

**04 · Concentration**

[![CRD.PI · Portfolio Intelligence · Concentration](../../powerbi/crdpi/04.png)](../../powerbi/crdpi/04.png)

</details>

| Review step | Evidence |
|---|---|
| Data controls and reconciliation | [Portfolio evidence](evidence/block-b/README.md) |
| Loss assumptions and use limits | [Economic framework](block-d/BLOCK_D_STATUS.md) |
| Ranking and calibration over eight quarters | [Quarterly results](block-e/E5_PERFORMANCE_CALIBRATION/quarterly_performance.csv) |
| Drift | [9 measured PSI values across 79 tracked features](block-e/E3_FEATURE_DRIFT/feature_psi.csv) |
| Monitoring and escalation | [Decision](block-e/E9_FINAL/BLOCK_E_DECISION_PATCHED.json) · [Alerts](block-e/E8_KRI_GOVERNANCE/alert_log_PATCHED.csv) · [Actions](block-e/E8_KRI_GOVERNANCE/action_register_PATCHED.csv) |

### Run the release rehearsal

From this folder, use Python 3.12 in a clean virtual environment.

    cd ops_lab
    python -m pip install -r requirements.txt
    python -m pytest -q
    python lab.py report

[API and Docker instructions](ops_lab/README.md) · [Implementation](ops_lab/lab.py) · [Results](ops_lab/report.json)

The CatBoost rehearsal generates synthetic data for an independent MLflow registry. It tests challenger promotion, PSI blocking, signed contributions to log odds and rollback. The historical section uses aggregate evidence only. Historical QA counts and checksums describe the upstream studies. The public verification checks the included subset. No customer files or fitted lending models are distributed. This is an educational project.
