"""One author's blind coding of the 45 items that the blind check drew at random (AUTHOR-BLIND.md has the protocol).

    python -I -X utf8 research/paper/handcheck/author_blind.py sheet <folder outside the repository>
    python -I -X utf8 research/paper/handcheck/author_blind.py check <answers file>
    python -I -X utf8 research/paper/handcheck/author_blind.py score <answers file>
    python -I -X utf8 research/paper/handcheck/author_blind.py selftest

sheet     writes SHEET.md: the packet's own blocks for the 45 items, and under them the text of every line the packet
          points at, read from the pinned copy. It also writes ANSWERS.txt, one empty line per item, unless that file
          is already there. The sheet holds source text of the frameworks, so it goes outside the repository.
check     reads the answers and no value of the key: every item answered, every value a word of the codebook.
score     runs check, refuses if it fails, then compares with the key and with the checker's answers. Writes nothing.
selftest  scores the checker's own answers the same way and requires the counts that SCORE.txt records.
second <folder>      after the score: the sheet for a second look, not blind, at the items where the answer is not the settled value.
second-score <file>  counts the words of that second look. No settled value changes.

The items are those marked "drawn at random" in the two KEY.md files. Only `score` prints a value of the key.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
sys.path.insert(0, PAPER)  # -I drops the script folder
import check_quotes as cq, term_scan

SETS = (("core", "handcheck"), ("wider", "handcheck-wider"))
KIND = "drawn at random"
AROUND = 2  # lines of source shown either side of a cited line
WIDE = 300  # a longer source line is cut here


def key(folder):
    """(number, framework, variable, value, reason) for every item of a KEY.md."""
    return [(int(m.group(1)),) + m.groups()[1:] for l in open(os.path.join(PAPER, folder, "KEY.md"), encoding="utf-8")
            for m in [re.match(r"(\d+)\. (\S+) (\S+): (.*?) \| (.*)$", l.rstrip("\n"))] if m]


def drawn():
    """[(set, number, framework, variable)] of the items drawn at random, in packet order."""
    return [(name, n, fw, var) for name, folder in SETS for n, fw, var, _, why in key(folder) if KIND in why]


def blocks(folder):
    """The packet as {framework: (its bullet lines, {item number: (variable, its bullet lines)})}."""
    out, fw = {}, None
    for l in open(os.path.join(PAPER, folder, "PACKET.md"), encoding="utf-8").read().split("\n"):
        if l.startswith("# ") and not l.startswith("# Hand check"):
            fw, item = l[2:].strip(), None
            out[fw] = ([], {})
        elif m := re.match(r"## (\d+)\. (.+): (\S+)$", l):
            item = int(m.group(1))
            out[fw][1][item] = (m.group(3), [])
        elif l.startswith("- ") and fw:
            (out[fw][1][item][1] if item else out[fw][0]).append(l)
    return out


def source(root, rel):
    return open(os.path.join(root, rel), encoding="utf-8", errors="replace").read().split("\n")


def show(lines, marked):
    """The marked lines of a file with a little of what stands round them, as text for a code block."""
    keep = sorted({i for n in marked for i in range(max(1, n - AROUND), min(len(lines), n + AROUND) + 1)})
    out, last = [], 0
    for i in keep:
        if last and i > last + 1:
            out.append("    ...")
        out.append(f"{'>' if i in marked else ' '} {i:>5} | {lines[i - 1].rstrip()[:WIDE]}")
        last = i
    return "\n".join(out)


def sheet(out):
    os.makedirs(out, exist_ok=True)
    assert not os.path.abspath(out).startswith(cq.REPO + os.sep), "the sheet holds source text: write it outside the repository"
    items, s = drawn(), []
    s.append(f"# Blind coding of {len(items)} items\n\n"
             "Read `research/paper/CODEBOOK.md` first. For each item below, read the lines shown (open the file in the copy if you "
             "need more), then write your value in `ANSWERS.txt` beside this file, on the line that starts with the item's "
             "name, for example `core 2 unstated`. A value is one of the words in the item's codebook row; for F5 it may be a number.\n\n"
             "Until your answers are scored, do not open `KEY.md`, `ANSWERS.md`, `SCORE.txt`, `RESULTS.md`, anything under "
             "`coding/`, `values.tsv`, or the tables and figures of the paper that list values per framework.\n\n"
             "A line marked `>` is one the packet points at; the lines round it are there to make it readable.\n")
    for name, folder in SETS:
        packet = blocks(folder)
        for fw, (head, its) in packet.items():
            mine = [(n, var) for s_, n, f, var in items if s_ == name and f == fw]
            if not mine:
                continue
            s.append(f"\n# {fw}\n" + "\n".join(head))
            copy = next(re.match(r"- Copy: `([^`]+)` at `([0-9a-f]+)`", l) for l in head if l.startswith("- Copy:"))
            root = os.path.join(cq.REPO, copy.group(1))
            if not cq.head_of(root).startswith(copy.group(2)):
                s.append(f"\n**The copy on this machine is not at `{copy.group(2)}`: tell the person who made this sheet.**")
            cited = next((l for l in head if l.startswith("- Lines the readers cited")), "")
            for rel, nums in re.findall(r"`([^`]+)` \(([\d, ]+)\)", cited.split(":", 1)[-1]):
                s.append(f"\n`{rel}`\n````text\n{show(source(root, rel), {int(x) for x in nums.split(',')})}\n````")  # four ticks: source lines hold three
            for n, var in mine:
                assert its[n][0] == var, (fw, n, var, its[n][0])
                s.append(f"\n## {name} {n}: {fw}, {var}\n" + "\n".join(its[n][1]))
                hits = next((l for l in its[n][1] if l.startswith("- Files where a search")), "")
                for rel, _ in re.findall(r"`([^`]+)` \((\d+)\)", hits.split(":", 1)[-1]):  # D1 and D2 only
                    lines = source(root, rel)
                    marked = {i for i, t in enumerate(lines, 1) if term_scan.TERMS[var].search(t)}
                    more = "" if len(marked) <= 12 else f" (the first 12 of {len(marked)} lines with a hit)"
                    s.append(f"\n`{rel}`{more}\n````text\n{show(lines, set(sorted(marked)[:12]))}\n````")
                s.append(f"\nYour answer: the line `{name} {n}` of `ANSWERS.txt`.")
    open(os.path.join(out, "SHEET.md"), "w", encoding="utf-8", newline="\n").write("\n".join(s) + "\n")
    ans = os.path.join(out, "ANSWERS.txt")
    if not os.path.exists(ans):  # never written over: it may hold answers
        open(ans, "w", encoding="utf-8", newline="\n").write(
            "# One line per item: the item's name, then your value. Example: core 2 unstated\n"
            + "".join(f"{name} {n} \n" for name, n, _, _ in items))
    print(f"{len(items)} items on {len({(a, f) for a, _, f, _ in items})} frameworks; SHEET.md and ANSWERS.txt are in {out}")


def answers(path):
    return {(m.group(1), int(m.group(2))): m.group(3).strip() for l in open(path, encoding="utf-8")
            for m in [re.match(r"\s*(core|wider)\s+(\d+)[.:)]?\s+(\S.*)$", l)] if m}


def check(got):
    """Problems with the answers, found without a value of the key."""
    bad = []
    for name, n, fw, var in drawn():
        w = cq.first_word(got.get((name, n), ""))
        if not w:
            bad.append(f"{name} {n} ({fw}, {var}): no answer")
        elif not (w in cq.ALLOWED[var] or (var == "F5" and w.isdigit())):
            bad.append(f"{name} {n} ({fw}, {var}): '{w}' is not a value of {var}; the codebook has {', '.join(sorted(cq.ALLOWED[var]))}")
    return bad + [f"{a} {n}: not one of the {len(drawn())} items" for a, n in got if (a, n) not in {(x, y) for x, y, _, _ in drawn()}]


def compare(got):
    """Per item: (set, number, framework, variable, the answer, the settled value, the checker's value), first words."""
    rows = []
    for name, folder in SETS:
        theirs = {int(m.group(1)): m.group(2) for l in open(os.path.join(PAPER, folder, "ANSWERS.md"), encoding="utf-8")
                  for m in [re.match(r"\s*(\d+)[.:)]?\s+(.*)", l)] if m}
        rows += [(name, n, fw, var, cq.first_word(got[(name, n)]), cq.first_word(val), cq.first_word(theirs[n]))
                 for n, fw, var, val, why in key(folder) if KIND in why]
    return rows


def score(path):
    got = answers(path)
    if bad := check(got):
        print("\n".join(bad) + "\nnot scored: correct the lines above first, before the key is opened")
        return 1
    rows = compare(got)
    split = [r for r in rows if r[5] != r[6]]
    print(f"items {len(rows)}; same as the settled value {sum(r[4] == r[5] for r in rows)}; same as the checker {sum(r[4] == r[6] for r in rows)}")
    print(f"on the {len(split)} items where the settled value and the checker differ: with the settled value "
          f"{sum(r[4] == r[5] for r in split)}, with the checker {sum(r[4] == r[6] for r in split)}, with neither "
          f"{sum(r[4] not in r[5:7] for r in split)}")
    for r in rows:
        if r[4] != r[5] or r[4] != r[6]:
            print(f"  {r[0]} {r[1]}. {r[2]} {r[3]}: author {r[4]} | settled {r[5]} | checker {r[6]}")
    return 0


def selftest():
    """The checker's own answers, scored by compare(), must give what SCORE.txt records for the random items."""
    for name, folder in SETS:
        theirs = {(name, n): v for n, v in ((int(m.group(1)), m.group(2)) for l in open(os.path.join(PAPER, folder, "ANSWERS.md"), encoding="utf-8")
                                             for m in [re.match(r"\s*(\d+)[.:)]?\s+(.*)", l)] if m)}
        mine = [r for r in compare({**{(a, n): "x" for a, n, _, _ in drawn()}, **theirs}) if r[0] == name]
        want = re.search(rf"'{KIND}': (\d+) of (\d+)", open(os.path.join(PAPER, folder, "SCORE.txt"), encoding="utf-8").read())
        assert (sum(r[4] == r[5] for r in mine), len(mine)) == tuple(map(int, want.groups())), (name, want.groups())
        assert all(r[4] == r[6] for r in mine)
    assert check({(a, n): "unbounded" if v == "F5" else sorted(cq.ALLOWED[v])[0] for a, n, _, v in drawn()}) == []
    assert len(check({})) == len(drawn()) and "not a value" in check({(a, n): "maybe" for a, n, _, _ in drawn()})[0]
    print("selftest passed:", len(drawn()), "items")


MINE = os.path.join(HERE, "author-blind-answers.txt")
WORDS = ("settled", "mine", "checker", "unsure")
MOVERS = ("hackingBuddyGPT D3", "agent-zero F2a")  # alone they move a count of the paper's blind table (draft/numbers.py prints them)


def differ():
    """The items on which the blind answer is not the settled value, the two that move a count first."""
    return sorted((r for r in compare(answers(MINE)) if r[4] != r[5]), key=lambda r: f"{r[2]} {r[3]}" not in MOVERS)


def second(out):
    """The sheet for a second look, which is not blind: per item the three values, the settled file's cited lines and the checker's reason."""
    os.makedirs(out, exist_ok=True)
    rows = differ()
    s = [f"# Second look at {len(rows)} items (not blind)\n\n"
         "Your blind answer on each of these items is not the settled value. Read the lines again (they are in `SHEET.md` under the same "
         "heading, and in the copy) with all three values in view, then write one word on the item's line of `SECOND-LOOK.txt`, and a "
         "few words of reason after it:\n\n"
         "- `settled`: the settled value is right\n- `mine`: I keep my blind answer\n- `checker`: the checker's value is right, where it is a third value\n- `unsure`\n\n"
         f"The first {len(MOVERS)} items are the ones that alone move a count of the paper. You may stop after them. No settled value changes, whatever you write.\n"]
    for name, n, fw, var, mine, settled, checker in rows:
        final = os.path.join(PAPER, "coding", "final" if name == "core" else "final-wider", fw + ".md")
        cited = [f"  - `{r[1]}` | `{r[3]}` {r[4]} | {r[5]}" for r in cq.parse(open(final, encoding="utf-8").read())[2] if r[0] == var]
        theirs = next(l.strip() for l in open(os.path.join(PAPER, dict(SETS)[name], "ANSWERS.md"), encoding="utf-8") if re.match(rf"\s*{n}[.:)]?\s", l))
        s.append(f"\n## {name} {n}: {fw}, {var}\n- your blind answer: `{mine}`\n- settled value: `{settled}`, from these rows of the settled file (value | file and lines | quote):\n"
                 + "\n".join(cited) + f"\n- the checker (value | line | reason): {theirs}")
    open(os.path.join(out, "SECOND-LOOK.md"), "w", encoding="utf-8", newline="\n").write("\n".join(s) + "\n")
    ans = os.path.join(out, "SECOND-LOOK.txt")
    if not os.path.exists(ans):  # never written over: it may hold answers
        open(ans, "w", encoding="utf-8", newline="\n").write("# One line per item you looked at: its name, one word (settled, mine, checker, unsure), then your reason\n"
                                                             + "".join(f"{name} {n} \n" for name, n, *_ in rows))
    print(f"{len(rows)} items; SECOND-LOOK.md and SECOND-LOOK.txt are in {out}")


def second_score(path):
    got = {k: v.split()[0].lower() for k, v in answers(path).items()}
    items = {(r[0], r[1]) for r in differ()}
    bad = [f"{a} {n}: '{w}' is not one of {', '.join(WORDS)}" for (a, n), w in got.items() if w not in WORDS] + [f"{a} {n}: not one of the {len(items)} items" for a, n in got if (a, n) not in items]
    if bad:
        print("\n".join(bad))
        return 1
    print(f"looked at {len(got)} of {len(items)}: " + ", ".join(f"{w} {sum(v == w for v in got.values())}" for w in WORDS))
    for r in differ():
        if (r[0], r[1]) in got:
            print(f"  {r[0]} {r[1]}. {r[2]} {r[3]}: {got[r[0], r[1]]} (blind {r[4]} | settled {r[5]} | checker {r[6]})")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "second" and len(sys.argv) == 3:
        sys.exit(second(sys.argv[2]))
    if mode == "second-score" and len(sys.argv) == 3:
        sys.exit(second_score(sys.argv[2]))
    if mode == "sheet" and len(sys.argv) == 3:
        sheet(sys.argv[2])
    elif mode == "check" and len(sys.argv) == 3:
        bad = check(answers(sys.argv[2]))
        print("\n".join(bad) if bad else "every item has a value of the codebook")
        sys.exit(1 if bad else 0)
    elif mode == "score" and len(sys.argv) == 3:
        sys.exit(score(sys.argv[2]))
    elif mode == "selftest":
        selftest()
    else:
        sys.exit(__doc__)
