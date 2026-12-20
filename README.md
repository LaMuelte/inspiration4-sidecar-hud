# Inspiration4 Multi-Omic Bio-Telemetry Sidecar HUD

Air-gapped, read-only Clinical Decision Support System (CDSS) prototype integrating **4 blood datasets** (`OSD-569`, `OSD-570`, `OSD-571`, `OSD-575`) plus **non-invasive urine** (`OSD-656` / `LSDS-64`) from NASA OSDR.

## Quickstart (Air-Gapped Read-Only)
```bash
python3 outputs/suit_sidecar_hud.py
```
Optional live wearable stream:
```bash
python3 outputs/suit_sidecar_hud.py --vitals-csv path/to/vitals.csv
```

## Verified 4-Tier Architecture
- **Tier 1 — Live Wearable / Suit Stream:** Z-score gating (`GREEN` / `AMBER` / `RED`) across HR, HRV, SpO2, Skin Temp, and Resp Rate.
- **Tier 2 — Plasma & EVP Multi-Omic Calibration (`OSD-571`):**
  - Algebraic QC Gate: `corr(FP1 - RP3, LP3) = 1.000000 | max|resid| = 9.61e-15 [PASS]`
  - Platelet-Vascular (`PF4`, `TGFB1`), Myeloid-Alarmin (`S100A8`, `S100A9`), and Membrane-Lipid Recovery (`LysoPC`).
- **Tier 3 — Single-Cell PBMC Compartment (`OSD-570` / `GLDS-562`):**
  - `outputs/osd570_pbmc_resilience_genes.csv` (125 rows across 8 contrast tabs `I4-FP1`–`I4-LP3`).
  - Captures `CD14+` monocyte mirror recovery vs. `CD16+` persistent `S100A8` split.
  - QC Distinction: cluster-level `avg_log2FC` is non-linear across contrasts (`max|resid| = 6.50e-01 [INFO]`), unlike bulk linear-model proteomics (`OSD-571`).
- **Tier 4 — Non-Invasive Urine Biomarkers (`OSD-656` / `LSDS-64`):**
  - `outputs/osd656_urine_resilience.csv` (22 samples across `L-92` through `R+82`).
  - `S100A12` acute post-flight spike (`L-3: 5.26 -> R+1: 9.25 -> R+82: 5.69`) and delayed `TGFB1` recovery (`L-3: 6.53 -> R+45: 7.63 -> R+82: 5.86`).

## Safety Gate
Read-only, offline-first execution with an explicit human-in-the-loop confirmation gate prior to any flight-surgeon alert.
