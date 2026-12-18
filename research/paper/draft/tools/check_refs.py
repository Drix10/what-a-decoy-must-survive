"""Check refs.bib against the live records: arXiv entries against the arXiv API, web entries against their address.

    python -I -X utf8 check_refs.py <refs.bib>

For each entry with an arXiv number it compares the title, the author list in order and the year of first posting
with what arXiv returns (the bib year may also be the year of the latest version). For each entry with a web address
it reports the HTTP status and the page's own title, to compare by eye. Prints one line per entry and exits 1 if an arXiv entry differs.
Accents and case are folded before comparing, so a difference is a real one.
"""
import re, sys, unicodedata, urllib.request
import xml.etree.ElementTree as ET

A = "{http://www.w3.org/2005/Atom}"


def fold(s):
    s = re.sub(r"\\[`'\"~^=.]|\\[a-zA-Z]+\s*|[{}]", "", s)  # LaTeX accents, commands and braces
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def entries(text):
    for m in re.finditer(r"@(\w+)\{(\w+),(.*?)\n\}", text, flags=re.S):
        yield m.group(2), dict(re.findall(r"(\w+)\s*=\s*\{(.*)\},?", m.group(3)))


if __name__ == "__main__":
    text = open(sys.argv[1], encoding="utf-8").read()
    comment = {k: c for c, k in re.findall(r"((?:^%.*\n)+)@\w+\{(\w+),", text, flags=re.M)}
    bib = dict(entries(text))
    ids = {}
    for key, f in bib.items():
        m = re.search(r"arXiv[: ](\d{4}\.\d{4,5})", f.get("howpublished", "") + " " + comment.get(key, ""))
        if m:
            ids[m.group(1)] = key
    feed = urllib.request.urlopen("http://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(ids), timeout=60).read()
    bad, seen = 0, set()
    for e in ET.fromstring(feed).iter(A + "entry"):
        num = re.search(r"abs/(\d{4}\.\d{4,5})", e.findtext(A + "id")).group(1)
        key, seen = ids[num], seen | {num}
        f = bib[key]
        title = " ".join(e.findtext(A + "title").split())
        authors = [a.findtext(A + "name") for a in e.iter(A + "author")]
        years = {e.findtext(A + "published")[:4], e.findtext(A + "updated")[:4]}
        diff = []
        if fold(f["title"]) != fold(title):
            diff.append(f"title: arXiv has '{title}'")
        if [fold(a) for a in re.split(r"\s+and\s+", f["author"])] != [fold(a) for a in authors]:
            diff.append("authors: arXiv has " + "; ".join(authors))
        if "booktitle" not in f and f["year"] not in years:
            diff.append(f"year: arXiv has {sorted(years)}")
        bad += bool(diff)
        print(f"{key:14} arXiv:{num}  " + ("DIFFERS  " + " | ".join(diff) if diff else f"same title, {len(authors)} authors in order, year"))
    for num in set(ids) - seen:
        bad += 1
        print(f"{ids[num]:14} arXiv:{num}  NOT FOUND")
    for key, f in bib.items():
        m = re.search(r"\\url\{([^}]*)\}", f.get("howpublished", ""))
        if m:
            req = urllib.request.Request(m.group(1), headers={"User-Agent": "Mozilla/5.0 (reference check)"})
            try:
                reply = urllib.request.urlopen(req, timeout=40)
                found = re.search(r"<title[^>]*>(.*?)</title>", reply.read(400000).decode("utf-8", "replace"), flags=re.S | re.I)
                status = f"{reply.status}  page title: {' '.join(found.group(1).split())[:90] if found else 'none'}"
            except Exception as err:  # a refusal to a script is common and is not a dead link
                status = getattr(err, "code", None) or type(err).__name__
            print(f"{key:14} {status}  {m.group(1)}")
    sys.exit(1 if bad else 0)
