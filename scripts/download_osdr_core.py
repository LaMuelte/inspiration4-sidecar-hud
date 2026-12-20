import json, urllib.request
from pathlib import Path

base = Path.home() / "Documents" / "NASA OSDR DATA SET" / "phase2_execution"
logs = base / "logs"
data_dir = base / "data"
data_dir.mkdir(parents=True, exist_ok=True)

targets = {
    "569": [
        "LSDS-7_Complete_Blood_Count_CBC_TRANSFORMED.csv",
        "OSD-569_metadata_OSD-569-ISA.zip",
    ],
    "570": [
        "OSD-570_metadata_OSD-570-ISA.zip",
    ],
    "571": [
        "OSD-571_metadata_OSD-571-ISA.zip",
        "GLDS-563_proteomics_plasma_metadata_all_samples_collapsed.csv",
        "GLDS-563_proteomics_Plasma_Proteomics_Processed_Data.xlsx",
        "GLDS-563_metabolomics_Plasma_Metabolomics_Processed_Data.xlsx",
        "GLDS-563_proteomics_EVP_Proteomics_Processed_Data.xlsx",
    ],
    "575": [
        "OSD-575_metadata_OSD-575-ISA.zip",
        "LSDS-8_Comprehensive_Metabolic_Panel_CMP_TRANSFORMED.csv",
        "LSDS-8_Multiplex_serum_immune_EvePanel_TRANSFORMED.csv",
        "LSDS-8_Multiplex_serum_cardiovascular_EvePanel_TRANSFORMED.csv",
        "LSDS-8_Multiplex_serum.immune.AlamarPanel_TRANSFORMED.csv",
    ],
}

for sid, names in targets.items():
    files = json.loads((logs / f"osd_{sid}_files.json").read_text(encoding="utf-8"))
    by_name = {f.get("file_name"): f.get("remote_url") for f in files}
    study_dir = data_dir / f"OSD-{sid}"
    study_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        rel_url = by_name.get(name)
        if not rel_url:
            print(f"[MISS] OSD-{sid} -> {name}")
            continue
        url = f"https://osdr.nasa.gov{rel_url}" if rel_url.startswith("/") else rel_url
        out_file = study_dir / name
        req = urllib.request.Request(url, headers={"User-Agent": "GRD-OSDR-Research"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            out_file.write_bytes(resp.read())
        print(f"[OK] OSD-{sid} -> {out_file.name} ({out_file.stat().st_size} bytes)")
