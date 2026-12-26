# Home Credit | Score validation and review strategy

[Portfolio](https://susayold.github.io/showcase/credit-risk-analytics-ml-scoring/) · [Dashboard](https://susayold.github.io/showcase/credit-risk-analytics-ml-scoring/dashboard.html) · [Interactive study](https://susayold.github.io/labs/advanced/?lang=en) · [CI results](https://github.com/susayold/susayold.github.io/actions/workflows/credit-public.yml)

**Which applications warrant closer review?** The highest-priority band contains 2,101 of 5,763 observed defaults in 6,156 of 61,504 holdout applications. The bands are illustrative. They differ from percentile cutoffs and do not prescribe approval decisions.

| Question | Supporting data |
|---|---|
| How do forecasts compare with observed rates? | [Three review bands](outputs/final/decision_bands.csv) |
| Does a better rank metric also improve probabilities? | [Model comparison](outputs/final/model_comparison.csv) |
| Which inputs warrant investigation? | [Mean absolute SHAP](outputs/final/shap_importance.csv) · [Feature PSI](outputs/final/psi_feature_summary.csv) |
| How far apart are the score distributions? | [Score PSI](outputs/final/psi_summary.csv) |

LightGBM v3 achieved 0.790659 ROC-AUC with a Brier score of 0.074275. The validation sample has a higher event rate than training and is not an out-of-time sample. The weighted absolute gap of 0.589 percentage points uses three bands and can hide within-band errors. Inspect occupation encoding and split construction before interpreting drift.

### Reproduce the validation exercise

From this folder, use a fresh Python 3.12 virtual environment.

    cd advanced
    python -m pip install -r requirements.txt
    python -m pytest -q
    python study.py

[Code](advanced/study.py) · [Tests](advanced/test_study.py) · [Results](advanced/report.json)

Historical inputs are aggregate summaries. The separate experiment uses 8,000 synthetic applications with a deliberate external-score effect. It removes external inputs before feature engineering, fits on 4,800 rows, calibrates on 1,600 and evaluates on 1,600. Paired bootstrap intervals over 500 draws exclude refitting uncertainty. SHAP values reconcile to raw logits. Group comparisons are diagnostics for the simulation only. No original application IDs, individual outcomes, Power BI files or licensed source datasets are included.
