# The paper's source

`paper.tex` is the root. It reads `sec-*.tex`, `refs.bib`, the generated files in `gen/` and `arch.tex`, which draws Figure 1, and uses the USENIX style file from usenix.org: two columns on US letter.

## How numbers get into the text

No count from the coding is typed in the prose. The text writes `\V{key}`, and `numbers.py` computes each key from the settled coding files (`../coding/final/`, `../coding/final-wider/`), from the blind check's key and answers, from the follow-up reading (`../coding/guards/`, keys `g.*`), from `../DRIFT.md` (`drift.*`) and from the table of cited measurements (`../coding/evidence/published.md`, `ev.*` and `pasq.*`). A key that does not exist prints in bold with question marks, so a missing number cannot pass unseen.

    python -I -X utf8 research/paper/draft/numbers.py        # writes gen/numbers.tex, gen/numbers.txt, the generated tables and the figures
    python -I -X utf8 research/paper/draft/check_draft.py    # every number key, citation and cross-reference resolves

- `gen/numbers.txt` has every key and value as plain text.
- `figures.py` draws seven of the eight figures as TikZ into `gen/figures.tex`, from the same keys. Figure 1 is drawn by hand in `arch.tex` in the same style; its counts are `\V` keys too.
- Typed by hand: the 744 quoted lines (what `check_quotes.py` reports over the settled files), the dates and commit counts read from git history, the figures of the three codebook rounds, and the numbers quoted from other studies in the defender table and the text around it. Each number quoted from another study is a row of `../coding/evidence/published.md` with the line it was read from.
- Sentences that describe one framework (what its check does, where its rule sits) are typed by hand from that framework's settled file, so `numbers.py` does not update them. If a settled file changes, read the sentences about that framework again.

## Two builds from one source

`paper.tex` builds the named version. Uncomment `\anontrue` near its top for the anonymous one: the authors, their affiliations and the artifact address go, and nothing else changes.

## To compile

pdfLaTeX, then BibTeX, then pdfLaTeX twice. The paper is 22 pages: the body ends on page 15, the references run to page 17, and the appendices follow.

## References

Each entry in `refs.bib` has a comment that says how it was checked. `tools/check_refs.py` repeats the machine part: every arXiv entry against the arXiv record, and every web address for a reply and its page title.

    python -I -X utf8 research/paper/draft/tools/check_refs.py research/paper/draft/refs.bib
