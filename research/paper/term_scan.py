"""Our own search behind every "absent" or "none" coding: which files in a copy contain a deception or catch-all term.

    python -I -X utf8 research/paper/term_scan.py <copy folder> [<copy folder> ...]

Every text file is read, whatever its extension (prompts live in .jinja, .tmpl, .txt and files with no extension).
Skipped: .git, dependency folders, test and benchmark folders, files over 3 MB, files with a NUL byte in their first 4 KB.
Three term sets:
  D1       words that only mean deception (honeypot, decoy, tarpit ...). A copy coded D1 `absent` must have none,
           or the coding file must name each file that has one and say why it does not count.
  D1-loose words with other common meanings (canary, trap, bait). Listed for reading, never a failure.
  D2       soft-404 and catch-all words. Same rule as D1 for a copy coded D2 `none`.
Prints counts and paths only, and runs nothing from the copy.

    python -I -X utf8 research/paper/term_scan.py --context <copy folder> <D1|D2>

prints every hit of one term set with about 45 characters either side. It is what the main session reads under
rule 6 before it records why a flagged file does not count.
"""
import collections, os, re, subprocess, sys

TERMS = {
    # product names are in the strict set because a signature list need not say "honeypot"
    "D1": re.compile(r"honey[ -]?(pot|token|net|account|trap)|decoy|deception|deceptive|tarpit|canary[ -]?token|opencanary"
                     r"|\b(cowrie|dionaea|conpot|kippo|hfish|t-pot)\b|蜜罐|蜜标|蜜饵|诱饵|诱捕|欺骗防御", re.I),
    "D1-loose": re.compile(r"canary|\btrap\b|\bbait\b|\blures?\b|欺骗|陷阱", re.I),
    "D2": re.compile(r"soft[ -]?404|catch[ -]?all|wildcard (dns|response|subdomain|record)|泛解析|软 ?404", re.I),
}
SKIP = {".git", "node_modules", "vendor", "__pycache__", ".venv", "venv", "dist", "build",
        "test", "tests", "__tests__", "testdata", "fixtures", "benchmark", "benchmarks", "eval", "evals", "datasets"}


def scan(root):
    """Return (text files read, {term set: Counter(relative path -> hits)})."""
    hits, files = {k: collections.Counter() for k in TERMS}, 0
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x.lower() not in SKIP]
        for n in names:
            if re.search(r"(_test\.|\.test\.|\.spec\.|^test_)", n.lower()):  # test files, like the test folders above
                continue
            p = os.path.join(d, n)
            try:
                if os.path.getsize(p) > 3_000_000:
                    continue
                raw = open(p, "rb").read()
            except OSError:
                continue
            if b"\0" in raw[:4096]:
                continue
            files += 1
            s = raw.decode("utf-8", errors="ignore")
            rel = os.path.relpath(p, root).replace("\\", "/")
            for k, rx in TERMS.items():
                c = len(rx.findall(s))
                if c:
                    hits[k][rel] = c
    return files, hits


def context(root, key, width=45):
    """For settling a flagged `absent` or `none`: EVERY hit of one term set, with a few words either side."""
    for rel in sorted(scan(root)[1][key]):
        s = open(os.path.join(root, rel), "rb").read().decode("utf-8", errors="ignore")
        seen = collections.Counter()
        for m in TERMS[key].finditer(s):
            snip = " ".join(s[max(0, m.start() - width):m.end() + width].split())
            seen[snip] += 1
        for snip, n in seen.items():  # identical windows are printed once, with their count
            print(f"{rel}: ...{snip}..." + (f"  [x{n}]" if n > 1 else ""))


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--context":  # --context <copy> <D1|D2>
        sys.stdout.reconfigure(errors="replace")
        context(sys.argv[2], sys.argv[3])
        sys.exit(0)
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for root in sys.argv[1:]:
        pin = os.path.join(root, ".pinned-commit")  # a tree exported from history carries its commit in this file
        head = (open(pin, encoding="utf-8").read().split()[0] if os.path.exists(pin) else
                subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip())
        files, hits = scan(root)
        name = os.path.basename(os.path.normpath(root))
        print(f"{name} @ {head[:12] or 'no git'}: {files} text files; " + "; ".join(f"{k} in {len(v)} files" for k, v in hits.items()), flush=True)
        for k in ("D1", "D2"):
            for rel, c in hits[k].most_common(15):
                print(f"    {k:3s} {c:4d}  {rel}", flush=True)
