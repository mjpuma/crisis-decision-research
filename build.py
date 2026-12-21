"""Rebuild the offline and Pages search index from catalog.csv."""
import csv
import json
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
with (root / "catalog.csv").open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
seen = set()
for row in rows:
    if None in row or None in row.values() or not all(row[k] for k in ("title","id","url","topic","type")):
        raise ValueError(f"Missing or extra fields at {row.get('id')}")
    url = urlsplit(row["url"])
    if url.scheme != "https" or not url.hostname or row["id"] in seen:
        raise ValueError(row["id"])
    seen.add(row["id"])
(root / "data.js").write_text("const records=" + json.dumps(rows,ensure_ascii=False,indent=1) + ";",encoding="utf-8")
print(len(rows), "records")
