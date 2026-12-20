import json, urllib.request
from pathlib import Path

studies = ["569", "570", "571", "575"]
out_dir = Path.home() / "Documents" / "NASA OSDR DATA SET" / "phase2_execution" / "logs"
out_dir.mkdir(parents=True, exist_ok=True)

for sid in studies:
    url = f"https://osdr.nasa.gov/osdr/data/osd/files/{sid}"
    req = urllib.request.Request(url, headers={"User-Agent": "GRD-OSDR-Research"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    files = data.get("studies", {}).get(f"OSD-{sid}", {}).get("study_files", [])
    out_file = out_dir / f"osd_{sid}_files.json"
    out_file.write_text(json.dumps(files, indent=2), encoding="utf-8")
    print(f"[OK] OSD-{sid}: {len(files)} files indexed -> {out_file.name}")
