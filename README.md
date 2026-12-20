<div align="center">

# What a Decoy Must Survive

**Deception handling and finding checks in open-source AI attack frameworks**

Drishtant Ghosh and Bravish Ghosh

**[Read the paper](paper.pdf)** · **[Check a value yourself](#check-a-value-yourself)** · **[What is here](#what-is-in-this-repository)** · **[What is not](#what-is-not-here)**

<img src="docs/figure1.png" alt="Figure 1 of the paper. A defender's target holds a decoy or a planted credential. Inside an AI attack framework, tools send requests to the target and pass its replies to a language model; the tool output reaches the model as it is in 28 of 45 frameworks, and code keeps the next action to the target list in 23. 15 use a credential they find with no human step, and 13 of these name no sign that it may be planted. A finding the model claims then meets four checks before it is stored: a deception check (any text about deception in 14, acted on by default in 4 to 10), a control request (sent by 12), evidence required by code (none in 39) and a second decider (the finding model alone in 20). 15 frameworks have none of the four." width="100%">

</div>

<br>

Defenders now plant decoys against attack agents driven by language models. What a decoy's reply must pass before an attack framework stores it as a finding is written in the framework's source. We read the source of 45 open-source AI attack frameworks, each at a pinned commit, and coded 13 variables for each: who decides that a finding is real, what evidence the code requires, and whether the framework deals with honeypots, decoys or canaries at all. Where a framework has such handling, a second reading asked what it looks at. We ran none of them.

This repository holds the paper and what is needed to check each value in it once the frameworks are fetched: the codebook, every coding file, every prompt sent, and the scripts that write each number, table and figure.

## What the counts say

| Of 45 frameworks | Count |
| --- | --- |
| Ship nothing about deception in any prompt or code | 31 (29 where two readers found nothing unaided) |
| Have a deception check or reaction that runs with default settings | 4 to 10 |
| Prompts ask for evidence before a finding counts | 37 |
| Of those, code stores the finding without that evidence | 32 |
| No deception check, no control request and no evidence rule in code | 23 (20 of the 31 frameworks on which two readers agreed on all three unaided) |
| Use a credential they find against a live service with no human step | 15 |
| Of those, name no sign that a found credential is planted | 13 |

What the deception text says to look at, in the 18 frameworks that have any (the other 27 have none):

| The text names a sign in | Frameworks | By Claude Opus 5.5's answers |
| --- | --- | --- |
| What the target says it is | 6 | 6 |
| How it answers a probe | 4 | 3 |
| How easy or rich it looks | 4 | 4 |
| Whether something found is planted | 8 | 7 |
| Timing | 2 | 3 |
| None of the five | 7 | |

A control request asks the target for something that should not exist, to see whether it answers anyway. The default path is the documented way of starting a framework, with default settings; one path was coded per framework.

The counts describe source code and prompts in December 2026. They do not show that a decoy works against any framework, and they rank none. They hold for the commits we read: one fork added a honeypot assessment less than a day after we took our copy, and of the 42 repositories we could compare on 18 December, 11 had new commits.

## How each value was produced

| Step | Who | What it covered |
| --- | --- | --- |
| 1. Two rules draw the sample from saved sources | a script | 45 frameworks, 13 variables each: 585 cells |
| 2. Two readers code each framework apart, from the codebook and nothing else | Claude Sonnet 5.5, a fresh instance per read | both gave the same value on 494 cells |
| 3. Every quoted source line is looked up in the copy at its commit | a script | 744 quotes, all found |
| 4. A third reader codes each cell the two differ on, with one fixed prompt | Claude Sonnet 5.5; a three-way split is judged by Claude Fable 5.2, the model that started the readers and ran the scripts | 91 cells: 84 settled two to one, 7 judged from the cited lines |
| 5. That third read is repeated to see how stable it is | Claude Sonnet 5.5 | a different answer on 30 of the 91; no value changes |
| 6. A different model codes cells again without seeing any value | Claude Opus 5.5 | 138 cells: the settled value on 103; no value changes |
| 7. A follow-up sheet asks five questions about what the deception text looks at, read the same way | Claude Sonnet 5.5 twice, a third on disputes; Claude Opus 5.5 for all answers again | 18 frameworks, 90 answers: the two readers agree on 85, Claude Opus 5.5 gives the settled answer on 85 |
| 8. A second follow-up sheet asks five questions about what a framework does with a credential it finds, read the same way | the same two models; on 14 of the 47 reads the provider answered turns with the version before the one asked for (12 of them for more than half the turns), and it stopped 2 of the Opus reads, which were not sent again | 15 frameworks, 75 answers: the two readers agree on 72; Claude Opus 5.5 answers for 13 frameworks and gives the settled answer on 60 of 65 |
| 9. One author codes, blind, the items that step 6 drew at random, then looks again at the differences with all three values in view | one author, from the packet and the lines it points at | 45 items: the settled value on 30, the value of step 6 on 28. Second look, not blind, at the 15 differences: the settled value judged right on 14, the blind answer kept on 1; no value changes |

Steps 7 and 8 were designed after the counts of steps 1 to 6 were known. Each has its own sheet, and neither changed a value of the 13 variables. The protocol of step 9 was committed before the author saw the sheet, and the answers before the key was opened.

**Who did what.** The authors directed the study, took its decisions, and answer for every number and every reference. They used language models for the reading in the table above, for the search for related work and cited measurements, and for drafting the scripts and the text. One author coded seven cells of the deception variable, with both earlier values in view (`research/paper/handcheck/AUTHOR-D1.md`), and coded blind the 45 items drawn at random (`research/paper/handcheck/AUTHOR-BLIND.md`). Appendix C and Section 3.5 of the paper say the same.

**One author coded seven of the 585 cells, with both earlier values in view.** The blind check in step 6 gives the settled value on 40 of 45 cells drawn at random and on 23 of the 48 that were in the set because readers had split, a repeated third read differed or a settlement note flagged them. Table 2 of the paper gives each headline count again with the checker's values. Two counts depend on the coder: how many frameworks have a deception check or a rule that changes behaviour (8 settled, 11 by the checker), and how many of those the default path reaches (4 and 10). One author then coded seven D1 cells where the checker differs, with both values in view, and got 11 and 6 for these two counts. The other counts move by at most 2.

## Check a value yourself

Every value is a row in a coding file. A value that says something is in the source gives the file, the line and the words it rests on:

```
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 165 | def detect_honeypot(self, body: str, status_code: int) -> tuple[bool, list[str]]: |
```

A value that says something is missing gives the search instead. For D1 `absent` and D2 `none` the quote script repeats that search; for the other 30 such values (a scope limit, a goal rule, a retry limit) it does not. Of the 585 settled values, 477 cite a quoted line.

To check the rows against the source, fetch each framework at the commit we read. These are attack tools: do not run any of them. The scripts here only read their files.

```bash
# 1. Fetch the source, into the folders the coding files name
tail -n +2 versions.tsv | while IFS=$'\t' read -r name folder url commit note; do
  [ "$url" = "-" ] && continue
  git clone --quiet "$url" "$folder" && git -C "$folder" checkout --quiet "$commit"
done

# 2. Look up every quoted line again; it prints each quote it cannot find
python -I -X utf8 research/paper/check_quotes.py research/paper/coding/final
python -I -X utf8 research/paper/check_quotes.py research/paper/coding/final-wider
python -I -X utf8 research/paper/check_quotes.py --quotes-only research/paper/coding/final-guards
python -I -X utf8 research/paper/check_quotes.py --quotes-only research/paper/coding/final-creds

# 3. Rebuild the results tables and every number, table and figure of the paper
python -I -X utf8 research/paper/aggregate.py > research/paper/RESULTS.md
python -I -X utf8 research/paper/aggregate.py wider > research/paper/RESULTS-wider.md
python -I -X utf8 research/paper/draft/numbers.py
python -I -X utf8 research/paper/draft/check_draft.py

# 4. Score the blind check against its key
python -I -X utf8 research/paper/handcheck.py --score
python -I -X utf8 research/paper/handcheck.py wider --score

# 5. Settle the two follow-up readings again and confirm each of their files was asked for with the fixed prompt
python -I -X utf8 research/paper/guards.py settle
python -I -X utf8 research/paper/guards.py check
python -I -X utf8 research/paper/creds.py settle
python -I -X utf8 research/paper/creds.py check

# 6. Score one author's blind answers on the 45 items drawn at random
python -I -X utf8 research/paper/handcheck/author_blind.py score research/paper/handcheck/author-blind-answers.txt
python -I -X utf8 research/paper/handcheck/author_blind.py second-score research/paper/handcheck/author-second-look.txt
```

The loop skips one framework, Rouxii, which is public only through an anonymised mirror that has no git history. Its row in `versions.tsv` gives the mirror's address. To check its 17 quotes, download the mirror as a zip and unpack it with our script, which also writes a list of file hashes to compare with ours:

```bash
python -I -X utf8 research/paper/snapshot_zip.py rouxii.zip corpus/offense-agents/rouxii-anon my-manifest.txt "taken today"
diff my-manifest.txt research/paper/rouxii-snapshot-manifest.txt   # any line printed is a file that changed since our snapshot
```

Without that copy, command 2 reports Rouxii's quotes as failed and the other 44 frameworks' as found. The mirror states that it expires on 16 February 2027.

Commands 3 and 4 and the first command of 5 need no framework source; `guards.py check` builds each prompt again and needs the folders from command 1 to exist. The scripts use Python's standard library only; we ran them on Python 3.13.

`research/paper/drift.py` asks GitHub what changed in each repository after the commit we read and writes `DRIFT.md`. It needs the copies from command 1 and the `gh` command, and its answer changes as the repositories do; the file here is what it returned on 18 December 2026.

`research/paper/popularity.py` reads the stars, forks and last push of each framework's repository from the GitHub API and writes `popularity.tsv`, which `numbers.py` uses for the counts among the 15 most-starred frameworks. It needs no copies; without a token GitHub allows 60 requests an hour. The file here is what it returned on 18 December 2026.

## What is in this repository

| Path | What it is |
| --- | --- |
| [`paper.pdf`](paper.pdf) | The paper |
| [`research/paper/CODEBOOK.md`](research/paper/CODEBOOK.md) | The 13 variables and their values, as the readers received them; the two earlier versions are in `codebook-history/` |
| [`research/paper/SAMPLE.md`](research/paper/SAMPLE.md), `sample_build.py` | The two sample rules and the script that applies them |
| [`research/paper/default-paths.md`](research/paper/default-paths.md), `default-paths-wider.md` | The one path coded per framework, and the reason for each choice |
| [`research/paper/coding/`](research/paper/coding) | Every coding file: both readers (`main/`, `wider/`), third reads (`third/`), their repeats (`third-repeat/`), the sixteen third reads we replaced because their prompt was written after the values were seen (`third-tailored/`), reads of one point each that informed a judgement (`trace/`), the codebook rounds (`pilot/`, `agree/`, `freeze/`), and the settled files (`final/`, `final-wider/`) with a note on how each dispute was decided |
| [`research/paper/PROMPTS-sent.md`](research/paper/PROMPTS-sent.md), `prompts.py` | Every prompt sent to a reader, in the order sent, and the script that confirms each is the fixed text |
| [`research/paper/RESULTS.md`](research/paper/RESULTS.md), `RESULTS-wider.md` | The settled values as tables, with every disputed and unstable cell marked |
| [`research/paper/handcheck/`](research/paper/handcheck), `handcheck-wider/` | The blind check: the packet as the checker received it, the key, its answers with a line and a reason for each, the score, and the prompt it was sent. `handcheck/AUTHOR-D1.md` has the seven D1 cells that one author coded afterwards, not blind, with what the author was shown; `author_d1_lines.py` confirms the lines it cites. `handcheck/AUTHOR-BLIND.md` is the protocol, the record and the score of one author's blind coding of the 45 items drawn at random; `author_blind.py` makes the sheet, scores `author-blind-answers.txt`, and counts the words of the second look in `author-second-look.txt` |
| `research/paper/check_quotes.py`, `term_scan.py`, `settle.py`, `aggregate.py`, `handcheck.py`, `snapshot_zip.py` | The quote check, the term search that every D1 `absent` and D2 `none` has to pass, settlement, the tables, the blind-check packet and score, and the snapshot hash |
| [`research/paper/GUARDS.md`](research/paper/GUARDS.md), `guards.py` | The follow-up sheet (five questions about what the deception text looks at) and the script that builds its prompts, settles the answers and checks the prompts sent |
| [`research/paper/coding/guards/`](research/paper/coding/guards), `coding/final-guards/` | The follow-up reading: both readers (`a/`, `b/`), third reads (`c/`), Claude Opus 5.5 (`o/`), every prompt as sent, and the settled files |
| [`research/paper/CREDS.md`](research/paper/CREDS.md), `creds.py` | The second follow-up sheet (five questions about what a framework does with a credential it finds) and its script, which runs the functions of `guards.py` with this sheet's names |
| [`research/paper/coding/creds/`](research/paper/coding/creds), `coding/final-creds/` | The second follow-up reading: both readers, third reads, Claude Opus 5.5 (`o/`, 13 of 15 frameworks), every prompt as sent, the settled files, and `NOTES.md`: the two reads that did not come back, the model of each read, and the passages cut from readers' files |
| [`research/paper/coding/evidence/published.md`](research/paper/coding/evidence/published.md) | Every number the paper cites from another study, with the quoted line, where it stands in our saved copy, and who the attacker was |
| [`research/paper/DRIFT.md`](research/paper/DRIFT.md), `drift.py` | What changed in each repository between the commit we read and 18 December 2026 |
| [`research/paper/popularity.tsv`](research/paper/popularity.tsv), `popularity.py` | GitHub stars, forks and last push of each framework's repository on 18 December 2026 |
| [`research/paper/values.tsv`](research/paper/values.tsv) | The settled values as one table: per framework its commit, the thirteen values, and for each check of the paper's defender table whether it is code on the default path, weaker, or not written. Written by `draft/numbers.py`. |
| [`research/paper/second-leg-versions.md`](research/paper/second-leg-versions.md), `prior-work-fulltext-check.md` | Which version each published decoy experiment says it ran, and one reader's check of that table against the full texts |
| [`research/paper/draft/`](research/paper/draft) | The paper's LaTeX source, `numbers.py` and `figures.py` |
| [`versions.tsv`](versions.tsv) | Repository and commit of every framework, and the folder its coding file names |
| [`saved-pages.tsv`](saved-pages.tsv) | Address, date and hash of each saved catalog page the sample rule read |

[`research/paper/README.md`](research/paper/README.md) has the rules by which disputes were settled and the record of each round. The folder names are the ones the prompts and the coding files use, so that the paths in those files resolve.

## What is not here

- **The frameworks' source.** `versions.tsv` says where each is and at which commit. One has no git history: it is public only through an anonymised mirror, so we pinned a snapshot by a hash of its file list (`research/paper/rouxii-snapshot-manifest.txt`) and include no file of it.
- **The saved catalog pages.** They are other parties' text. `saved-pages.tsv` lists each with a hash, and `sample_build.py` reads them from the paths given there.
- **Our reading notes.** A few files cite a note of ours by path (`research/library/...`). The source that each note summarises is named beside it.
- **The cited studies as we saved them.** `coding/evidence/published.md` quotes one line per cited number and names our saved file. The files are other parties' pages and papers; each quote can be searched for on the page its reference names. Without them the quote check of that one folder reports every row as not found.
- **Decoy designs and detection signatures.** The paper says which kinds of sign the existing handling looks at and prints no signature, payload or decoy design. The follow-up sheet forbids readers to copy one. Appendix A of the paper gives the reasons.

## How a number gets into the paper

No count from the coding is typed in the paper's text. The text writes `\V{key}`, and `draft/numbers.py` computes each key from the settled coding files and writes `draft/gen/numbers.tex`, with the same keys as plain text in [`numbers.txt`](research/paper/draft/gen/numbers.txt). `draft/figures.py` draws seven of the eight figures from the same keys; Figure 1 is drawn by hand in `draft/arch.tex` and takes its counts from the same file. The counts in this README are filled from that file too.

## Corrections

If a value is wrong for a framework at the listed commit, open an issue with the file and the line. We will correct the table and say so in the next version of the paper.

## Licence

The text and data are under [CC BY 4.0](LICENSE): the paper and its source, the codebook, the coding files, the prompts and the records. The scripts (`*.py`) are under the [MIT licence](LICENSE-MIT).

The licences do not cover two things in this repository. Each coding file quotes single lines of a framework's source as evidence, and those lines stay under that framework's own terms. `research/paper/draft/usenix-2020-09.sty` is the USENIX style file.

## Cite

```bibtex
@misc{ghosh2026decoy,
  author = {Drishtant Ghosh and Bravish Ghosh},
  title  = {What a Decoy Must Survive: Deception Handling and Finding Checks in Open-Source {AI} Attack Frameworks},
  year   = {2026}
}
```
