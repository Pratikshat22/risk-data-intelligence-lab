# AML QA Calibration & Error Taxonomy Engine
**Candidate portfolio project by Pratiksha Thakur — synthetic data only, not client work.**

## Business problem
AML alert QA fails when reviewers disagree on what an error is. Calibration drift creates rework, inconsistent dispositions, and audit risk.

## What I built
Runnable Python pipeline generating synthetic data, quality/control metrics, CSV outputs ready for SQL/Power BI, and a chart. Designed to show how I would approach this problem in week one: define the error/control taxonomy, measure where value leaks, rank fixes by impact.

## Run
```bash
pip install pandas numpy matplotlib
python run.py
```
Outputs in `outputs/`: synthetic CSV, summary CSVs, `metrics.json`, `chart.png`.

## Skills shown
Python, pandas, statistical thinking, risk/control design, data quality, business storytelling. SQL/Power BI-ready tidy outputs.

## PwC roles this supports
777031WD, 777030WD, 774499WD, 776908WD

## Honesty note
All data is synthetic and generated in `run.py` with seed 42. No employer/client data. This demonstrates method, not prior PwC experience.
