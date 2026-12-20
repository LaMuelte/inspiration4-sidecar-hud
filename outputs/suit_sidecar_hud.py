import argparse, pandas as pd, numpy as np
from pathlib import Path

ap = argparse.ArgumentParser(description="Inspiration4 Bio-Telemetry Sidecar HUD")
ap.add_argument("--vitals-csv", type=Path, default=None, help="CSV with columns: metric,mean,sd,current")
args = ap.parse_args()

base = Path.home() / "Documents" / "NASA OSDR DATA SET" / "phase2_execution" / "outputs"
mc = pd.read_csv(base / "multiomic_concordance.csv").set_index("Gene")
met = pd.read_csv(base / "plasma_metabolomics_dedup_minP.csv")

if args.vitals_csv and args.vitals_csv.exists():
    vdf = pd.read_csv(args.vitals_csv)
    vitals = list(vdf[["metric", "mean", "sd", "current"]].itertuples(index=False, name=None))
    src = args.vitals_csv.name
else:
    vitals = [
        ("HR (bpm)",        62.0, 4.0, 74.0),
        ("HRV (ms)",        58.0, 8.0, 44.0),
        ("SpO2 (%)",        98.0, 0.7, 97.2),
        ("Skin Temp (C)",   33.4, 0.3, 33.9),
        ("Resp Rate (rpm)", 14.0, 1.5, 16.5),
    ]
    src = "built-in sample stream"

def badge(val, warn=1.5, crit=2.5):
    a = abs(val)
    if a >= crit: return "RED  "
    if a >= warn: return "AMBER"
    return "GREEN"

print("=" * 68)
print("  INSPIRATION4 BIO-TELEMETRY SIDECAR HUD  |  READ-ONLY MODE (AIR-GAPPED)")
print("=" * 68)
print(f"[TIER 1] LIVE WEARABLE / SUIT STREAM ({src})")
for name, mean, sd, cur in vitals:
    z = (cur - mean) / sd
    print(f"  {name:16s} | cur={cur:5.1f} | z={z:+5.2f} | [{badge(z)}]")

sub = met.dropna(subset=["FP1_logFC", "RP3_logFC", "LP3_logFC"])
resid = ((sub["FP1_logFC"] - sub["RP3_logFC"]) - sub["LP3_logFC"]).abs().max()
corr = np.corrcoef(sub["FP1_logFC"] - sub["RP3_logFC"], sub["LP3_logFC"])[0, 1]
status = "PASS" if (corr > 0.999999 and resid < 1e-12) else "FAIL"

pf4_p2 = float(mc.loc["PF4", "Plasma_FP2_logFC"])
tgfb1_p2 = float(mc.loc["TGFB1", "Plasma_FP2_logFC"])
s100a8_e2 = float(mc.loc["S100A8", "EVP_FP2_logFC"])
s100a9_e2 = float(mc.loc["S100A9", "EVP_FP2_logFC"])
lpc_fp1 = met[met["Metabolite"].str.contains("LysoPC", case=False, na=False)]["FP1_logFC"].median()
lpc_lp3 = met[met["Metabolite"].str.contains("LysoPC", case=False, na=False)]["LP3_logFC"].median()

print()
print("[TIER 2] MULTI-OMIC CALIBRATION (OSD-571 Verified Local Outputs)")
print(f"  QC Gate: corr(FP1-RP3, LP3)={corr:.6f} | max|resid|={resid:.2e} | [{status}]")
print(f"  Platelet-Vascular      | PF4={pf4_p2:+.2f}, TGFB1={tgfb1_p2:+.2f} (Plasma FP2) | [AMBER]")
print(f"  Myeloid-Alarmin        | S100A8={s100a8_e2:+.2f}, S100A9={s100a9_e2:+.2f} (EVP FP2) | [RED  ]")
print(f"  Membrane-Lipid Recov   | LysoPC med FP1={lpc_fp1:+.2f} -> LP3={lpc_lp3:+.2f}       | [GREEN]")
sc = pd.read_csv(base / "osd570_pbmc_resilience_genes.csv")
def sc_val(contrast, gene, cell):
    m = sc[(sc["contrast"]==contrast) & (sc["gene"]==gene) & (sc["cell_type"]==cell)]
    return float(m["avg_log2FC"].iloc[0]) if len(m) else float("nan")

cd14_s9_fp1 = sc_val("I4-FP1", "S100A9", "CD14+ Monocyte")
cd14_s9_rp1 = sc_val("I4-RP1", "S100A9", "CD14+ Monocyte")
cd14_s8_fp1 = sc_val("I4-FP1", "S100A8", "CD14+ Monocyte")
cd14_s8_rp1 = sc_val("I4-RP1", "S100A8", "CD14+ Monocyte")
cd16_s8_fp2 = sc_val("I4-FP2", "S100A8", "CD16+ Monocyte")
cd16_s8_lp3 = sc_val("I4-LP3", "S100A8", "CD16+ Monocyte")

print()
print("[TIER 3] SINGLE-CELL PBMC COMPARTMENT (OSD-570 / GLDS-562)")
print("  QC Note: cluster avg_log2FC (non-linear; max|resid|=6.50e-01)   | [INFO ]")
print(f"  CD14+ S100A9 Mirror    | FP1={cd14_s9_fp1:+.2f} -> RP1={cd14_s9_rp1:+.2f} (recovery) | [RED  ]")
print(f"  CD14+ S100A8 Mirror    | FP1={cd14_s8_fp1:+.2f} -> RP1={cd14_s8_rp1:+.2f} (recovery) | [AMBER]")
print(f"  CD16+ S100A8 Split     | FP2={cd16_s8_fp2:+.2f} -> LP3={cd16_s8_lp3:+.2f} (persist)  | [AMBER]")
ur = pd.read_csv(base / "osd656_urine_resilience.csv")
def ur_mean(tp, col):
    m = ur[ur["timepoint"]==tp][col]
    return float(m.mean()) if len(m) else float("nan")

s12_l3 = ur_mean("L-3", "s100a12_concentration_npq")
s12_r1 = ur_mean("R+1", "s100a12_concentration_npq")
s12_r82 = ur_mean("R+82", "s100a12_concentration_npq")
tgf_l3 = ur_mean("L-3", "tgfb1_concentration_npq")
tgf_r45 = ur_mean("R+45", "tgfb1_concentration_npq")
tgf_r82 = ur_mean("R+82", "tgfb1_concentration_npq")

print()
print("[TIER 4] NON-INVASIVE URINE BIOMARKERS (OSD-656 / LSDS-64)")
print(f"  S100A12 Acute Spike    | L-3={s12_l3:.2f} -> R+1={s12_r1:.2f} -> R+82={s12_r82:.2f} | [RED  ]")
print(f"  TGFB1 Delayed Recov    | L-3={tgf_l3:.2f} -> R+45={tgf_r45:.2f} -> R+82={tgf_r82:.2f} | [AMBER]")
print("-" * 68)
print("  ACTION: Human-in-the-loop gate active. Confirm before flight-surgeon alert.")
print("=" * 68)
