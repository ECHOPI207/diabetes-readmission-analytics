# Diabetes Readmission Analytics

[![CI](https://github.com/ECHOPI207/diabetes-readmission-analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/ECHOPI207/diabetes-readmission-analytics/actions/workflows/ci.yml)

What drives readmission? Adjusted odds ratios turned into a two-field follow-up list a ward can actually use.

## What it does
Descriptive and adjusted analytics on 99,340 eligible UCI diabetes encounters: cohort flow with explicit exclusions, readmission rates by prior utilization and discharge destination, and a multivariable model whose output is an operational rule — flag patients with ≥2 prior inpatient stays and non-home discharge destinations for follow-up.

> **How this differs from [readmission-prediction-audit](https://github.com/ECHOPI207/readmission-prediction-audit):** this project explains *drivers* (association, adjusted ORs); the companion project *predicts* individual risk and audits the model. Association here is not claimed as causation.

## Key results (executed)
- Cohort: 101,766 encounters → 99,340 eligible (expired/hospice excluded); 30-day readmission **11.39%**; first-encounter rate 8.98%.
- Each prior inpatient stay: **OR 1.31 (1.30–1.33)**; raw rates rise 8.1% (0 stays) → 29.3% (≥4 stays).
- Discharge vs home: transfer to hospital/rehab **OR 2.67 (2.47–2.88)**, SNF/LTC 1.46, left AMA 1.46, home+home-health 1.21.
- Age 70–100 is not different from 60–70 after adjustment.
- Data are US 1999–2008 with ICD-9 coding — never relabelled as ICD-10; limits stated in the case study.

## Reproduce
```bash
pip install -r requirements.txt
python src/download_data.py
python src/run_all.py          # cohort, adjusted model, figures
python build_dashboard.py      # static dashboard (dashboard.html)
```

## Layout
- `src/statistics_tests.py` — adjusted logistic model and rate tables
- `src/cleaning.py`, `src/data_quality.py` — cohort construction and audits
- `dashboard.html` — generated dashboard

---

**Author:** Mohamed Mostafa Mohamed — Health & Biomedical Informatics
**Portfolio:** https://echopi207.github.io/biomedical-informatics-portfolio/

## Shared cohort layer

`src/cleaning.py`, `src/config.py`, `src/data_quality.py` and `src/download_data.py` are intentionally identical to the companion prediction repository: both projects analyse the same audited 99,340-encounter cohort. Everything analytical differs — this repository contains descriptive and adjusted statistics only (`src/statistics_tests.py`); prediction modelling and the fairness audit live in [readmission-prediction-audit](https://github.com/ECHOPI207/readmission-prediction-audit).
