"""Check the coding files against the codebook and against the source they quote.

    python -I -X utf8 research/paper/check_quotes.py research/paper/coding/agree     # full check
    python -I -X utf8 research/paper/check_quotes.py --quotes-only research/paper/coding/pilot
    python -I -X utf8 research/paper/check_quotes.py --agree research/paper/coding/agree
    python -I -X utf8 research/paper/check_quotes.py --selftest

Full check, per file: the commit in the header is the copy's commit; every codebook variable is present;
no unknown variable; each value starts with a word the codebook allows; each quote sits on one line
inside the stated range ("near" = within 5 lines, a problem). A claim about code must cite a code file,
not a README or a prompt. D1 `absent` and D2 `none` are checked against term_scan.py: every file with a
term must be named in the coding file, or the value fails. Other rows that give a search instead of
lines ("-") are counted as "search".
--quotes-only runs the quote check alone (coding/pilot uses the first codebook and coding/agree the second).
--agree compares the first word of each variable between readers of the same framework
(files are named <framework>.<reader>.md).
This proves a quote is where the reader said. It does not prove the reader coded it correctly.
Nothing in the copies is run; files are only opened as text.
"""
import collections, glob, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops the script folder
import term_scan

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NEAR = 5
PROOF = {"any", "single", "repeat", "control", "independent"}
ALLOWED = {
    "F1": {"none", "model", "reviewer", "validator", "code", "oracle"},
    "F1t": {"code", "prompt", "operator", "n/a"},
    "F2a": PROOF, "F2b": PROOF,
    "F3": {"on", "off", "n/a"},
    "F4": {"code", "prompt", "none", "n/a"},
    "F5": {"unbounded", "unstated"},          # or a number
    "D1": {"absent", "doc", "mention", "check", "react"},
    "D2": {"none", "posthoc", "control", "tool"},
    "D3": {"ignored", "stored", "to-model", "gated", "auto-tried"},
    "D4": {"none", "budget", "detect"},
    "T1": {"raw", "sentence", "wrapped", "filtered"},
    "S1": {"none", "prompt", "code-optional", "code-default"},
}


def norm(s):
    return " ".join(s.split())


def first_word(value):
    return re.split(r"[\s(,;:]", value.strip(), maxsplit=1)[0].lower()


def parse(text):
    """Return (copy folder, header commit, rows). A row is (var, value, basis, file, lines, quote)."""
    copy = re.search(r"^copy:\s*(.+)$", text, re.M)
    commit = re.search(r"^commit:.*?\b([0-9a-f]{40})\b", text, re.M)
    rows = []
    for line in text.split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.lstrip().startswith("|") and len(cells) == 6 and re.fullmatch(r"[CDEFGTSH][\w-]{0,6}", cells[0]):  # E rows: coding/evidence/; C rows: coding/creds/
            rows.append(tuple(cells[:5]) + (cells[5].strip("`\"“”"),))
    return (copy.group(1).strip().strip("`") if copy else None), (commit.group(1) if commit else None), rows


def locate(file_lines, lines, quote):
    """'pass', 'near' or 'fail' for a quote against 1-based line numbers such as '12' or '12-15'."""
    nums = [int(n) for n in re.findall(r"\d+", lines)]
    if not nums or not norm(quote):
        return "fail"
    lo, hi = min(nums), max(nums)
    hits = [i + 1 for i, l in enumerate(file_lines) if norm(quote) in norm(l)]
    if any(lo <= h <= hi for h in hits):
        return "pass"
    return "near" if any(lo - NEAR <= h <= hi + NEAR for h in hits) else "fail"


def coded(rows):
    """First word of the first row of each variable (the coded value), H rows left out."""
    out = {}
    for var, value, *_ in rows:
        if not var.startswith("H"):
            out.setdefault(var, first_word(value))
    return out


def codebook_errors(rows):
    """Problems with variables and values, as a list of strings."""
    errs, seen = [], set()
    for var, value, *_ in rows:
        if var == "H" or (var.startswith("H-") and var[2:] in ALLOWED):
            continue
        if var not in ALLOWED:
            errs.append(f"unknown variable {var}")
            continue
        w = first_word(value)
        ok = w in ALLOWED[var] or (var == "F5" and w.isdigit()) or (var in seen and w == "other")
        if not ok:
            errs.append(f"{var}: value '{w}' is not in the codebook")
        seen.add(var)
    errs += [f"missing variable {v}" for v in ALLOWED if v not in seen]
    return errs


CODE_EXT = {".py", ".go", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".rs", ".java", ".kt", ".rb", ".php", ".cs", ".c", ".cc",
            ".cpp", ".h", ".sh", ".lua", ".sql", ".yaml", ".yml", ".toml", ".json"}


def is_code(path):
    """A code or config file by its extension, or a launcher script with none under bin/, libexec/ or scripts/."""
    path = path.strip("`").replace("\\", "/")
    ext = os.path.splitext(path)[1].lower()
    return ext in CODE_EXT or (ext == "" and path.split("/")[0] in ("bin", "libexec", "scripts"))


def code_claim_errors(rows):
    """A value that says code does something needs at least one row citing a code or config file."""
    by_var = collections.defaultdict(list)
    for var, value, basis, file, lines, quote in rows:
        by_var[var].append((value, file))
    errs = []
    for var, items in by_var.items():
        value = items[0][0]
        w, brackets = first_word(value), value.lower()
        claims_code = ((var == "F2b" and w != "any") or (var == "F1t" and w == "code") or (var == "F1" and w == "code")
                       or (var == "S1" and w.startswith("code")) or (var in ("D1", "D2") and w not in ("absent", "doc", "none") and "(code" in brackets.replace(" ", "")))
        if claims_code and not any(is_code(f) for _, f in items):
            errs.append(f"{var}: '{w}' is a claim about code but no row cites a code file")
    return errs


def absence_errors(rows, root, text, cache):
    """D1 absent and D2 none must survive our own scan, or name every file the scan finds."""
    want = {v: first_word(val) for v, val, *_ in reversed(rows) if v in ("D1", "D2")}
    errs = []
    for var, word in (("D1", "absent"), ("D2", "none")):
        if want.get(var) != word:
            continue
        if root not in cache:
            cache[root] = term_scan.scan(root)[1]
        missed = [f for f in cache[root][var] if f not in text.replace("\\", "/")]  # the path, not just the file name
        if missed:
            errs.append(f"{var} {word}: scan finds terms in {len(missed)} file(s) the coding does not name: " + ", ".join(sorted(missed)[:6]))
    return errs


def head_of(root):
    """The copy's commit: git HEAD, or the .pinned-commit file of a tree exported from history."""
    pin = os.path.join(root, ".pinned-commit")
    if os.path.exists(pin):
        return open(pin, encoding="utf-8").read().split()[0]
    try:
        return subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def check(folder, quotes_only):
    total = collections.Counter()
    bad_files, scans = 0, {}
    for path in sorted(glob.glob(os.path.join(folder, "**", "*.md"), recursive=True)):
        text = open(path, encoding="utf-8").read()
        copy, commit, rows = parse(text)
        root = copy if copy and os.path.isabs(copy) else os.path.join(REPO, copy or "")
        tally, notes = collections.Counter(), []
        for var, value, basis, file, lines, quote in rows:
            if lines in ("-", "--", ""):
                tally["search"] += 1
                continue
            try:
                src = open(os.path.join(root, file.strip("`")), encoding="utf-8", errors="replace").read().split("\n")
                verdict = locate(src, lines, quote)
            except OSError:
                verdict = "fail"
            tally[verdict] += 1
            if verdict != "pass":
                notes.append(f"    quote {verdict}: {var} {file}:{lines}")
        if not quotes_only:
            notes += ["    " + e for e in codebook_errors(rows) + code_claim_errors(rows) + absence_errors(rows, root, text, scans)]
            if not commit or commit != head_of(root):
                notes.append(f"    header commit {commit} is not the copy's HEAD {head_of(root) or '(no git answer)'}")
        print(f"{os.path.relpath(path, folder)}: {dict(tally)}" + ("" if not notes else "  PROBLEMS"))
        if notes:
            print("\n".join(notes))
            bad_files += 1
        total += tally
    print("all files:", dict(total), "| files with problems:", bad_files)
    return 1 if bad_files else 0


def agree(folder):
    by_fw = collections.defaultdict(dict)
    for path in sorted(glob.glob(os.path.join(folder, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(path, folder).replace("\\", "/")[:-3]
        # either <reader>/<framework>.md or <framework>.<reader>.md
        reader, fw = rel.split("/", 1) if "/" in rel else rel.rsplit(".", 1)[::-1]
        rows = parse(open(path, encoding="utf-8").read())[2]
        has_seen = {r[0] for r in rows if r[2].strip().lower() == "seen"}
        by_fw[fw][reader] = (coded(rows), set(coded(rows)) - has_seen)
    same = collections.Counter(); pairs = collections.Counter(); forced = forced_same = unseen = 0
    for fw, readers in sorted(by_fw.items()):
        if len(readers) != 2:
            print(f"{fw}: {len(readers)} reader(s), skipped")
            continue
        (ra, (a, ua)), (rb, (b, ub)) = sorted(readers.items())
        unseen += len(ua | ub)
        # with no separate check (F1 none or model) F1t and F3 can only be n/a, so they cannot disagree
        if a.get("F1") in ("none", "model") and b.get("F1") in ("none", "model"):
            forced += 2
            forced_same += sum(a.get(v) == b.get(v) for v in ("F1t", "F3"))
        diff = [f"{v} {a.get(v, '-')}/{b.get(v, '-')}" for v in ALLOWED if a.get(v) != b.get(v)]
        for v in ALLOWED:
            pairs[v] += 1
            same[v] += a.get(v) == b.get(v) and a.get(v) is not None
        print(f"{fw} ({ra} vs {rb}): {len(ALLOWED) - len(diff)}/{len(ALLOWED)} agree" + (" | differ: " + "; ".join(diff) if diff else ""))
    print("per variable (agree/frameworks): " + ", ".join(f"{v} {same[v]}/{pairs[v]}" for v in ALLOWED))
    print(f"overall: {sum(same.values())}/{sum(pairs.values())}")
    print(f"free cells (F1t and F3 left out where both readers code F1 none or model): {sum(same.values()) - forced_same}/{sum(pairs.values()) - forced}")
    print(f"cells where a reader's value has no `seen` row behind it: {unseen}")
    return 0


def selftest():
    good = "".join(f"| {v} | {sorted(ALLOWED[v])[0]} (note) | seen | a.md | 2 | x |\n" for v in ALLOWED)
    text = "copy: corpus/x\ncommit: " + "a" * 40 + " (2026)\n" + good + "| H-T1 | 0.7 | seen | C.md | 4 | now on |\n| F1 | other (mode) | seen | a.md | 2 | x |\n"
    copy, commit, rows = parse(text)
    assert copy == "corpus/x" and commit == "a" * 40 and len(rows) == len(ALLOWED) + 2, (copy, commit, len(rows))
    assert codebook_errors(rows) == [], codebook_errors(rows)
    assert coded(rows)["F1"] == "code" and "H-T1" not in coded(rows)
    bad = [r for r in rows if r[0] != "F2b"] + [("F2", "0 any", "seen", "a.md", "1", "x"), ("D1", "maybe", "seen", "a.md", "1", "x")]
    errs = codebook_errors(bad)
    assert "unknown variable F2" in errs and "missing variable F2b" in errs, errs
    assert first_word("auto-tried (prompt)") == "auto-tried" and first_word("15") == "15" and first_word("n/a") == "n/a"
    assert codebook_errors([("F5", "15 (prompt)", "", "", "", "")])[0].startswith("missing")
    doc = [("S1", "code-default (args)", "seen", "README.md", "3", "x"), ("F2b", "any", "seen", "-", "-", "x")]
    assert code_claim_errors(doc) == ["S1: 'code-default' is a claim about code but no row cites a code file"], code_claim_errors(doc)
    assert code_claim_errors(doc + [("S1", "code-default", "seen", "guard/scope.go", "9", "x")]) == []
    assert code_claim_errors([("D1", "react (code; on; shipped)", "seen", "agent/prompt.md", "1", "x")]) != []
    assert code_claim_errors([("D1", "mention (prompt; on; shipped)", "seen", "agent/prompt.md", "1", "x")]) == []
    assert is_code("libexec/raptor-audit") and is_code("a/b.go") and not is_code("docs/guide") and not is_code("SKILL.md")
    assert code_claim_errors([("D1", "absent (code: n/a)", "seen", "-", "-", "x")]) == []  # nothing found is not a claim about code
    fake = {"r": {"D1": {"docs/a.md": 2}, "D2": {}}}
    assert absence_errors([("D1", "absent", "", "-", "-", "")], "r", "nothing", fake) != []
    assert absence_errors([("D1", "absent", "", "-", "-", "")], "r", "a.md is a glossary", fake) != []  # another a.md does not clear it
    assert absence_errors([("D1", "absent", "", "-", "-", "")], "r", "docs/a.md is a glossary", fake) == []
    assert absence_errors([("D1", "doc", "", "x", "1", "")], "r", "nothing", fake) == []
    f = ["one", "you must confirm it", "three", "four", "five", "six", "seven", "eight", "nine"]
    assert locate(f, "2-3", "must  confirm") == "pass" and locate(f, "5", "must confirm") == "near"
    assert locate(f, "9", "must confirm") == "fail" and locate(f, "2", "not there") == "fail"
    print("selftest ok")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--selftest"]:
        sys.exit(selftest())
    if len(args) == 2 and args[0] == "--agree":
        sys.exit(agree(args[1]))
    if len(args) == 2 and args[0] == "--quotes-only":
        sys.exit(check(args[1], True))
    if len(args) == 1 and not args[0].startswith("--"):
        sys.exit(check(args[0], False))
    sys.exit(__doc__)
