import csv, re
from pathlib import Path

base = Path.home() / "Documents" / "NASA OSDR DATA SET" / "phase2_execution"
data = base / "data"
out = base / "outputs" / "harmonized_clinical_matrix.csv"
out.parent.mkdir(parents=True, exist_ok=True)

sources = [
    ("cbc", data / "OSD-569" / "LSDS-7_Complete_Blood_Count_CBC_TRANSFORMED.csv"),
    ("cmp", data / "OSD-575" / "LSDS-8_Comprehensive_Metabolic_Panel_CMP_TRANSFORMED.csv"),
    ("alamar", data / "OSD-575" / "LSDS-8_Multiplex_serum.immune.AlamarPanel_TRANSFORMED.csv"),
    ("eve_cardio", data / "OSD-575" / "LSDS-8_Multiplex_serum_cardiovascular_EvePanel_TRANSFORMED.csv"),
    ("eve_immune", data / "OSD-575" / "LSDS-8_Multiplex_serum_immune_EvePanel_TRANSFORMED.csv"),
]

def parse_key(raw):
    m = re.match(r"^(C\d+)_[^_]+_([LR][+-]\d+)", raw.strip())
    if not m:
        return None, None, None
    crew, tp = m.group(1), m.group(2)
    phase = "Pre" if tp.startswith("L-") else "Post"
    return f"{crew}_{tp}", crew, tp, phase

merged = {}
all_cols = ["sample_key", "crew_id", "timepoint", "phase"]

for prefix, path in sources:
    with path.open(encoding="utf-8-sig", errors="replace") as f:
        reader = csv.reader(f)
        header = next(reader)
        val_cols = [f"{prefix}__{c}" for c in header[1:]]
        all_cols.extend(val_cols)
        for row in reader:
            if not row:
                continue
            parsed = parse_key(row[0])
            if not parsed or parsed[0] is None:
                continue
            key, crew, tp, phase = parsed
            rec = merged.setdefault(key, {"sample_key": key, "crew_id": crew, "timepoint": tp, "phase": phase})
            for col_name, val in zip(val_cols, row[1:]):
                rec[col_name] = val

keys_sorted = sorted(merged.keys())
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=all_cols)
    w.writeheader()
    for k in keys_sorted:
        w.writerow(merged[k])

print(f"[OK] Wrote {out.name}: {len(keys_sorted)} harmonized samples x {len(all_cols)} columns")
