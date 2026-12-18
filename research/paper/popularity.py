"""Stars, forks and last push of each framework's public repository, from the GitHub API, for weighting the counts.

    python -I -X utf8 popularity.py <versions.tsv> <out.tsv>

One request per repository, with the token in GITHUB_TOKEN if one is set (without it GitHub allows 60 an hour).
A repository that GitHub reports as missing or blocked (404, 410, 451) is written as `gone`; any other error stops the script.
The values are a snapshot on the date in the file's first line; they move every day and rank nothing.
"""
import csv, datetime, json, os, re, sys, urllib.request

versions, out = sys.argv[1:3]
rows = [r for r in csv.DictReader(open(versions, encoding="utf-8"), delimiter="\t") if "@" not in r["framework"] and not r["framework"].startswith("(")]  # skip the later commit and the catalog
today = datetime.date.today().isoformat()
lines = [f"# GitHub API, read {today}", "framework\trepository\tstars\tforks\tpushed\tarchived"]
for r in rows:
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", r["source"])
    if not m:
        lines.append(f"{r['framework']}\t-\t-\t-\t-\t-")
        continue
    repo = m.group(1).removesuffix(".git")
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}")
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        j = json.load(urllib.request.urlopen(req, timeout=20))
        lines.append(f"{r['framework']}\t{repo}\t{j['stargazers_count']}\t{j['forks_count']}\t{j['pushed_at'][:10]}\t{str(j['archived']).lower()}")
    except urllib.error.HTTPError as e:
        if e.code not in (404, 410, 451):
            raise
        lines.append(f"{r['framework']}\t{repo}\tgone ({e.code})\t-\t-\t-")
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(len(rows), "rows")
