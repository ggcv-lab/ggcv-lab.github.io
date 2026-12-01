"""Build _data/publications.yml from the CV LaTeX (main.tex order + refs.bib).

Usage: python3 scripts/cv2pubs.py cv_latex/main.tex cv_latex/refs.bib _data/publications.yml
Requires: pip install "bibtexparser==1.4.1" pylatexenc pyyaml
"""
import re, sys, yaml, bibtexparser
from bibtexparser.bparser import BibTexParser
from pylatexenc.latex2text import LatexNodes2Text

main_tex, refs_bib, out_yml = sys.argv[1:4]
l2t = LatexNodes2Text()
tx = lambda s: re.sub(r"\s+", " ", l2t.latex_to_text(s or "")).strip().strip("{}").strip()

# Ordered (label, key, blue) from main.tex, skipping commented lines
items = []
for line in open(main_tex, encoding="utf-8"):
    if line.lstrip().startswith("%"):
        continue
    m = re.search(r"\\item\s*\[(\\blue\{)?([A-Z]+\d+)\}?\]\s*\\bibentry\{([^}]+)\}", line)
    if m:
        items.append((m.group(2), m.group(3), bool(m.group(1))))

parser = BibTexParser(common_strings=True)
parser.ignore_nonstandard_types = False
db = {e["ID"].lower(): e for e in bibtexparser.load(open(refs_bib, encoding="utf-8"), parser).entries}

def split_authors(s):
    out, depth, cur, i = [], 0, "", 0
    while i < len(s):
        if s[i] == "{": depth += 1
        elif s[i] == "}": depth -= 1
        if depth == 0 and s[i:i+5] == " and ":
            out.append(cur); cur = ""; i += 5; continue
        cur += s[i]; i += 1
    return [a.strip() for a in out + [cur] if a.strip()]

FAMILY_FIRST = {"j29"}  # bib lists names as "Family Given" without commas
ME = {"kyle gao", "k. gao", "gao kyle", "kyle yilin gao", "yi lin gao"}

def strip_outer(s):
    s = s.strip()
    while s.startswith("{") and s.endswith("}") and split_authors(s[1:-1]) != [s[1:-1]] or (s.startswith("{{") and s.endswith("}}")):
        s = s[1:-1].strip()
    return s

def author(a, swap=False):
    me = "\\textbf" in a
    name = tx(a)
    if name.lower() == "others":
        return {"name": "et al.", "me": False}
    if "," in name:
        last, first = [p.strip() for p in name.split(",", 1)]
        name = f"{first} {last}".strip()
    elif swap and len(name.split()) == 2:
        name = " ".join(reversed(name.split()))
    me = me or name.lower() in ME
    return {"name": name, "me": me}

SECTIONS = [("J", "journal", "Peer-Reviewed Journal Papers"),
            ("C", "conference", "Peer-Reviewed Conference Papers"),
            ("PR", "preprint", "Preprints Under Peer Review"),
            ("O", "thesis", "Theses")]
out = []
for prefix, sid, title in SECTIONS:
    sec = {"id": sid, "title": title, "items": []}
    for label, key, blue in items:
        if re.match(rf"^{prefix}\d+$", label) is None:
            continue
        e = db[key.lower()]
        venue = tx(e.get("journal") or e.get("booktitle") or e.get("school") or e.get("howpublished") or "")
        det = []
        if e.get("volume"): det.append(f"vol. {tx(e['volume'])}")
        if e.get("number"): det.append(f"no. {tx(e['number'])}")
        if e.get("pages"):
            p = tx(e["pages"]).replace("--", "–")
            det.append(("pp. " if "–" in p or "-" in p else "p. ") + p)
        note = tx(e.get("note", "")).rstrip(".")
        m = re.search(r"10\.\d{4,9}/[^\s}]+", e.get("note", "") or "")
        doi = (e.get("doi") or (m.group(0) if m else "")).strip()
        note = re.sub(r"\\?doi:?\s*10\.\S+", "", note, flags=re.I).strip(" ,;")
        if e["ENTRYTYPE"] == "unpublished": venue = ""
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
        sec["items"].append({
            "label": label, "key": key, "first_author": blue,
            "authors": [author(a, swap=key.lower() in FAMILY_FIRST) for a in split_authors(strip_outer(e.get("author", "")))],
            "title": tx(e.get("title", "")).rstrip("."),
            "venue": venue, "details": ", ".join(det),
            "year": tx(e.get("year", "")), "note": note,
            "doi": doi, "url": (e.get("url") or "").strip(), "type": e["ENTRYTYPE"],
        })
    out.append(sec)

yaml.safe_dump({"sections": out}, open(out_yml, "w", encoding="utf-8"), allow_unicode=True, sort_keys=False, width=1000)
for s in out:
    print(s["id"], len(s["items"]))
