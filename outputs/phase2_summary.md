# Inspiration4 (OSD-569 / OSD-575 / OSD-571) Phase 2 Summary

## Verified Outputs
- `harmonized_clinical_matrix.csv` (28 samples: 4 crew x 7 timepoints)
- `pre_vs_post_diff.csv` (618 features)
- `pre_vs_post_diff_dedup.csv` (312 unique features; 3 hits FDR < 0.10: IL33, IL16, IL-1RA)
- `cross_compartment_cbc_serum.csv` (5,660 pairs; 45 FDR < 0.05, 63 FDR < 0.10)

## Key Validated Signals
- Pre vs Post (FDR < 0.10, LOSO consistent 4/4 crew): IL33 (+0.120, max_LOSO_p=0.0077), IL16 (-0.831, max_LOSO_p=0.0096), IL-1RA (-3.292, max_LOSO_p=0.0102)
- Within-subject centered CBC x Serum (rank + crew consistent):
  - MCHC x CXCL13: r=-0.904, rho=-0.810 (sp=0.0000; C001:-0.66, C003:-0.94, C004:-0.95; C002 missing 4 early MCHC)
  - Absolute Monocytes x BCA-1: r=+0.841, rho=+0.616 (sp=0.0005; 4/4 positive)
  - MCV x S100A12: r=+0.549 (p=0.0037), rho=+0.487 (p=0.0116)
- Dropped (outlier/rank failed): RDW x TNFb (rho=+0.184, p=0.3474), Neutrophils x IFNA1/IFNA13 (rho=-0.379, p=0.0511)

## OSD-571 Cross-Omic Check (I4-FP1: R+1 vs Pre, pre-computed limma)
- Plasma Proteomics: PF4 (+1.446, adjP=0.000457), CCL5 (+0.745, adjP=0.0725), S100A12 (-0.997, P=0.0162), S100A9 (-0.519, P=0.0168), IL16 (+0.547, P=0.0497)
- EVP Proteomics: PF4 (-2.544, adjP=0.00352), S100A9 (-1.533, adjP=0.0223)

## OSD-571 Sustained (I4-FP2: R+1,R+45,R+82 vs Pre) & Multi-Omic Concordance (`multiomic_concordance.csv`)
- PF4: Plasma FP1 +1.446 (adjP=0.000457) -> FP2 +1.232 (adjP=0.00219); EVP FP1 -2.544 (adjP=0.00352) -> FP2 -0.589 (adjP=0.684)
- TGFB1: Plasma FP1 +1.483 (adjP=0.00104) -> FP2 +1.251 (adjP=0.00219)
- S100A8: EVP FP1 -1.046 (adjP=0.0852) -> FP2 -2.370 (adjP=0.00637); Plasma FP1 -0.531 -> FP2 -0.477
- S100A9: EVP FP1 -1.533 (adjP=0.0223) -> FP2 -2.209 (adjP=0.00637); Plasma FP1 -0.519 -> FP2 -0.481
- S100A12: Plasma FP1 -0.997 (adjP=0.165) -> FP2 -1.196 (adjP=0.0521)
- Plasma Metabolomics: FP1 acute shock (LysoPC(15:0) -2.342, LysoPC(14:0) -2.108, Inosine +2.160, S1P -1.907); FP2 null (adjP~0.85); LP3 late recovery (6-Phosphogluconic Acid +1.535, UMP +1.489, Aconitic Acid -1.247, Lactic Acid -1.259)

## OSD-571 Plasma Metabolomics QC & Lipid Class Signature (`plasma_metabolomics_all.csv`)
- Unique metabolites: 655 (999 rows/sheet due to duplicate IDs/adducts)
- Significant counts (adjP < 0.05): FP1=101, FP2=0, RP3=63, LP3=3
- **CRITICAL SIGN-CONVENTION QC:** Verified algebraically across top 15 hits that `FP1 - RP3 = LP3` (e.g., Inosine: 2.160 - 2.114 = 0.046; LysoPC(15:0): -2.342 - (-1.449) = -0.892). Thus `RP3` is effectively `(R+1) vs (R+45, R+82)` despite its R4 label, meaning the 45 FP1&RP3 overlapping hits represent **transient R+1 shocks that revert to baseline by R+45/R+82**.
- FP1 (R+1 vs Pre) lipid class shift: LysoPC (15 DOWN / 1 UP), PC (18 DOWN / 4 UP), Sphingomyelin (1 DOWN / 7 UP)

## Formal Audit & Figures (Completed)
- `plasma_metabolomics_dedup_minP.csv`: 655 unique metabolites (min-P deduplicated from 999 rows/sheet)
- Algebraic Sign-Convention Proof: `corr(FP1 - RP3, LP3) = 1.000000`, `max|residual| = 9.610368e-15`, `mean|residual| = 9.582454e-16`
- Significant hits (adjP < 0.05): FP1=101, FP2=0, RP3=63, LP3=3
- Figures saved to `outputs/figures/`: `cross_omic_concordance_heatmap.png`, `lipid_reversal_scatter.png`

## Sidecar Bio-Telemetry Prototype (`suit_sidecar_hud.py`)
- Architecture: Read-only, air-gapped two-tier sidecar (zero suit pressure-vessel/PLSS modification)
- Tier 1: Live wearable/suit telemetry z-scores (supports `--vitals-csv` or built-in sample stream)
- Tier 2: Local OSD-571 calibration with algebraic QC gate (`corr(FP1-RP3, LP3)=1.000000`, `max|resid|=9.61e-15` [PASS])
- Axis readout: Platelet-Vascular `AMBER` (PF4=+1.23, TGFB1=+1.25 Plasma FP2); Myeloid-Alarmin `RED` (S100A8=-2.37, S100A9=-2.21 EVP FP2); Membrane-Lipid Recovery `GREEN` (LysoPC median FP1=-1.35 -> LP3=-0.22)
