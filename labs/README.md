# Credit risk decision studies

The six studies below extend the existing portfolio. Every browser selection uses precomputed data. The pages accept no customer files. From the repository root, run Python 3.12 without the optimization flag so that the reconciliation assertions remain enabled.

## [Merchant cash flows](https://susayold.github.io/labs/merchant/)

Run `python -m pip install -r labs/merchant/requirements.txt` in a clean environment and then `python labs/merchant/merchant.py`. The output contains summary performance and 27 simulated examples. The generator uses seed 2805. No merchant or bank supplied customer records.

The three independent simulated cohorts have 6,000 training, 2,000 calibration and 3,000 evaluation merchants. Each represents a later period with a lower expected cash margin and a higher distress intercept. Each merchant has 12 monthly inflows and expenses, debt service and largest-buyer share. A Bernoulli outcome over the next six months depends on latent distress, concentration, debt coverage and the period. The outcome design favors these predictors. It is a pipeline exercise with no estimate of lender performance.

1. Set peer groups from industry, city and monthly sales (below 150, 150 to under 350, or at least 350 million VND). Pool cities below 100 prior peers. All reference quantiles use the training cohort. The four-part health index gives equal weight to margin, DSCR, inverse sales variation and inverse concentration ranks.
2. Compare a DSCR-only logistic baseline with a standardized six-feature logistic regression. Calibrate the latter's log odds with a second logistic fit on the middle cohort. The health rank and synthetic PD are separate. Positive drivers refer to contributions relative to the training means.
3. The later cohort has 270 events. AUC rises from 0.7164 for DSCR alone to 0.7384. Recalibration moves observed/expected from 1.045 to 1.017 with little Brier change. The 95% percentile interval resamples evaluation records 300 times with a fixed model. PSI uses training deciles of calibrated scores and adds 0.5 per bin. These measures do not test structural changes outside the simulator.
4. Pick examples near the 25th, 75th and 95th PD percentiles within each city and sector. Reduce receipts while holding costs fixed. Extra monthly payment = max(0, stressed net cash flow / 1.25 − current service). Discount 12 payments at 1% monthly. The simulated PD stays fixed. The amount is a cash-flow ceiling only.

Before operational use, obtain authorized longitudinal data, define default and observation windows, check label maturity, customer overlap, stability and fairness across groups, and independently validate the decision rules.

[Merchant data context, BIS Box III.B](https://www.bis.org/publications/aer-2019/big-tech-finance-opportunities-risks) · [Calibration, scikit-learn](https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html)

## [Reverse capital stress](https://susayold.github.io/labs/capital/)

Run [reverse_plan.py](https://github.com/susayold/basel-iii/blob/main/reverse_plan.py) inside the Basel repository, then compare its reverse.json with [the site snapshot](capital/reverse.json). The engine checks all three annual capital floors and validates the minimum equity action at one-dong precision. The sensitivity grid combines nine loan growth rates, three coverage shifts, three margin shocks and 17 NPL formation shocks. The grid estimates a boundary with 25 bp resolution. Coverage is a provision assumption. It does not estimate LGD.

At 11% growth, a 25 bp NPL increase breaches the CAR floor in year two. The third year determines the equity need. Consider a growth cap or an upfront capital action, then review funding feasibility, other risks and management approval. This is a partial internal capital exercise. [BCBS capital planning](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/cad/10).

## [Credit pricing](https://susayold.github.io/labs/policy/)

Run `python labs/policy/pricing.py`. The two CSVs are selected aggregate columns from the Credit Policy Lab exhibits. Each row summarizes a route or a route and review assumption. No borrower-level files are required. Reconcile 1,291,521 booked accounts per route. DTI and FICO cutoffs of zero indicate inactive overlays. The two PD thresholds separate automatic approvals, review and direct declines. The four gates use the original routed auto book, independently of the assumed outcome of reviews.

The model holds volume and borrower mix fixed, with 1% overhead, 10% allocated capital and a 15% capital hurdle. Review declines of 20/30/40%, funding at 5/7/9% and loss factors 1/1.25/1.5 yield 10,017 comparisons at 14% gross yield. Table amounts are millions of source units. A change to yield reprices only the three displayed routes. No route clears all gates. Do not infer approval uplift or borrower demand from booked loans. [EBA pricing framework, section 6](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf#page=51).

## [Eleven arithmetic checks](https://susayold.github.io/labs/checks/)

Run `python labs/checks/verify.py`. The keys in [inputs.json](checks/inputs.json) correspond to the filenames under [studies](../studies). The verifier checks selected page markers and recomputes a specific quantity for each exhibit from aggregate figures. It cannot authenticate underlying financial statements or reproduce training from those totals. CreditScope uses a separate unit fixture. The 2012 strategy results compare overlapping windows and cannot establish performance across origination years.

To preview, run `python -m http.server 8000` from the site root and open /labs/merchant/ or another case. Each page supports ?lang=en.
Run `node labs/test.cjs` to check the project index, eleven study mappings and 808 bilingual selector combinations.

## [CRD.PI release rehearsal](https://susayold.github.io/labs/mlops/?lang=en)

[Aggregate snapshot](mlops/report.json) · [Synthetic replay](mlops/replay.py)

Block E historical quarterly performance gives counts, observed events, mean predicted probabilities and AUC. Subtract the mean forecast from events divided by accounts. Validation covers 2016, out-of-time evaluation covers 2017. The feature PSI table has 9 numeric values across 79 rows. Missing values are unknown. The patched governance decision allows historical portfolio use only.

In the independent simulation, two CatBoost versions pass review. A third stress batch shifts utilization. Training-score deciles with half-count smoothing yield score PSI. AUC and Brier are measured on a separate labeled holdout. Example gates require AUC ≥ 0.65 and PSI < 0.20. Relative limits permit an AUC decline of 0.01 and Brier increase of 0.002. The [MLflow registry](https://mlflow.org/docs/latest/registry/) tracks versions locally and restores the first alias. No live scoring endpoint is exposed by this website.

## [Home Credit validation](https://susayold.github.io/labs/advanced/?lang=en)

[Aggregate snapshot](advanced/report.json) · [Synthetic replay](advanced/replay.py)

Historical sources are the final decision bands, model comparison, score PSI and the 22 features common to SHAP and PSI summaries. Three-band weighted gap equals the sum of absolute differences between observed and predicted counts divided by total applications. Wilson bounds use z = 1.96. Hypothetical value = defaults × benefit − applications × review cost. The exercise assumes perfect detection and no capacity constraint. The fixed validation sample differs in event rate from training. These results cannot establish portfolio savings.

The separate simulation generates 8,000 applications with an external-score effect by design. Derive features after removing external inputs in the reduced arm. Fit, [calibration](https://scikit-learn.org/stable/modules/calibration.html) and validation use 4,800, 1,600 and 1,600 disjoint rows. Check [LightGBM contributions](https://lightgbm.readthedocs.io/en/latest/Features.html) against raw logits. Resample validation cases within outcome classes 500 times using paired indices. The interval excludes refit uncertainty. The subgroup comparison uses the top 20% reviewed, with at least 20 positives and negatives per displayed group.

To reproduce either simulation, enter its folder in a fresh Python 3.12 environment, run `python -m pip install -r requirements.txt`, then `python replay.py`. The scripts compare the synthetic results to the corresponding JSON. They cannot recreate historical training from aggregates.
