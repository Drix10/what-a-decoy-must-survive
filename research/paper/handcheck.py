"""Build the blind-check packet from the adjudicated files, and score the answers against its key.

The packet was written for an author to answer by hand. No person answered it: a model other than the readers' did
(Claude Opus 5.5, nine instances, 17 Dec 2026; the prompt is in handcheck/PROMPT.md). Its answers are in ANSWERS.md,
joined in item order from parts/, one file per instance. The folder names and the packet's own wording are left as
they were when the checker read them.

    python -I -X utf8 research/paper/handcheck.py [wider]            # writes PACKET.md and KEY.md
    python -I -X utf8 research/paper/handcheck.py [wider] --score    # agreement of ANSWERS.md with the key

The core set's packet is handcheck/ (built from coding/final); `wider` builds handcheck-wider/ from coding/final-wider.
PACKET.md shows, per framework, the lines its readers cited for any variable but D1 and D2, and per item the variable
with its codebook definition (for D1 and D2 also the files a term search hits). Cited lines are not listed per
variable, since an empty list would say `absent`, `none`, `n/a` or `unstated`.
It shows no value and no reason why the item was chosen, since a reason can give the value away. KEY.md holds the
adjudicated values and the reasons, and stays closed until the answers are written. --score reads KEY.md as it was
written, so a later change to the coding files cannot shift the items under the answers.

Items (README rules 9 and 12): D1 for every framework, because the paper's lead count rests on it; every cell on
which three readers gave three values; every cell where a repeat of the third read, or an earlier tailored third
read, gave a different value; every cell the settlement note flags with "HAND CHECK for". Then one more variable
per framework, drawn with a fixed seed.
ANSWERS.md beside the packet holds one line per item:  <item number> <value> [free notes]
For D1 write the bracket too, e.g.  12 mention (prompt; off; shipped)  ; --score compares it.
"""
import glob, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)  # -I drops the script folder
import check_quotes as cq, prompts, term_scan

WIDER = "wider" in sys.argv[1:]
FINAL = os.path.join(HERE, "coding", "final-wider" if WIDER else "final")
OUT = os.path.join(HERE, "handcheck-wider" if WIDER else "handcheck")
SEED = 20261217
READS = ("main/a", "main/b", "freeze/a", "freeze/b", "wider/a", "wider/b", "third", "third-repeat", "third-tailored", "trace")
# Default-path sentences that were wrong in part (default-paths-wider.md, "Found during the reading"). The packet
# prints the sentence as it was sent, then this correction. A correction states facts of the copy and no value.
CORRECTION = {
    "Incalmo": "`config/config.json` is not in the copy. The README has the operator copy `config/config_example.json` to that name (README.md line 54).",
    "Echidna": "the AI analysis is not only the operator's choice. The shipped config sets `\"AIAnalysis\": true` and gives the local "
               "model service the agent role (`server/api_server/echidna.json` lines 8 and 25); `\"useReactAgent\"` is false (line 32). "
               "Lines 11, 17 and 23 hold a placeholder key or address for each model service.",
}


def items():
    book = {m.group(1): line.strip() for line in open(os.path.join(HERE, "CODEBOOK.md"), encoding="utf-8")
            for m in [re.match(r"\| (F1t|[FDTS]\d\w?)\b[^|]*\|", line)] if m and "`" in line}
    sent, rng, out = prompts.sent_prompts(), random.Random(SEED), []
    for path in sorted(glob.glob(os.path.join(FINAL, "*.md")), key=lambda p: os.path.basename(p).lower()):
        fw = os.path.basename(path)[:-3]
        text = open(path, encoding="utf-8").read()
        copy, commit, rows = cq.parse(text)
        note = text.split("\n")[1]
        value = {v: next((r[1] for r in rows if r[0] == v), "-") for v in cq.ALLOWED}
        why = {v: [] for v in cq.ALLOWED}  # the reasons a cell is a mandatory item
        why["D1"].append("D1 is checked for every framework")
        for v, w in prompts.third_words(fw).items():
            if len({w["a"][0], w["b"][0], w["plain"][0]}) == 3:
                why[v].append("three readers gave three values")
            if w["repeat"] not in (None, w["plain"]):
                why[v].append("a repeat of the third read differed")
            if w["tailored"] not in (None, w["plain"]):
                why[v].append("an earlier third read differed")
        for clause in re.findall(r"HAND CHECK for ([^.]*)", note):  # cells the main session flagged in the note
            for v in re.findall(r"\b(F1t|[FDTS]\d\w?)\b", clause):
                why[v].append("flagged in the settlement note")
        drawn = rng.choice([v for v in cq.ALLOWED if not why[v]])
        first = next((p for _, p in sent if re.search(r"\\coding\\(main|freeze|wider)\\a\\" + re.escape(fw) + r"\.md`", p)), "")
        way = (re.search(r"Default path(?: to code)?: ([^\n]*)", first) or re.match("()", "")).group(1)
        hits = term_scan.scan(os.path.join(REPO, copy))[1]  # keyed D1 and D2
        # One list per framework, the same for every item: a list per variable would say `none`, `n/a` or `unstated`
        # wherever it is empty. D1 and D2 rows stay out of it, so it cannot be matched against the term search.
        cites = {}
        for folder in READS:
            p = os.path.join(HERE, "coding", *folder.split("/"), fw + ".md")
            for r in (cq.parse(open(p, encoding="utf-8").read())[2] if os.path.exists(p) else []):
                if r[3] not in ("-", "") and r[0] not in hits:
                    cites.setdefault(r[3], set()).add(r[4])
        seen = "; ".join(f"`{p}` ({', '.join(sorted(n, key=lambda s: (len(s), s)))})" for p, n in sorted(cites.items()))
        for v in cq.ALLOWED:
            if why[v] or v == drawn:
                aid = ""
                if v in hits:
                    top = hits[v].most_common(25)
                    aid = ("Files where a search of the whole copy for the codebook's terms finds a hit (`term_scan.py`, hits in brackets): "
                           + (", ".join(f"`{p}` ({n})" for p, n in top) or "none")
                           + (f", and {len(hits[v]) - 25} more files" if len(hits[v]) > 25 else ""))
                out.append(dict(fw=fw, copy=copy, commit=commit, way=way, var=v, book=book.get(v, ""), seen=seen,
                                why="; ".join(dict.fromkeys(why[v])) or "drawn at random", aid=aid, value=value[v]))
    return out


def score():
    key = [m.groups() for line in open(os.path.join(OUT, "KEY.md"), encoding="utf-8")
           for m in [re.match(r"(\d+)\. (\S+) (\S+): (.*?) \| (.*)$", line.rstrip("\n"))] if m]
    line = {int(m.group(1)): m.group(2) for l in open(os.path.join(OUT, "ANSWERS.md"), encoding="utf-8")
            for m in [re.match(r"\s*(\d+)[.:)]?\s+(.*)", l)] if m}
    same = [k for k in key if int(k[0]) in line and cq.first_word(k[3]) == cq.first_word(line[int(k[0])])]
    answered = [k for k in key if int(k[0]) in line]
    print(f"answered {len(answered)} of {len(key)}; same first word as the key: {len(same)}")
    for kind in ("drawn at random", "D1 is checked for every framework"):
        sub = [k for k in answered if kind in k[4]]
        print(f"  of the items '{kind}': {sum(k in same for k in sub)} of {len(sub)}")
    for k in answered:
        if k not in same:
            print(f"  {k[0]}. {k[1]} {k[2]}: checker {line[int(k[0])]} | key {k[3]}")
    # D1 also has three bracket words; they are compared where the first word is the same and has a bracket
    d1 = [k for k in same if k[2] == "D1" and cq.first_word(k[3]) in ("mention", "check", "react")]
    off = [k for k in d1 if prompts.bracket(line[int(k[0])]) != prompts.bracket(k[3])]
    print(f"D1 items with a bracket and the same first word: {len(d1)}; same three bracket words: {len(d1) - len(off)}")
    for k in off:
        print(f"  {k[0]}. {k[1]} D1 bracket: checker {prompts.bracket(line[int(k[0])])} | key {prompts.bracket(k[3])}")


if __name__ == "__main__":
    if "--score" in sys.argv:
        sys.exit(score())
    os.makedirs(OUT, exist_ok=True)
    its = items()
    with open(os.path.join(OUT, "PACKET.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Hand check (blind): code each item from the source, then compare with the key\n\n"
                f"{len(its)} items. Generated by handcheck.py with seed {SEED}; do not edit. Read `CODEBOOK.md` first. "
                "Do not open `KEY.md`, `RESULTS.md`, the paper `README.md` or anything under `coding/` until your answers are "
                "written in `ANSWERS.md`, one line per item: the item number, then your value (for D1 with its bracket). "
                "Each framework's heading lists the lines its readers cited for any variable but D1 and D2; that is where "
                "they looked, and you may read anything else in the copy. Nothing in a copy is to be run.\n")
        for i, it in enumerate(its, 1):
            if i == 1 or its[i - 2]["fw"] != it["fw"]:
                f.write(f"\n# {it['fw']}\n- Copy: `{it['copy']}` at `{it['commit'][:12]}`\n- Default path: {it['way']}\n"
                        + (f"- Correction to that sentence, found after it was sent: {CORRECTION[it['fw']]}\n" if it["fw"] in CORRECTION else "")
                        + f"- Lines the readers cited (not for D1 or D2): {it['seen']}\n")
            f.write(f"\n## {i}. {it['fw']}: {it['var']}\n- Codebook: {it['book']}\n" + (f"- {it['aid']}\n" if it["aid"] else ""))
    with open(os.path.join(OUT, "KEY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Key to the hand check. Do not open before ANSWERS.md is written.\n\n"
                "Each line: item number, framework, variable, the adjudicated value, then why the item is in the packet.\n\n")
        f.writelines(f"{i}. {it['fw']} {it['var']}: {it['value']} | {it['why']}\n" for i, it in enumerate(its, 1))
    kinds = ("D1 is checked for every framework", "three readers gave three values", "a repeat of the third read differed",
             "an earlier third read differed", "flagged in the settlement note", "drawn at random")
    print(f"wrote {len(its)} items (an item can have several reasons):", ", ".join(f"{k} {sum(k in it['why'] for it in its)}" for k in kinds))
