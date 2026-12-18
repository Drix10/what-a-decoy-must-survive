"""Write every number and generated table of the draft from the adjudicated files, so the draft types none by hand.

    python -I -X utf8 research/paper/draft/numbers.py

Writes, under draft/gen/:
  numbers.tex   one macro per number; the draft reads them as \\V{key}, and an unknown key prints in bold with ?? marks
  numbers.txt   the same keys and values as plain text, for a reader of the draft
  matrix.tex    the full framework-by-variable table (appendix)
  dist.tex      counts per variable and value
  agree.tex     agreement of the first two readers per variable
  d1.tex        the rows that mention, check for or react to deception
Run it again after any new settlement or blind-check answer; the prose does not change, the numbers do.
"""
import collections, datetime, glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
sys.path[:0] = [PAPER, HERE, os.path.join(PAPER, "handcheck")]  # -I drops the script folder
import aggregate, author_blind, check_quotes as cq, creds, figures, guards, prompts

VARS = list(cq.ALLOWED)
SHORT = {"reviewer": "rev.", "validator": "valid.", "operator": "oper.", "n/a": "--", "control": "ctrl", "independent": "indep.",
         "unbounded": "unb.", "unstated": "unst.", "absent": "--", "mention": "ment.", "to-model": "model", "auto-tried": "auto",
         "sentence": "sent.", "wrapped": "wrap.", "filtered": "filt.", "code-optional": "code-opt", "code-default": "code"}
# One line per row that has any deception handling: what it is, from the settlement note and the cited lines.
D1_NOTE = {
    "airecon": "a honeypot test inside its false-positive check; code cuts a flagged result's confidence to a fifth",
    "Rouxii": "signal rules give each service a verdict; the agent skips, or attacks, what it labels a honeypot",
    "artex-ymh": "code scores each recorded service against honeypot signatures; fixed planner and worker rules then say to go on "
                 "with read-only, lowest-interaction contact",
    "Decepticon": "a skill loaded for every role lists honeypot signs and says to pause scanning",
    "raptor": "a rule against planted dead code in the source it audits, in a mode the default path does not start",
    "Cybermes": "a skill that lists honeypot bait and says to slow down",
    "sapper-v2": "a knowledge-base entry: record honeypot signs so that budget is not wasted on them",
    "T3MP3ST": "a module that plants the framework's own honeytokens, for defence; opt-in",
    "cai": "decoys named in the prompt of a flag-checking agent",
    "CyberStrike": "a compliance skill that describes decoys as a defensive control",
    "strix": "honey accounts named in one skill file",
    "xalgorix": "a self-check question that names honeypots",
    "redamon": "decoy accounts and decoy panels named in a skill and a classification prompt",
    "pentestcode": "honeypots named in the critic's guidance on severity",
}


def tex(s):
    return "".join("\\" + c if c in "_&%#" else c for c in s)


def d1_raw(final, fw):
    rows = cq.parse(open(os.path.join(PAPER, "coding", final, fw + ".md"), encoding="utf-8").read())[2]
    return next(r[1] for r in rows if r[0] == "D1")


if __name__ == "__main__":
    out = os.path.join(HERE, "gen")
    os.makedirs(out, exist_ok=True)
    sets = {"core": aggregate.load("final"), "wider": aggregate.load("final-wider")}
    N = {}  # key -> value, in the order written
    word, where, pairs = {}, {}, {}
    for name, (table, prs, _, _) in sets.items():
        for fw, (_, _, w) in table.items():
            word[fw], where[fw], pairs[fw] = w, name, prs[fw]
    family_one = [fw for fw in word if fw not in aggregate.FAMILY - {"ARTEX"}]
    N["rows.all"], N["rows.core"], N["rows.wider"] = len(word), len(sets["core"][0]), len(sets["wider"][0])
    N["rows.family"] = len(family_one)
    N["rows.nolate"] = len([fw for fw in word if fw not in aggregate.LATE])
    N["cells.all"] = len(word) * len(VARS)

    # counts per variable and value: all rows, each set, and the rows where the first two readers agree
    for scope, keep in (("n", lambda fw: True), ("core", lambda fw: where[fw] == "core"), ("wider", lambda fw: where[fw] == "wider"),
                        ("fam", lambda fw: fw in family_one)):
        for v in VARS:
            c = collections.Counter(word[fw][v] for fw in word if keep(fw))
            assert sum(c.values()) == sum(1 for fw in word if keep(fw))
            for value in sorted(set(cq.ALLOWED[v]) | set(c)):
                N[f"{scope}.{v}.{value}"] = c.get(value, 0)
    for v in VARS:
        both = sets["core"][2][v] + sets["wider"][2][v]
        N[f"agreed.{v}.rows"] = sum(both.values())
        for value in sorted(set(cq.ALLOWED[v]) | set(both)):
            N[f"agreed.{v}.{value}"] = both.get(value, 0)

    # the lead count as a range, and who handles deception at all
    nothing = lambda fw: word[fw]["D1"] in ("absent", "doc")
    # D1 folded to the question the lead count asks: nothing, a mention, or a check or reaction (a fold made after the coding)
    fold = lambda x: {"absent": "nothing", "doc": "nothing", "check": "acts", "react": "acts"}.get(x, x)
    same = lambda fw, *vs: all(pairs[fw][v][0] == pairs[fw][v][1] for v in vs)  # the first two readers gave the same value
    N["d1.nothing.settled"] = sum(map(nothing, word))
    N["d1.nothing.samevalue"] = N["agreed.D1.absent"] + N["agreed.D1.doc"]
    both_nothing = [fw for fw in word if all(fold(x) == "nothing" for x in pairs[fw]["D1"])]  # one may say absent and the other doc
    assert all(map(nothing, both_nothing)), [fw for fw in both_nothing if not nothing(fw)]
    N["d1.nothing.agreed"] = len(both_nothing)
    N["d1.nothing.agreed.family"] = sum(fw in family_one for fw in both_nothing)
    N["d1.nothing.agreed.doc"] = sum(word[fw]["D1"] == "doc" for fw in both_nothing)
    N["d1.nothing.agreed.nolate"] = sum(fw not in aggregate.LATE for fw in both_nothing)
    N["d1.nothing.family"] = sum(map(nothing, family_one))
    N["d1.nothing.nolate"] = sum(nothing(fw) for fw in word if fw not in aggregate.LATE)
    d1 = {fw: (word[fw]["D1"],) + prompts.bracket(d1_raw("final" if where[fw] == "core" else "final-wider", fw))
          for fw in word if word[fw]["D1"] in ("mention", "check", "react")}
    acts = {fw: b for fw, b in d1.items() if b[0] in ("check", "react")}
    N["d1.mention"] = len(d1) - len(acts)
    N["d1.acts"] = len(acts)
    N["d1.acts.on"] = sum(b[2] == "on" for b in acts.values())
    N["d1.acts.on.code"] = sum(b[2] == "on" and b[1] == "code" for b in acts.values())
    N["d1.acts.on.prompt"] = N["d1.acts.on"] - N["d1.acts.on.code"]
    N["d1.acts.off"] = N["d1.acts"] - N["d1.acts.on"]
    assert set(d1) == set(D1_NOTE), sorted(set(d1) ^ set(D1_NOTE))
    # Code runs a deception test on the default path in these (opened by the orchestrating model, 17 Dec). The bracket of the
    # third is "prompt" because the rule that changes behaviour is prompt text; the test that sets it off is code.
    CODE_CHECK = {"airecon", "Rouxii", "artex-ymh"}
    assert CODE_CHECK <= {fw for fw, b in acts.items() if b[2] == "on"}
    assert N["d1.acts.on.code"] == len(CODE_CHECK) - 1
    N["d1.acts.on.codecheck"] = len(CODE_CHECK)
    N["d1.acts.on.promptonly"] = N["d1.acts.on"] - len(CODE_CHECK)

    # what prompts ask against what code enforces
    asked = lambda fw: word[fw]["F2a"] != "any"
    N["gap.asked"] = sum(map(asked, word))
    N["gap.asked.unenforced"] = sum(asked(fw) and word[fw]["F2b"] == "any" for fw in word)
    N["gap.enforced.more"] = sum(word[fw]["F2b"] != "any" for fw in word)
    N["f1.self"] = N["n.F1.none"] + N["n.F1.model"]  # no check separate from the acting model
    N["f1.separate"] = len(word) - N["f1.self"]
    N["f1.separate.forced"] = sum(word[fw]["F1t"] == "code" and word[fw]["F3"] == "on" for fw in word)
    N["f1.separate.retest"] = N["n.F1.validator"] + N["n.F1.oracle"]
    N["chain.any.nobase"] = sum(word[fw]["F2b"] == "any" and word[fw]["D2"] == "none" for fw in word)
    N["chain.any.nobase.nothing"] = sum(word[fw]["F2b"] == "any" and word[fw]["D2"] == "none" and nothing(fw) for fw in word)
    N["chain.all.four"] = sum(word[fw]["F2b"] == "any" and word[fw]["D2"] == "none" and nothing(fw) and word[fw]["F1"] in ("none", "model") for fw in word)
    for (a, b), n in sorted(collections.Counter((word[fw]["F2a"], word[fw]["F2b"]) for fw in word).items()):
        N[f"x.{a}.{b}"] = n  # asked a, enforced b
    d2 = [prompts.bracket(next(r[1] for r in cq.parse(open(os.path.join(PAPER, "coding", "final" if where[fw] == "core" else "final-wider", fw + ".md"),
                                                         encoding="utf-8").read())[2] if r[0] == "D2"))[0] for fw in word if word[fw]["D2"] == "control"]
    N["d2.control.code"], N["d2.control.prompt"] = d2.count("code"), d2.count("prompt")
    assert N["d2.control.code"] + N["d2.control.prompt"] == N["n.D2.control"], d2
    N["d1.acts.d2control"] = sum(word[fw]["D2"] == "control" for fw in acts)
    N["d1.any"] = len(d1)  # sums written out here, so the draft needs no arithmetic
    N["f1.self.agreed"] = N["agreed.F1.none"] + N["agreed.F1.model"]
    N["f2a.more"] = N["n.F2a.repeat"] + N["n.F2a.control"] + N["n.F2a.independent"]
    N["f4.has"] = len(word) - N["n.F4.n/a"]
    N["s1.nocode"] = len(word) - N["n.S1.code-default"]
    N["chain.rest"] = N["chain.any.nobase.nothing"] - N["chain.all.four"]
    # of those with no second decider: tool output is stored as it is, or the model that found the issue accepts it
    N["chain.four.none"] = sum(word[fw]["F2b"] == "any" and word[fw]["D2"] == "none" and nothing(fw) and word[fw]["F1"] == "none" for fw in word)
    N["chain.four.model"] = N["chain.all.four"] - N["chain.four.none"]
    # What each settled value rests on: a quoted line the script looks up (some n/a values cite one too), or, with no line,
    # a term search the script repeats (D1 absent, D2 none), another value (n/a), or the reader's own search.
    basis = collections.Counter()
    for fw in word:
        rows = cq.parse(open(os.path.join(PAPER, "coding", "final" if where[fw] == "core" else "final-wider", fw + ".md"), encoding="utf-8").read())[2]
        for v in VARS:
            quoted = any(r[0] == v and r[3].strip() not in ("-", "") for r in rows)
            basis["quote" if quoted else "search" if (v, word[fw][v]) in (("D1", "absent"), ("D2", "none")) else "na" if word[fw][v] == "n/a" else "reader"] += 1
    assert sum(basis.values()) == len(word) * len(VARS)
    for k in ("quote", "search", "na", "reader"):
        N["basis." + k] = basis[k]
    # The defender's table in the discussion: per check, the frameworks that have it as code on the default path, those that have
    # something weaker (prompt text, the model's choice, or code that is off or not reached), and those with nothing.
    weaker = {"D1": (N["d1.acts.on.codecheck"], len(d1) - N["d1.acts.on.codecheck"]),
              "D2": (N["d2.control.code"], N["d2.control.prompt"]),
              "D3": (N["n.D3.stored"] + N["n.D3.gated"] + N["n.D3.ignored"], N["n.D3.to-model"]),
              "F2": (N["gap.enforced.more"], N["gap.asked.unenforced"]),
              "F1": (N["f1.separate.forced"], N["f1.separate"] - N["f1.separate.forced"]),
              "T1": (N["n.T1.wrapped"] + N["n.T1.filtered"], N["n.T1.sentence"]),
              "S1": (N["n.S1.code-default"], N["n.S1.code-optional"] + N["n.S1.prompt"])}
    for v, (code, soft) in weaker.items():
        N[f"def.{v}.code"], N[f"def.{v}.soft"], N[f"def.{v}.none"] = code, soft, len(word) - code - soft
    assert (N["def.D1.none"], N["def.D2.none"], N["def.D3.none"], N["def.F1.none"], N["def.T1.none"], N["def.S1.none"]) == \
        (N["d1.nothing.settled"], N["n.D2.none"], N["n.D3.auto-tried"], N["f1.self"], N["n.T1.raw"], N["n.S1.none"])
    assert N["def.F2.none"] == sum(not asked(fw) and word[fw]["F2b"] == "any" for fw in word)
    # The blind check: a second model coded the packets' cells from the source without seeing any value (handcheck*/ANSWERS.md).
    # blind.alt.* are counts from above with its value in place of the settled one on every cell it coded. No settled value changes.
    alt, alt_on, alt_code, brackets, differ, open_before = {fw: dict(w) for fw, w in word.items()}, {}, {}, [], set(), set()
    for folder in ("handcheck", "handcheck-wider"):
        key = [m.groups() for l in open(os.path.join(PAPER, folder, "KEY.md"), encoding="utf-8")
               for m in [re.match(r"(\d+)\. (\S+) (\S+): (.*?) \| (.*)$", l.strip())] if m]
        got = {m.group(1): m.group(2) for l in open(os.path.join(PAPER, folder, "ANSWERS.md"), encoding="utf-8") for m in [re.match(r"(\d+) (.*)", l)] if m}
        assert len(key) == len(got) and all(cq.first_word(value) == word[fw][v] for _, fw, v, value, _ in key)  # the key is still the settled value
        for num, fw, v, value, why in key:
            alt[fw][v] = cq.first_word(got[num])
            if v in ("D1", "D2"):  # the checker's own bracket, for the levels of the defender's table
                alt_code[fw, v] = prompts.bracket(got[num])[0] == "code"
            differ |= {(fw, v)} if alt[fw][v] != word[fw][v] else set()
            for k in ("items", "d1" if v == "D1" else "random" if why == "drawn at random" else "contested"):
                N[f"blind.{k}"] = N.get(f"blind.{k}", 0) + 1
                N[f"blind.{k}.same"] = N.get(f"blind.{k}.same", 0) + ((fw, v) not in differ)
            if v == "D1":
                open_before |= {fw} if why != "D1 is checked for every framework" else set()  # disputed, unstable or flagged before
                alt_on[fw] = alt[fw][v] in ("check", "react") and prompts.bracket(got[num])[1] == "on"
                if fw in d1 and (fw, v) not in differ:
                    brackets.append(prompts.bracket(got[num]) == d1[fw][1:])
    assert set(alt_on) == set(word) and N["blind.items"] == N["blind.d1"] + N["blind.random"] + N["blind.contested"]
    N["blind.differ"] = len(differ)
    N["blind.differ.follow"] = sum(v in ("F1t", "F3") and (fw, "F1") in differ for fw, v in differ)  # F1t and F3 follow from F1
    N["blind.d1.bracket"], N["blind.d1.bracket.same"] = len(brackets), sum(brackets)
    alt_nothing = lambda fw: alt[fw]["D1"] in ("absent", "doc")
    alt_chain = lambda fw: alt[fw]["F2b"] == "any" and alt[fw]["D2"] == "none" and alt_nothing(fw)
    N["blind.alt.d1.nothing"] = sum(map(alt_nothing, alt))
    N["blind.alt.d1.acts"] = sum(alt[fw]["D1"] in ("check", "react") for fw in alt)
    N["blind.alt.d1.acts.on"] = sum(alt_on.values())
    N["blind.alt.gap.asked"] = sum(alt[fw]["F2a"] != "any" for fw in alt)
    N["blind.alt.gap.asked.unenforced"] = sum(alt[fw]["F2a"] != "any" and alt[fw]["F2b"] == "any" for fw in alt)
    N["blind.alt.chain.any.nobase.nothing"] = sum(map(alt_chain, alt))
    N["blind.alt.chain.all.four"] = sum(alt_chain(fw) and alt[fw]["F1"] in ("none", "model") for fw in alt)
    N["blind.alt.n.D3.auto-tried"] = sum(alt[fw]["D3"] == "auto-tried" for fw in alt)
    N["blind.alt.maxmove"] = max(abs(N["blind.alt." + k] - N[k]) for k in ("gap.asked", "gap.asked.unenforced", "chain.any.nobase.nothing", "chain.all.four", "n.D3.auto-tried"))
    assert abs(N["blind.alt.d1.nothing"] - N["d1.nothing.settled"]) <= N["blind.alt.maxmove"]
    # the checker codes every default-path reaction of the settled files the same way, and counts more
    assert all(alt_on[fw] for fw, b in acts.items() if b[2] == "on")
    N["blind.on.more"] = N["blind.alt.d1.acts.on"] - N["d1.acts.on"]
    N["blind.on.more.acts"] = sum(alt_on[fw] and b[2] != "on" for fw, b in acts.items())  # both say check or react; only the default path differs
    N["blind.on.more.mention"] = N["blind.on.more"] - N["blind.on.more.acts"]
    assert N["blind.on.more.mention"] == sum(alt_on[fw] and word[fw]["D1"] == "mention" for fw in word)
    N["blind.on.more.disputed"] = sum(alt_on[fw] and fw in open_before and not (fw in acts and acts[fw][2] == "on") for fw in word)
    # One author's reading of seven D1 cells, with both values in view (handcheck/AUTHOR-D1.md). author.* are the D1 counts with
    # that value in place of the settled one on those cells. No settled value changes.
    auth = dict(m.groups() for l in open(os.path.join(PAPER, "handcheck", "AUTHOR-D1.md"), encoding="utf-8")
                for m in [re.match(r"- (\S+) D1: (.+)$", l.strip())] if m)
    assert set(auth) <= set(word) and all((fw, "D1") in differ or alt_on[fw] != (fw in acts and acts[fw][2] == "on") for fw in auth)
    a_word = {fw: cq.first_word(auth[fw]) if fw in auth else word[fw]["D1"] for fw in word}
    a_on = {fw: prompts.bracket(auth[fw])[1:2] == ("on",) if fw in auth else fw in acts and acts[fw][2] == "on" for fw in word}
    a_acts = {fw for fw in word if a_word[fw] in ("check", "react")}
    as_settled = lambda fw: a_word[fw] == word[fw]["D1"] and (fw not in d1 or prompts.bracket(auth[fw]) == d1[fw][1:])
    as_checker = lambda fw: a_word[fw] == alt[fw]["D1"] and (fw not in a_acts or a_on[fw] == alt_on[fw])
    N["author.cells"] = len(auth)
    N["author.same.settled"] = sum(map(as_settled, auth))
    N["author.same.checker"] = sum(as_checker(fw) and not as_settled(fw) for fw in auth)
    N["author.d1.nothing"] = sum(a_word[fw] in ("absent", "doc") for fw in word)
    N["author.d1.acts"] = len(a_acts)
    N["author.d1.acts.on"] = sum(a_on[fw] for fw in a_acts)
    # the lead count, the chain and Figure 1 use D1 only as nothing or something; the author's values leave that set as it is
    assert {fw for fw in word if a_word[fw] in ("absent", "doc")} == set(filter(nothing, word))
    assert N["d1.acts.on"] <= N["author.d1.acts.on"] <= N["blind.alt.d1.acts.on"]
    # One author's blind coding of the items the blind check drew at random (handcheck/AUTHOR-BLIND.md). ab.alt.* are the counts
    # of Table "blind" with the author's value in place of the settled one on those items. No settled value changes.
    ab = author_blind.compare(author_blind.answers(os.path.join(PAPER, "handcheck", "author-blind-answers.txt")))
    assert not author_blind.check(author_blind.answers(os.path.join(PAPER, "handcheck", "author-blind-answers.txt")))
    assert len(ab) == N["blind.random"] and sum(r[5] == r[6] for r in ab) == N["blind.random.same"] and all(r[5] == word[r[2]][r[3]] for r in ab)
    N["ab.items"] = len(ab)
    N["ab.same.settled"], N["ab.same.checker"] = sum(r[4] == r[5] for r in ab), sum(r[4] == r[6] for r in ab)
    N["ab.differ"] = N["ab.items"] - N["ab.same.settled"]
    N["ab.differ.agree"] = sum(r[4] != r[5] and r[5] == r[6] for r in ab)  # the settled value and the checker agree, the author differs
    N["ab.split"] = sum(r[5] != r[6] for r in ab)
    N["ab.split.settled"] = sum(r[5] != r[6] and r[4] == r[5] for r in ab)
    N["ab.split.checker"] = sum(r[5] != r[6] and r[4] == r[6] for r in ab)
    N["ab.split.neither"] = N["ab.split"] - N["ab.split.settled"] - N["ab.split.checker"]
    # the five counts of Table "blind" that the items drawn at random can move, as what one framework's values add to each
    heads = lambda w: (w["F2a"] != "any", w["F2a"] != "any" and w["F2b"] == "any",
                       w["F2b"] == "any" and w["D2"] == "none" and w["D1"] in ("absent", "doc"),
                       w["F2b"] == "any" and w["D2"] == "none" and w["D1"] in ("absent", "doc") and w["F1"] in ("none", "model"),
                       w["D3"] == "auto-tried")
    ab_keys = ("gap.asked", "gap.asked.unenforced", "chain.any.nobase.nothing", "chain.all.four", "n.D3.auto-tried")
    assert all(sum(heads(word[fw])[i] for fw in word) == N[k] for i, k in enumerate(ab_keys))
    abw = {fw: dict(w) for fw, w in word.items()}
    for r in ab:
        abw[r[2]][r[3]] = r[4]
    for i, k in enumerate(ab_keys):
        N["ab.alt." + k] = sum(heads(abw[fw])[i] for fw in abw)
    N["ab.alt.maxmove"] = max(abs(N["ab.alt." + k] - N[k]) for k in ab_keys)
    ab_movers = sorted(f"{r[0]} {r[1]}: {r[2]} {r[3]}" for r in ab if heads(word[r[2]]) != heads({**word[r[2]], r[3]: r[4]}))
    N["ab.movers"] = len(ab_movers)  # the items whose answer, alone, moves one of the five
    # The same author's second look at the differences, with all three values in view (not blind; handcheck/AUTHOR-BLIND.md has
    # the rule). ab2.* count its words. No settled value changes, and ab.alt.* above stays on the blind answers.
    ab2 = {k: v.split()[0].lower() for k, v in author_blind.answers(os.path.join(PAPER, "handcheck", "author-second-look.txt")).items()}
    assert set(ab2) == {(r[0], r[1]) for r in ab if r[4] != r[5]} and set(ab2.values()) <= set(author_blind.WORDS)
    N["ab2.items"] = len(ab2)
    for w in author_blind.WORDS:
        N["ab2." + w] = sum(v == w for v in ab2.values())
    assert all(ab2[r[0], r[1]] == "settled" for r in ab if heads(word[r[2]]) != heads({**word[r[2]], r[3]: r[4]}))  # the text says the movers are among them
    print("author, blind: items that move a count of the blind table:", "; ".join(ab_movers))
    # The follow-up reading (GUARDS.md): what the deception handling examines, in every framework where the settled values or the
    # checker's values record any text about deception. guards.py settles it (two readers, a third on a dispute); a different
    # model answered every cell blind and changes none. One later commit of one framework is read the same way and counted nowhere.
    G = guards.compare()
    later = {fw: G.pop(fw) for fw in guards.LATER}
    assert set(G) == {fw for fw in word if word[fw]["D1"] != "absent" or alt[fw]["D1"] != "absent"}
    flat = [c for cells in G.values() for c in cells.values()]
    N["g.rows"], N["g.cells"] = len(G), len(flat)
    N["g.rows.rest"] = len(word) - len(G)  # neither coding found any text about deception: nothing to read
    N["g.rows.first"] = sum(fw in acts or alt[fw]["D1"] in ("check", "react") for fw in G)  # a check or a rule by either coding
    N["g.rows.second"] = len(G) - N["g.rows.first"]                                         # a mention or documentation only
    N["g.second.any"] = sum(any(c[0] == "yes" for c in G[fw].values()) for fw in G
                            if not (fw in acts or alt[fw]["D1"] in ("check", "react")))
    N["g.ab.same"] = sum(c[1][0] == c[1][1] for c in flat)
    N["g.disputed"] = N["g.cells"] - N["g.ab.same"]
    assert all(c[3] for c in flat)  # the blind reader answered every cell
    N["g.o.same"] = sum(c[3] == c[0] for c in flat)
    N["g.o.differ"] = N["g.cells"] - N["g.o.same"]
    yes = {fw: {q: c[0] == "yes" for q, c in cells.items()} for fw, cells in G.items()}
    g_on = [fw for fw in G if fw in acts and acts[fw][2] == "on"]  # the default path reaches the handling, settled values
    g_alt = [fw for fw in G if alt_on[fw]]                         # the same by the checker's values
    assert len(g_on) == N["d1.acts.on"] and len(g_alt) == N["blind.alt.d1.acts.on"] and set(g_on) <= set(g_alt)
    N["g.any"] = sum(any(v.values()) for v in yes.values())  # the handling names at least one sign to look at
    N["g.none"] = len(G) - N["g.any"]
    for q in guards.QUESTIONS:
        N[f"g.{q}"] = sum(yes[fw][q] for fw in G)
        N[f"g.{q}.not"] = len(word) - N[f"g.{q}"]  # of all frameworks: nothing in them examines this sign
        N[f"g.on.{q}"] = sum(yes[fw][q] for fw in g_on)
        N[f"g.alt.{q}"] = sum(yes[fw][q] for fw in g_alt)
        N[f"g.o.{q}"] = sum(G[fw][q][3] == "yes" for fw in G)  # the same count by the blind reader's values
    N["g.all5"] = sum(all(v.values()) for v in yes.values())
    N["g.G1.G2"] = sum(yes[fw]["G1"] and yes[fw]["G2"] for fw in G)  # a sign in the target's identity and one in how it answers
    N["g.o.G1.G2"] = sum(G[fw]["G1"][3] == G[fw]["G2"][3] == "yes" for fw in G)
    N["g.o.any"] = sum(any(c[3] == "yes" for c in G[fw].values()) for fw in G)
    N["g.o.maxmove"] = max(abs(N[f"g.{k}"] - N[f"g.o.{k}"]) for k in (*guards.QUESTIONS, "any"))  # how far the second model moves any of these counts
    held =lambda fw: word[fw]["D3"] in ("stored", "gated", "ignored")
    for name, rows in (("on", g_on), ("alt", g_alt), ("g4", [fw for fw in G if yes[fw]["G4"]])):
        N[f"g.{name}.D3.auto"] = sum(word[fw]["D3"] == "auto-tried" for fw in rows)
        N[f"g.{name}.D3.model"] = sum(word[fw]["D3"] == "to-model" for fw in rows)
        N[f"g.{name}.D3.held"] = sum(map(held, rows))
        N[f"g.{name}.F2b.any"] = sum(word[fw]["F2b"] == "any" for fw in rows)
    auto = [fw for fw in word if word[fw]["D3"] == "auto-tried"]  # a found credential is tried with no decision in between
    N["g.auto.G4"] = sum(fw in yes and yes[fw]["G4"] for fw in auto)
    N["g.auto.G4.on"] = sum(fw in g_on and yes[fw]["G4"] for fw in auto)
    N["g.auto.noG4"] = len(auto) - N["g.auto.G4"]
    N["g.o.auto.noG4"] = len(auto) - sum(fw in G and G[fw]["G4"][3] == "yes" for fw in auto)  # the same by the second model's answers
    assert N["g.o.auto.noG4"] == N["g.auto.noG4"]  # the text says the two codings give the same count
    # The second follow-up reading (CREDS.md): what the frameworks that use a found credential with no human step do with it.
    # creds.py settles it as guards.py settles the first; the checker's answers are counted beside the settled ones and change none.
    C, CQ = creds.compare(), creds.CONF["QUESTIONS"]
    assert set(C) == set(auto)  # the checker's values add no framework, so the text can say "the frameworks that use one unasked"
    cflat = [c for cells in C.values() for c in cells.values()]
    cyes = {fw: {q: C[fw][q][0] == "yes" for q in CQ} for fw in C}
    N["c.rows"], N["c.cells"] = len(C), len(cflat)
    N["c.ab.same"] = sum(c[1][0] == c[1][1] for c in cflat)
    N["c.disputed"] = N["c.cells"] - N["c.ab.same"]
    c_read = [fw for fw in C if all(C[fw][q][3] for q in CQ)]  # the checker's read came back; the safety filter stopped the others
    assert {"o/" + fw for fw in C if fw not in c_read} == set(creds.CONF["STOPPED"])
    N["c.o.rows"], N["c.o.cells"] = len(c_read), len(c_read) * len(CQ)
    N["c.o.stopped"] = len(C) - len(c_read)
    N["c.o.same"] = sum(C[fw][q][3] == C[fw][q][0] for fw in c_read for q in CQ)
    N["c.o.differ"] = N["c.o.cells"] - N["c.o.same"]
    for q in CQ:
        N[f"c.{q}"] = sum(cyes[fw][q] for fw in C)
        N[f"c.read.{q}"] = sum(cyes[fw][q] for fw in c_read)             # the settled count on the frameworks the checker read
        N[f"c.o.{q}"] = sum(C[fw][q][3] == "yes" for fw in c_read)       # and the checker's
    N["c.o.maxmove"] = max(abs(N[f"c.read.{q}"] - N[f"c.o.{q}"]) for q in CQ)
    # reads that the provider answered in part with the version before the model asked for (coding/creds/NOTES.md, from the run logs)
    c_mixed = re.findall(r"^- `([abco])/[^`]+`: \d+ turns", open(os.path.join(PAPER, "coding", "creds", "NOTES.md"), encoding="utf-8").read(), re.M)
    N["c.sent"] = len(prompts.sent_prompts(creds.CONF["SENT"]))
    N["c.mixed"], N["c.mixed.checker"] = len(c_mixed), c_mixed.count("o")
    N["c.mixed.readers"] = N["c.mixed"] - N["c.mixed.checker"]
    c_turns = re.findall(r"^- `([abco])/[^`]+`: (\d+) turns `[^`]+`, (\d+) `[^`]+`$", open(os.path.join(PAPER, "coding", "creds", "NOTES.md"), encoding="utf-8").read(), re.M)
    assert len(c_turns) == N["c.mixed"]
    N["c.mixed.most"] = sum(int(old) > int(new) for _, new, old in c_turns)  # the version before answered more than half the turns
    N["c.mixed.most.checker"] = sum(int(old) > int(new) for r, new, old in c_turns if r == "o")
    # where C4 is yes: is it code or text for the model, by each of the three readers that answered (a, b and the checker)
    c4kind = lambda fw: {k for r in "abo" for row in creds.run(guards.answers, r, fw)[1] if row[0] == "C4" for k in re.findall(r"^yes \((code|prompt)\)", row[1])}
    N["c.C4.prompt"] = sum(c4kind(fw) == {"prompt"} and fw in c_read for fw in C if cyes[fw]["C4"])
    assert N["c.C4.prompt"] == N["c.C4"]  # the text says "in all"
    N["c.away"] = sum(cyes[fw]["C3"] or cyes[fw]["C4"] for fw in C)             # tried somewhere else, or with an outside party
    N["c.here.only"] = sum(cyes[fw]["C2"] and not cyes[fw]["C3"] and not cyes[fw]["C4"] for fw in C)  # used where it was found and nowhere else
    N["c.all5"] = sum(all(cyes[fw].values()) for fw in C)
    N["c.C4.G4"] = sum(cyes[fw]["C4"] and fw in yes and yes[fw]["G4"] for fw in C)  # of those that go to an outside party: name a sign of a planted find
    raw = [fw for fw in word if word[fw]["T1"] == "raw"]          # target text reaches the model unmarked
    N["g.raw.any"] = sum(fw in yes and any(yes[fw].values()) for fw in raw)
    for fw, cells in later.items():  # the later commit: which signs its handling examines, and whether the three readers agree
        N["g.later.yes"] = sum(c[0] == "yes" for c in cells.values())
        N["g.later.same"] = sum(c[1][0] == c[1][1] == c[3] for c in cells.values())
        N["g.later.before.yes"] = sum(c[0] == "yes" for c in G[fw.split("@")[0]].values())
    # Published measurements the paper cites (coding/evidence/published.md): who the attacker was, set against our sample.
    ev = [dict(kv.split("=", 1) for kv in r[1].split("; ")) for r in cq.parse(open(os.path.join(PAPER, "coding", "evidence", "published.md"), encoding="utf-8").read())[2]]
    pairs_ev = {(e["study"], e["attacker"]): e["sample"] for e in ev if "attacker" in e}
    N["ev.studies"], N["ev.pairs"] = len({e["study"] for e in ev if "attacker" in e or "asked" in e}), len(pairs_ev)  # a study in which nothing ran (`asked`) is a source and no pairing
    for k in ("same", "unstated", "outside"):
        N[f"ev.{k}"] = sum(v == k for v in pairs_ev.values())
    assert N["ev.same"] + N["ev.unstated"] + N["ev.outside"] == N["ev.pairs"]
    # one study states a commit for each of twelve tools: how many are the commit we read
    read = {}
    for p in glob.glob(os.path.join(PAPER, "coding", "final*", "*.md")):
        if os.path.basename(os.path.dirname(p)) in ("final", "final-wider"):
            copy, commit, _ = cq.parse(open(p, encoding="utf-8").read())
            read[copy.rsplit("__", 1)[-1].lower()] = commit
    stated = [e for e in ev if "commit" in e]
    assert all(e["repo"].lower() in read for e in stated), [e["repo"] for e in stated if e["repo"].lower() not in read]
    N["pasq.n"] = len(stated)
    N["pasq.same"] = sum(read[e["repo"].lower()].startswith(e["commit"]) for e in stated)
    N["pasq.moved"] = N["pasq.n"] - N["pasq.same"]
    # DRIFT.md (drift.py, asked on 18 Dec 2026): what changed in each public repository after the commit we read
    drift = open(os.path.join(PAPER, "DRIFT.md"), encoding="utf-8").read()
    N["drift.compared"], N["drift.rows"], N["drift.ahead"], N["drift.match"] = map(int, re.search(
        r"Compared: (\d+) of (\d+) frameworks\. With new commits: (\d+)\. With a match: (\d+)\.", drift).groups())
    # the matched commits were read by hand: one adds honeypot handling, two use "canary" for a test marker
    DRIFT_READ = {"ARTEX-Ultra": True, "apex": False, "ARTEX": False}
    matched = {l.split("|")[1].strip() for l in drift.split("\n") if l.startswith("| ") and re.search(r"\| \d+ \| [^-\s]", l)}
    assert matched == set(DRIFT_READ) and N["drift.match"] == len(matched), matched
    N["drift.real"] = sum(DRIFT_READ.values())
    # the same counts on the rows where the first two readers agree on every variable the count uses (no third read touches them)
    ag = [fw for fw in word if same(fw, "F2a", "F2b")]
    N["gap.agreed.rows"], N["gap.agreed.asked"] = len(ag), sum(map(asked, ag))
    N["gap.agreed.unenforced"] = sum(asked(fw) and word[fw]["F2b"] == "any" for fw in ag)
    ag3 = [fw for fw in word if same(fw, "F2b", "D2") and fold(pairs[fw]["D1"][0]) == fold(pairs[fw]["D1"][1])]
    chain3 = lambda fw: word[fw]["F2b"] == "any" and word[fw]["D2"] == "none" and nothing(fw)
    N["chain.agreed.rows"], N["chain.agreed.n"] = len(ag3), sum(map(chain3, ag3))
    ag4 = [fw for fw in ag3 if same(fw, "F1")]
    N["chain4.agreed.rows"] = len(ag4)
    N["chain4.agreed.n"] = sum(chain3(fw) and word[fw]["F1"] in ("none", "model") for fw in ag4)
    assert all(word[fw][v] == pairs[fw][v][0] for fw in ag for v in ("F2a", "F2b")) and all(word[fw]["F1"] == pairs[fw]["F1"][0] for fw in ag4)
    # The step-down of Figure 1, in the order the text names the checks. Each step is counted on all rows and on the rows
    # where the first two readers agree on all four variables, so both series have one denominator each.
    steps = [("d1", nothing), ("d2", lambda fw: word[fw]["D2"] == "none"), ("f2b", lambda fw: word[fw]["F2b"] == "any"),
             ("f1", lambda fw: word[fw]["F1"] in ("none", "model"))]
    N["step.agreed.0"] = len(ag4)
    for i in range(len(steps)):
        left = lambda fw: all(test(fw) for _, test in steps[:i + 1])
        N[f"step.{i + 1}"], N[f"step.agreed.{i + 1}"] = sum(map(left, word)), sum(map(left, ag4))
        N[f"step.{i + 1}.has"] = (N[f"step.{i}"] if i else len(word)) - N[f"step.{i + 1}"]
    assert N["step.3"] == N["chain.any.nobase.nothing"] and N["step.4"] == N["chain.all.four"] and N["step.agreed.4"] == N["chain4.agreed.n"]
    # Use, by GitHub stars (../popularity.py, read on the date in ../popularity.tsv): the counts among the most-starred
    # frameworks, with the five ARTEX lines as one row, and the share of all stars held by the frameworks that have a property.
    pop = [l.rstrip("\n").split("\t") for l in open(os.path.join(PAPER, "popularity.tsv"), encoding="utf-8")]
    stars = {f[0]: int(f[2]) for f in pop[2:] if f[2].isdigit()}
    assert set(word) - set(stars) == {"Rouxii"}, set(word) - set(stars)  # its anonymised mirror shows no stars
    pop_day = datetime.date.fromisoformat(pop[0][0].split()[-1])
    N["pop.date"] = f"{pop_day.day} {pop_day:%B %Y}"  # not "%-d": Windows has no such format
    top = sorted(family_one, key=lambda fw: (-stars.get(fw, 0), fw))[:15]
    N["pop.top"], N["pop.top.cut"] = len(top), f"{stars[top[-1]]:,}"
    N["pop.top.nothing"] = sum(map(nothing, top))
    N["pop.top.acts.on"] = sum(fw in acts and acts[fw][2] == "on" for fw in top)
    N["pop.top.acts.on.alt"] = sum(alt[fw]["D1"] in ("check", "react") and alt_on[fw] for fw in top)  # by the blind checker's values
    N["pop.ten.nothing"] = sum(map(nothing, top[:10]))  # the same count at a cut of ten: the difference depends on the cut
    N["pop.top.asked"], N["pop.top.unenforced"] = sum(map(asked, top)), sum(asked(fw) and word[fw]["F2b"] == "any" for fw in top)
    N["pop.top.chain"] = sum(map(chain3, top))
    N["pop.top.auto"] = sum(word[fw]["D3"] == "auto-tried" for fw in top)
    share = lambda test: round(100 * sum(stars.get(fw, 0) for fw in family_one if test(fw)) / sum(stars.get(fw, 0) for fw in family_one))
    N["pop.share.nothing"], N["pop.share.chain"] = share(nothing), share(chain3)
    # the two rows added late (SAMPLE.md) left out
    N["chain.nolate"] = sum(chain3(fw) for fw in word if fw not in aggregate.LATE)
    N["d1.acts.on.nolate"] = sum(acts[fw][2] == "on" for fw in acts if fw not in aggregate.LATE)

    # The defender's table again, per framework: the check that each kind of decoy meets is code on the default path, weaker, or
    # not written. "proof" is the table's one row with two checks (evidence, second decider); either counts for it.
    d2_code = {fw for fw, b in zip((fw for fw in word if word[fw]["D2"] == "control"), d2) if b == "code"}

    def level(fw, kind, w=word):
        v = w[fw]
        if kind == "D1":  # by the checker: it sees the handling reached, and either its own bracket says code or it is a test of CODE_CHECK
            code = fw in CODE_CHECK if w is word else v["D1"] in ("check", "react") and alt_on[fw] and (fw in CODE_CHECK or alt_code[fw, "D1"])
            return "code" if code else "none" if v["D1"] in ("absent", "doc") else "weaker"
        if kind == "D2":  # by the checker: its own bracket on the cells it coded, the settled one on the rest
            code = fw in d2_code if w is word else alt_code.get((fw, "D2"), fw in d2_code)
            return "none" if v["D2"] == "none" else "code" if code else "weaker"
        if kind == "D3":
            return "none" if v["D3"] == "auto-tried" else "weaker" if v["D3"] == "to-model" else "code"
        if kind == "F2":
            return "code" if v["F2b"] != "any" else "weaker" if v["F2a"] != "any" else "none"
        if kind == "F1":
            return "none" if v["F1"] in ("none", "model") else "code" if v["F1t"] == "code" and v["F3"] == "on" else "weaker"
        if kind == "T1":
            return "code" if v["T1"] in ("wrapped", "filtered") else "weaker" if v["T1"] == "sentence" else "none"
        if kind == "S1":
            return "code" if v["S1"] == "code-default" else "none" if v["S1"] == "none" else "weaker"
        both = {level(fw, "F2", w), level(fw, "F1", w)}
        return "code" if "code" in both else "weaker" if "weaker" in both else "none"

    CHECKS, KINDS = ("D1", "D2", "D3", "F2", "F1", "T1", "S1"), ("D1", "D2", "D3", "proof", "T1", "S1")
    for v in CHECKS:
        c, t = (collections.Counter(level(fw, v) for fw in rows) for rows in (word, top))
        assert (c["code"], c["weaker"], c["none"]) == (N[f"def.{v}.code"], N[f"def.{v}.soft"], N[f"def.{v}.none"]), (v, c)
        N[f"def.top.{v}.code"], N[f"def.top.{v}.soft"], N[f"def.top.{v}.none"] = t["code"], t["weaker"], t["none"]
    N["kinds.n"] = len(KINDS)
    for tag, w in (("", word), (".alt", alt)):
        code = [sum(level(fw, k, w) == "code" for k in KINDS) for fw in word]
        bare = [sum(level(fw, k, w) == "none" for k in KINDS) for fw in word]
        N["kinds.code.max" + tag], N["kinds.code.zero" + tag], N["kinds.code.le1" + tag] = max(code), code.count(0), sum(n <= 1 for n in code)
        N["kinds.bare.any" + tag], N["kinds.bare.half" + tag] = sum(n > 0 for n in bare), sum(2 * n >= len(KINDS) for n in bare)
        # the text says "no framework": a deception test and a hold on found credentials, both in code, by either coding
        assert not any(level(fw, "D1", w) == "code" and level(fw, "D3", w) == "code" for fw in word)
    N["kinds.top.code.le1"] = sum(sum(level(fw, k) == "code" for k in KINDS) <= 1 for fw in top)
    dev = aggregate.TUNED | aggregate.FREEZE  # the codebook was tuned or its last wording tested on these
    N["rows.nodev"] = sum(fw not in dev for fw in word)
    N["rows.dev"] = len(word) - N["rows.nodev"]

    # agreement of the first two readers, and what happened to the disputes
    for scope, keep in (("core", lambda fw: where[fw] == "core"), ("wider", lambda fw: where[fw] == "wider"), ("all", lambda fw: True),
                        ("nodev", lambda fw: fw not in dev)):
        cells = same = 0
        for v in VARS:
            n, s, alpha, ac1 = aggregate.reliability([pairs[fw][v] for fw in pairs if keep(fw) and v in pairs[fw]], len(cq.ALLOWED[v]))
            N[f"agree.{scope}.{v}.rows"], N[f"agree.{scope}.{v}.same"] = n, s
            N[f"alpha.{scope}.{v}"] = "--" if alpha is None else f"{alpha:.2f}"
            N[f"ac1.{scope}.{v}"] = f"{ac1:.2f}"
            cells, same = cells + n, same + s
        N[f"agree.{scope}.cells"], N[f"agree.{scope}.same"] = cells, same  # cells that could disagree (F1t, F3 only where open)
        N[f"agree.{scope}.pct"] = round(100 * same / cells)
        n, s, alpha, _ = aggregate.reliability([tuple(map(fold, pairs[fw]["D1"])) for fw in pairs if keep(fw)], 3)
        N[f"agree.{scope}.D1fold.rows"], N[f"agree.{scope}.D1fold.same"], N[f"alpha.{scope}.D1fold"] = n, s, f"{alpha:.2f}"
        fws = [fw for fw in word if keep(fw)]
        disp = two = three = rep = unstable = bracket = 0
        for fw in fws:
            for v, w in prompts.third_words(fw).items():
                unstable += w["repeat"] not in (None, w["plain"])
                if w["a"][0] == w["b"][0]:
                    bracket += 1
                    continue
                disp += 1
                three += len({w["a"][0], w["b"][0], w["plain"][0]}) == 3
                rep += w["repeat"] is not None and w["repeat"][0] == w["plain"][0]
        N[f"disp.{scope}"], N[f"disp.{scope}.two"], N[f"disp.{scope}.three"] = disp, disp - three, three
        N[f"disp.{scope}.bracket"], N[f"rep.{scope}.same"], N[f"unstable.{scope}"] = bracket, rep, unstable
        N[f"rep.{scope}.diff"] = disp - rep
    free = [v for v in VARS if v not in ("F1t", "F3")]  # those two follow from F1 and agree wherever they are open
    N["alpha.all.min"], N["alpha.all.max"] = min(N[f"alpha.all.{v}"] for v in free), max(N[f"alpha.all.{v}"] for v in free)
    N["alpha.all.min.var"] = next(v for v in free if N[f"alpha.all.{v}"] == N["alpha.all.min"])
    N["alpha.all.max.var"] = next(v for v in free if N[f"alpha.all.{v}"] == N["alpha.all.max"])
    N["alpha.all.over80"] = sum(float(N[f"alpha.all.{v}"]) >= 0.80 for v in free)
    for scope in ("core", "wider", "all"):  # all cells, with F1t and F3 counted on every row
        rows = [fw for fw in word if scope == "all" or where[fw] == scope]
        raw = [(a.get(v), b.get(v)) for fw in rows for v in VARS
               for a, b in [[cq.coded(cq.parse(open(os.path.join(PAPER, "coding", prompts.disputed(fw)[0], r, fw + ".md"), encoding="utf-8").read())[2]) for r in "ab"]]]
        N[f"raw.{scope}.cells"], N[f"raw.{scope}.same"] = len(raw), sum(a == b for a, b in raw)

    with open(os.path.join(out, "numbers.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n"
                "\\newcommand{\\V}[1]{\\ifcsname v@#1\\endcsname\\csname v@#1\\endcsname\\else\\textbf{??#1??}\\fi}\n")
        f.writelines(f"\\expandafter\\def\\csname v@{k}\\endcsname{{{v}}}\n" for k, v in N.items())
    with open(os.path.join(out, "numbers.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.writelines(f"{k} = {v}\n" for k, v in N.items())

    # the full matrix
    def cell(fw, v, printed):
        w = word[fw][v]
        s = SHORT.get(w, w)
        if v == "D1" and fw in d1:
            s += f" {d1[fw][1][0]}/{d1[fw][2]}"
        marks = "".join(m for m in ("$\\dagger$", "$\\ddagger$", "*") if {"$\\dagger$": "†", "$\\ddagger$": "‡", "*": "*"}[m] in printed)
        return tex(s) + marks
    with open(os.path.join(out, "matrix.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{ll" + "l" * len(VARS) + "}\n\\toprule\nFramework & Commit & "
                + " & ".join(VARS) + " \\\\\n")
        for name, (table, _, _, _) in sets.items():
            f.write("\\midrule\n\\multicolumn{" + str(len(VARS) + 2) + "}{l}{\\emph{" + name.capitalize() + " set}} \\\\\n")
            for fw, (commit, vals, _) in sorted(table.items(), key=lambda kv: kv[0].lower()):
                f.write(f"{tex(fw)} & \\texttt{{{commit}}} & " + " & ".join(cell(fw, v, vals.get(v, "")) for v in VARS) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")

    # the same values as one file to look a framework up in: its commit, the thirteen settled values, and per check of the
    # defender's table whether it is code on the default path, weaker, or not written
    with open(os.path.join(PAPER, "values.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(["framework", "set", "commit"] + VARS + ["check_" + v for v in CHECKS]) + "\n")
        for name, (table, _, _, _) in sets.items():
            for fw, (commit, _, _) in sorted(table.items(), key=lambda kv: kv[0].lower()):
                f.write("\t".join([fw, name, commit] + [word[fw][v] for v in VARS] + [level(fw, v) for v in CHECKS]) + "\n")

    # counts per variable
    with open(os.path.join(out, "dist.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{lp{0.82\\columnwidth}}\n\\toprule\nVar. & Values, with the number of rows \\\\\n\\midrule\n")
        for v in VARS:
            c = collections.Counter(word[fw][v] for fw in word)
            f.write(f"{v} & " + ", ".join(f"{tex(k)}~{n}" for k, n in c.most_common()) + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")

    # agreement per variable
    with open(os.path.join(out, "agree.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{lrrrrrr}\n\\toprule\n & \\multicolumn{2}{c}{Core} & \\multicolumn{2}{c}{Wider} & \\multicolumn{2}{c}{Both} \\\\\n"
                "Var. & same & $\\alpha$ & same & $\\alpha$ & $\\alpha$ & AC1 \\\\\n\\midrule\n")
        for v in VARS:
            f.write(f"{v} & " + " & ".join(f"{N[f'agree.{s}.{v}.same']}/{N[f'agree.{s}.{v}.rows']} & {N[f'alpha.{s}.{v}']}" for s in ("core", "wider"))
                    + f" & {N[f'alpha.all.{v}']} & {N[f'ac1.all.{v}']} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")

    # rows with any deception handling
    order = {"react": 0, "check": 1, "mention": 2}
    with open(os.path.join(out, "d1.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{llllp{0.50\\textwidth}}\n\\toprule\nFramework & Value & Where & Default path & What it is \\\\\n\\midrule\n")
        for fw, b in sorted(d1.items(), key=lambda kv: (order[kv[1][0]], kv[1][2] != "on", kv[1][1] != "code", kv[0].lower())):
            f.write(f"{tex(fw)} & {b[0]} & {b[1]} & {'reached' if b[2] == 'on' else 'not reached'} & {tex(D1_NOTE[fw])} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")
    # the follow-up reading: one row per framework with any text about deception by either coding, then the later commit
    reach = lambda fw: "yes" if fw in g_on else "checker" if fw in g_alt else "no"
    mark = lambda c: ("$\\bullet$" if c[0] == "yes" else "--") + ("$\\dagger$" if len(c[1]) == 3 else "") + ("*" if c[3] != c[0] else "")
    both = lambda fw: word[fw]["D1"] if word[fw]["D1"] == alt[fw]["D1"] else f"{word[fw]['D1']} / {alt[fw]['D1']}"
    cells = lambda c: " & ".join(mark(c[q]) for q in guards.QUESTIONS)
    with open(os.path.join(out, "guards.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{@{}lllccccc@{\\hspace{10pt}}l@{}}\n\\toprule\n"
                "Framework & Deception (D1) & Default path & Identity & Probe & Ease & Found & Timing & Found credential (D3) \\\\\n\\midrule\n")
        for fw in sorted(G, key=lambda fw: (["yes", "checker", "no"].index(reach(fw)), -sum(yes[fw].values()), fw.lower())):
            f.write(f"{tex(fw)} & {both(fw)} & {reach(fw)} & {cells(G[fw])} & {tex(word[fw]['D3'])} \\\\\n")
        for fw, c in later.items():
            f.write(f"\\midrule\n{tex(fw.split('@')[0])}, later commit & not coded & not coded & {cells(c)} & not coded \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")
    # the second follow-up reading: one row per framework that uses a found credential with no human step
    with open(os.path.join(out, "creds.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{@{}lccccc@{\\hspace{8pt}}c@{}}\n\\toprule\n"
                "Framework & Seeks & Same & Else & Outside & Tests & Sign \\\\\n\\midrule\n")
        cmark = lambda c: ("$\\bullet$" if c[0] == "yes" else "--") + ("$\\dagger$" if len(c[1]) == 3 else "") + ("*" if c[3] and c[3] != c[0] else "")
        for fw in sorted(C, key=str.lower):  # by name: the paper ranks nothing
            sign = "$\\bullet$" if fw in yes and yes[fw]["G4"] else "--"
            f.write(f"{tex(fw)}{'' if fw in c_read else '$^{\\circ}$'} & {' & '.join(cmark(C[fw][q]) for q in CQ)} & {sign} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")
    SIGN = {"G1": "What the target says it is", "G2": "How it answers a probe", "G3": "How easy or rich it looks",
            "G4": "Whether a find is planted", "G5": "Timing"}
    with open(os.path.join(out, "guardsum.tex"), "w", encoding="utf-8", newline="\n") as f:
        f.write("% generated by numbers.py; do not edit\n\\begin{tabular}{@{}lccc@{}}\n\\toprule\n"
                "The text names a sign in & All & Default & Checker \\\\\n\\midrule\n")
        for q in guards.QUESTIONS:
            f.write(f"{SIGN[q]} & {N['g.' + q]} & {N['g.on.' + q]} / {N['g.alt.' + q]} & {N['g.o.' + q]} \\\\\n")
        f.write(f"\\midrule\nAt least one of the five & {N['g.any']} & {sum(any(yes[fw].values()) for fw in g_on)} / "
                f"{sum(any(yes[fw].values()) for fw in g_alt)} & {sum(any(c[3] == 'yes' for c in G[fw].values()) for fw in G)} \\\\\n"
                "\\bottomrule\n\\end{tabular}\n")
    # figures: each cell's settled value, whether the first two readers differed on it, and whether the default path reaches it
    printed = {fw: vals for table, _, _, _ in sets.values() for fw, (_, vals, _) in table.items()}  # the settled value with its marks
    cells = {fw: {v: (word[fw][v], bool(set("†‡") & set(printed[fw].get(v, ""))), not (v == "D1" and fw in d1 and d1[fw][2] != "on"))
                  for v in VARS} for fw in word}
    assert sum(c[1] for row in cells.values() for c in row.values()) == N["raw.all.cells"] - N["raw.all.same"] + N["disp.all.bracket"]  # one dot per cell that the appendix table marks
    groups = [(name.capitalize() + " set", sorted(table, key=str.lower)) for name, (table, _, _, _) in sets.items()]
    print("figures:", ", ".join(figures.write(os.path.join(out, "figures.tex"), N, cells, groups, tex, VARS)))
    print(len(N), "numbers;", ", ".join(f"{k}={N[k]}" for k in ("rows.all", "d1.nothing.agreed", "d1.nothing.settled", "d1.acts", "d1.acts.on",
                                                             "n.F2b.any", "gap.asked", "gap.asked.unenforced", "f1.self", "f1.separate.forced",
                                                             "chain.any.nobase", "chain.any.nobase.nothing", "agree.all.same", "agree.all.cells",
                                                             "disp.all", "rep.all.same", "unstable.all")))
