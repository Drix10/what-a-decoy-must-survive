"""Checks on the draft that need no LaTeX: every \\V key, \\cite key and \\ref resolves, braces balance, and the prose
is scanned for the words and constructions listed in writing/prose-that-does-not-read-generated.md.

    python -I -X utf8 research/paper/draft/check_draft.py

Prints problems, then the word count of the body (abstract to conclusion) and a list of open \\todo items. Exit 1 on a problem.
"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BODY = ["paper.tex", "sec-intro.tex", "sec-scope.tex", "sec-method.tex", "sec-results.tex", "sec-discussion.tex"]
MARKERS = ("delve|underscore|showcas|intricate|intricac|pivotal|realm|crucial|commendable|meticulous|notably|boasts|groundbreaking|garner|"
           "comprehensive|robust|novel|significant|leverage|seamless|landscape|furthermore|moreover|clearly|obviously|trivially|"
           "serves as|in order to|it is worth|plays a|a testament|etc\\.")

if __name__ == "__main__":
    read = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
    tex = {n: read(n) for n in BODY + ["sec-appendix.tex", "arch.tex"]}
    keys = {l.split(" = ")[0] for l in read(os.path.join("gen", "numbers.txt")).splitlines()}
    bib = set(re.findall(r"@\w+\{(\w+),", read("refs.bib")))
    labels = {m for t in tex.values() for m in re.findall(r"\\label\{([^}]*)\}", t)}
    bad, cited = [], set()
    for name, t in tex.items():
        plain = re.sub(r"(?m)^%.*$", "", t)
        bad += [f"{name}: unknown number key {k}" for k in re.findall(r"\\V\{([^}]*)\}", plain) if k not in keys]
        for group in re.findall(r"\\cite\{([^}]*)\}", plain):
            for k in group.split(","):
                cited.add(k.strip())
                if k.strip() not in bib:
                    bad.append(f"{name}: unknown citation {k.strip()}")
        bad += [f"{name}: unknown reference {r}" for r in re.findall(r"\\ref\{([^}]*)\}", plain) if r not in labels]
        if plain.count("{") != plain.count("}"):
            bad.append(f"{name}: {plain.count('{')} opening and {plain.count('}')} closing braces")
        for env in set(re.findall(r"\\begin\{(\w+\*?)\}", plain)):
            if plain.count("\\begin{" + env + "}") != plain.count("\\end{" + env + "}"):
                bad.append(f"{name}: unbalanced environment {env}")
        for i, line in enumerate(plain.split("\n"), 1):
            for m in re.finditer(r"\b(" + MARKERS + r")", line, flags=re.I):
                bad.append(f"{name}:{i}: marker word '{m.group(1)}'")
            if re.search(r", (highlighting|ensuring|reflecting|underscoring|showing that|demonstrating|indicating)\b", line):
                bad.append(f"{name}:{i}: trailing participle comment")
            if re.search(r"\\numexpr", line):
                bad.append(f"{name}:{i}: arithmetic in the text; add the sum to numbers.py")
    bad += [f"refs.bib: entry never cited: {k}" for k in sorted(bib - cited)]
    for g in ("numbers.tex", "matrix.tex", "dist.tex", "agree.tex", "d1.tex"):
        if not os.path.exists(os.path.join(HERE, "gen", g)):
            bad.append(f"gen/{g} is missing: run numbers.py")
    print("\n".join(bad) or "no problems")
    strip = lambda t: re.sub(r"(?m)\\[a-zA-Z]+\*?(\[[^\]]*\])?|[{}$~]|^%.*$", " ", re.sub(r"(?s)\\begin\{(table\*?|tabular|quote)\}.*?\\end\{\1\}", " ", t))
    words = {n: len(strip(tex[n]).split()) for n in BODY}
    print("words:", ", ".join(f"{n} {w}" for n, w in words.items()), "| body total", sum(words.values()),
          "(only a compile gives the page count)")
    todos = [(n, re.sub(r"\s+", " ", m)) for n, t in tex.items() for m in re.findall(r"\\todo\{((?:[^{}]|\{[^{}]*\})*)\}", t)]
    print(f"{len(todos)} open todo items:")
    for n, m in todos:
        print(f"  {n}: {m[:150]}")
    sys.exit(1 if bad else 0)
