"""Write the adjudicated file for one framework from the readers' files. Reader files are never changed.

    python -I -X utf8 research/paper/settle.py --auto <framework> ["<extra note>"] [VAR=<reader> ...]
    python -I -X utf8 research/paper/settle.py <round> <framework> <base reader> "<note>" [VAR=<reader> ...]

`--auto` is the normal way (README rule 10): it works out the disputed variables, takes the value two of the three
readers give, writes the note, and accepts VAR=<reader> only where the three readers give three values.
VAR=<reader>@<value> also rewrites the value cell of that reader's rows, for a judgement that no reader's wording
carries; the note must say so.
The second form is the older manual one. In both, the base reader's file is copied. For each VAR=<reader>, the base rows for VAR are replaced by that reader's rows
(`third` means coding/third/<framework>.md). A quote that sits within five lines of its stated line gets the line
number corrected. The title becomes "(adjudicated)" and the note is written under it. Run check_quotes.py on
coding/final afterwards: the result must pass the full check.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))


def path_of(rnd, reader, fw):
    # `trace` rows can only come in through a judgement (VAR=trace@<value>), never through the two-of-three count
    return os.path.join(HERE, "coding", reader, fw + ".md") if reader in ("third", "third-repeat", "trace") else os.path.join(HERE, "coding", rnd, reader, fw + ".md")


def var_of(line):
    m = re.match(r"\|\s*([FDTSH][\w-]{0,6})\s*\|", line)
    return m.group(1) if m else None


def fix_near(line, root):
    """Correct a single line number when the quote is within five lines of it."""
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) != 6 or not c[4].isdigit():
        return line
    try:
        src = open(os.path.join(root, c[3].strip("`")), encoding="utf-8", errors="replace").read().split("\n")
    except OSError:
        return line
    n, q = int(c[4]), c[5]
    if n <= len(src) and q in src[n - 1]:
        return line
    for i in range(max(1, n - 5), min(len(src), n + 5) + 1):
        if q in src[i - 1]:
            c[4] = str(i)
            return "| " + " | ".join(c) + " |"
    return line


def auto(fw, extra, picks):
    """Rule 10: two of three readers decide each disputed variable. Returns the arguments for the manual path.

    `picks` (VAR=<reader>) is accepted only for a variable on which the three readers give three values; there the
    main session's judgement (rules 7 to 9) chooses the rows, and `extra` must say why.
    """
    sys.path.insert(0, HERE)  # -I drops the script folder
    import check_quotes as cq, prompts
    rnd, variables = prompts.disputed(fw)
    val = {}
    for r in ("a", "b", "third"):
        p = path_of(rnd, r, fw)
        # with nothing in dispute there is no third read to wait for
        rows = cq.parse(open(p, encoding="utf-8").read())[2] if os.path.exists(p) else (sys.exit(f"{fw}: no file for reader {r}") if variables else [])
        val[r] = {v: next((x[1] for x in rows if x[0] == v), "-") for v in variables}
    word = lambda r, v: cq.first_word(val[r][v])
    full = lambda r, v: (word(r, v),) + (prompts.bracket(val[r][v]) if v == "D1" and word(r, v) in ("mention", "check", "react") else ())
    winner, split = {}, []
    two = lambda xs: next((x for x in xs if xs.count(x) >= 2), None)
    for v in variables:
        got = {r: (full(r, v) + ("-",) * 3)[:4] for r in ("a", "b", "third")}
        want = tuple(two([got[r][i] for r in ("a", "b", "third")]) for i in range(4))  # the word, then each bracket word
        if want[0] is None:
            split.append(v)
        elif None in want or want not in got.values():  # only D1 can get here: the word has two votes, the bracket has not
            winner[v] = next(r for r in ("a", "b", "third") if got[r][0] == want[0])
            split.append(v + " bracket")
        else:
            winner[v] = next(r for r in ("a", "b", "third") if got[r] == want)
    chosen = {p.split("=", 1)[0]: p.split("=", 1)[1] for p in picks}
    for v in chosen:
        assert v in split or v + " bracket" in split, f"{v}: two of three readers agree, so it cannot be picked by hand"
    base = max("ab", key=lambda r: sum(w == r for w in winner.values()))
    swaps = [f"{v}={w}" for v, w in winner.items() if w != base and v not in chosen] + [f"{v}={r}" for v, r in chosen.items()]
    show = lambda r, v: " ".join(x for x in full(r, v) if x != "-")
    said = lambda v: f"{v} (a {show('a', v)}, b {show('b', v)}, third {show('third', v)})"
    note = (f"17 Dec 2026, from reader {base}'s file in coding/{rnd}. The readers differed on {', '.join(variables) or 'nothing'}. "
            + (f"Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/{fw}.md). " if variables else "")
            + (f"Two of three readers: {'; '.join(said(v) for v in winner)}. " if winner else "")
            + (f"NOT DECIDED BY TWO OF THREE: {'; '.join(said(v.split()[0]) + (' bracket only' if v.endswith('bracket') else '') for v in split)}. " if split else "")
            + extra).strip()
    undecided = [v for v in split if v.split()[0] not in chosen]
    if undecided:
        print(f"{fw}: needs a judgement on {', '.join(undecided)}")
    return rnd, fw, base, note, swaps


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--auto":  # --auto <framework> ["extra note"] [VAR=<reader> ...]
        rest = sys.argv[3:]
        picks = [x for x in rest if re.fullmatch(r"[FDTS]\w{1,3}=(a|b|third|third-repeat|trace)(@.+)?", x)]
        made = auto(sys.argv[2], " ".join(x for x in rest if x not in picks), picks)
        sys.argv[1:] = list(made[:4]) + made[4]
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    rnd, fw, base, note = sys.argv[1:5]
    lines = open(path_of(rnd, base, fw), encoding="utf-8").read().split("\n")
    for swap in sys.argv[5:]:
        var, reader = swap.split("=", 1)
        reader, _, forced = reader.partition("@")  # VAR=<reader>@<value>: that reader's rows, with the value cell rewritten
        new = [l for l in open(path_of(rnd, reader, fw), encoding="utf-8").read().split("\n") if var_of(l) == var]
        if forced:  # a row the reader marked `other` keeps its own value: it records evidence for a value not chosen
            new = [l if l.split("|")[2].strip().startswith("other") else
                   "|".join(c if i != 2 else f" {forced} " for i, c in enumerate(l.split("|"))) for l in new]
        at = [i for i, l in enumerate(lines) if var_of(l) == var]
        assert new and at, f"{var}: no rows in the base file or in reader {reader}'s file"
        lines = lines[:at[0]] + new + [l for l in lines[at[0]:] if var_of(l) != var]
    copy = next(l.split(":", 1)[1].strip() for l in lines if l.startswith("copy:"))
    lines = [fix_near(l, os.path.join(REPO, copy)) if var_of(l) else l for l in lines]
    assert lines[0].startswith("# "), "first line must be the title"
    lines[0:1] = [f"# {fw} (adjudicated)", f"adjudicated: {note}"]
    out = os.path.join(HERE, "coding", "final-wider" if rnd == "wider" else "final", fw + ".md")  # the two sets stay apart
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("wrote", os.path.relpath(out, REPO))
