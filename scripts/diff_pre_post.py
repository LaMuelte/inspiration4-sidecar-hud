import pandas as pd
import numpy as np
from scipy import stats
from pathlib import Path

base = Path.home() / "Documents" / "NASA OSDR DATA SET" / "phase2_execution"
df = pd.read_csv(base / "outputs" / "harmonized_clinical_matrix.csv")

meta_cols = ["sample_key", "crew_id", "timepoint", "phase"]
feat_cols = [c for c in df.columns if c not in meta_cols]

rows = []
for col in feat_cols:
    vals = pd.to_numeric(df[col], errors="coerce")
    if vals.notna().sum() < 8:
        continue
    tmp = pd.DataFrame({"crew_id": df["crew_id"], "phase": df["phase"], "val": vals}).dropna()
    piv = tmp.groupby(["crew_id", "phase"])["val"].mean().unstack()
    if "Pre" not in piv or "Post" not in piv:
        continue
    piv = piv.dropna(subset=["Pre", "Post"])
    if len(piv) < 3:
        continue
    diff = piv["Post"] - piv["Pre"]
    if np.isclose(diff.std(ddof=1), 0):
        continue
    t_stat, p_val = stats.ttest_rel(piv["Post"], piv["Pre"])
    rows.append({
        "feature": col,
        "panel": col.split("__", 1)[0],
        "n_crew": len(piv),
        "mean_pre": round(piv["Pre"].mean(), 4),
        "mean_post": round(piv["Post"].mean(), 4),
        "mean_delta": round(diff.mean(), 4),
        "t_stat": round(float(t_stat), 4),
        "p_value": float(p_val),
    })

res = pd.DataFrame(rows).sort_values("p_value").reset_index(drop=True)
n = len(res)
res["fdr_bh"] = np.minimum.accumulate((res["p_value"] * n / (np.arange(n) + 1))[::-1])[::-1].clip(0, 1)

out = base / "outputs" / "pre_vs_post_diff.csv"
res.to_csv(out, index=False)
print(f"[OK] Tested {n} features -> {out.name}")
print(res.head(15).to_string(index=False))
