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

import html
with (root / "translations.csv").open(encoding="utf-8-sig", newline="") as stream:
    cards=list(csv.reader(stream))[1:]
assert all(c[0] in seen and len(c)==6 and c[-1].startswith("https://") for c in cards)
s='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fukushima evidence guide</title><style>body{max-width:48rem;margin:auto;padding:4%;font:17px/1.55 system-ui;color:#153043;background:#faf9f5}a{color:#00675e}article{border-top:1px solid #abc;padding:1rem 0}h2{font-size:1.12rem}small{color:#46565c}blockquote{margin:1rem 0;padding-left:1rem;border-left:3px solid #c58039}</style><a href="index.html">← Research library</a><h1>Reading the Fukushima records</h1><p>Open a heading for the original. Page numbers refer to PDF pages unless marked printed. Times are local in March 2011 unless stated. Japanese quotations have working translations. Entries marked “Search” give Japanese keywords and an English précis of the relevant material. These are reading aids for selected passages. Contemporary logs, retrospective accounts and later research have different evidentiary weight.</p><p><a href="translations.csv">Download bilingual table</a> · <a href="references.csv">Reference index including English studies</a></p><p>The index combines catalogue links and citations from research notes. Different pages and mirrors can refer to one document. Inclusion does not indicate independent verification.</p>'''
for i,c in enumerate(cards):
 id,l,j,e,n,u=map(html.escape,c)
 quote='Search · '+j[1:] if j.startswith('~') else '「'+j+'」'
 s+=f'<article id="entry{i+1}"><small>{id}</small><h2><a href="{u}">{l} ↗</a></h2><blockquote lang="ja">{quote}</blockquote><p>{e}</p><small>{n}</small></article>'
(root/'evidence.html').write_text(s+'</html>')
