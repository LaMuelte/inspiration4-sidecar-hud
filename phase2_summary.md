

## OSD-570 (GLDS-562) PBMC Single-Cell Verification
- **Source File:** `GLDS-562_snRNA-Seq_PBMC_Gene_Expression_snRNA-seq_Processed_Data.xlsx` (3.38 MB, 8 contrast tabs: `I4-FP1`–`I4-LP3`)
- **Output Table:** `outputs/osd570_pbmc_resilience_genes.csv` (125 rows across 5 core resilience genes: `S100A8`, `S100A9`, `S100A12`, `PF4`, `TGFB1`)
- **Significant Monocyte Hits (p_adj < 0.05):** 19 rows
  - **CD14+ Monocyte (Myeloid-Alarmin Mirror Recovery):** `S100A9` drops during flight (`FP1`: `-0.93`, `padj=1.06e-39`; `FP2`: `-0.64`, `padj=4.05e-12`), rebounds post-flight (`RP1`: `+0.64`, `padj=2.58e-50`; `RP2`: `+0.31`; `RP3`: `+0.32`), and remains depressed vs. late baseline (`LP2`: `-0.63`; `LP3`: `-0.61`). `S100A8` tracks identically (`FP1`: `-0.41`; `RP1`: `+0.43`). `TGFB1` rebounds at `RP1` (`+0.34`, `padj=7.66e-15`), while `PF4` elevates at `FP1` (`+0.26`, `padj=4.94e-84`).
  - **CD16+ Monocyte (Compartmental Split):** `S100A8` rises in `FP2` (`+0.28`, `padj=1.22e-33`) and stays elevated in `LP2`/`LP3` (`+0.32`/`+0.31`), confirming subset-level heterogeneity invisible in bulk plasma/EVP.
- **Algebraic QC Gate (`FP1 - RP3 == LP3`):** Not satisfied across cluster-level `avg_log2FC` (2 overlapping pairs, `max|resid| = 6.50e-01`), as expected for Seurat-style per-cluster marker testing with different cell denominators and detection filters—unlike the linear-model proteomics contrasts in `OSD-571` (`max|resid| < 1e-12`).


## OSD-656 (LSDS-64) Non-Invasive Urine Verification
- **Source File:** `LSDS-64_Multiplex_urine.immune.AlamarPanel_TRANSFORMED.csv` (114.9 KB, 22 samples x 407 columns, 200-plex immune Alamar panel)
- **Output Table:** `outputs/osd656_urine_resilience.csv` (22 samples across 6 longitudinal timepoints: `L-92`, `L-44`, `L-3`, `R+1`, `R+45`, `R+82`)
- **Cross-Biofluid Hits (Mean NPQ):**
  - **S100A12 (Acute Spike):** `L-92`: `5.56`, `L-44`: `5.04`, `L-3`: `5.26` -> `R+1`: `9.25` -> `R+45`: `6.51` -> `R+82`: `5.69`
  - **S100A9 (Sustained into Return):** `L-92`: `9.42`, `L-44`: `9.65`, `L-3`: `11.17` -> `R+1`: `10.70` -> `R+45`: `9.68` -> `R+82`: `9.76`
  - **TGFB1 (Delayed Post-Flight Peak):** `L-92`: `6.79`, `L-44`: `5.51`, `L-3`: `6.53` -> `R+1`: `7.34` -> `R+45`: `7.63` -> `R+82`: `5.86`
- **CDSS Integration:** Added as `[TIER 4]` in `outputs/suit_sidecar_hud.py`, completing the 3-biofluid bridge (Plasma/EVP -> Single-Cell PBMC -> Non-Invasive Urine).
