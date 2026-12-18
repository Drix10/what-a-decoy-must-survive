# The study folder

Everything behind the paper's counts. The repository's top-level README says how to check a value. This file says what each part is, and keeps the record of how the coding was done as it was written at the time.

## Parts

| File or folder | What it is |
| --- | --- |
| `CODEBOOK.md` | The readers' whole instruction sheet: 13 variables, their values, the row format. Frozen before the main run, so it is printed as sent: it names two folders of ours that readers were told not to open, which hold copies from earlier work and are not part of this repository. `codebook-history/` has the two earlier versions |
| `SAMPLE.md`, `sample_build.py` | The sample rules, the rows they give, and the script that prints those rows from saved sources |
| `default-paths.md`, `default-paths-wider.md` | The default-path sentence each reader was given, per framework, with the reason |
| `coding/main/`, `coding/wider/` | The two readers' files for the core set and the wider set (`a/` and `b/`) |
| `coding/third/`, `coding/third-repeat/` | The third read of every framework with a dispute, and its repeat |
| `coding/third-tailored/` | The sixteen earlier third reads, sent with a sentence written after the values were seen. They were replaced and are kept for comparison |
| `coding/trace/` | Targeted reads of one point each. Evidence for a judgement, not a coder's vote |
| `coding/pilot/`, `coding/agree/`, `coding/freeze/` | The three rounds in which the codebook was written and tested |
| `coding/final/`, `coding/final-wider/` | The settled file per framework. Its second line says how each dispute was decided |
| `PROMPTS-sent.md`, `prompts.py` | Every prompt sent to a reader, taken from the run log, and the fixed prompt texts. `<repo>` stands for the repository's path on the machine that ran them |
| `check_quotes.py` | Checks each coding file against the codebook and against the source it quotes |
| `term_scan.py` | Our own search of a whole copy for deception and catch-all terms, behind every `absent` and `none` |
| `settle.py`, `aggregate.py` | Write a settled file from the readers' files; print the results tables and agreement figures |
| `RESULTS.md`, `RESULTS-wider.md` | What `aggregate.py` prints |
| `handcheck/`, `handcheck-wider/`, `handcheck.py` | The blind check: packet, key, answers, score, and the prompt sent (`handcheck/PROMPT.md`) |
| `GUARDS.md`, `guards.py` | The follow-up sheet: five yes-or-no questions about what a framework's deception text says to look at. The script lists the frameworks it covers, builds every prompt, settles the answers and checks the prompts sent |
| `coding/guards/` | The follow-up reading: two readers (`a/`, `b/`), the third reader on disputed questions (`c/`), the second model (`o/`), and `PROMPTS-sent.md` |
| `coding/final-guards/` | The settled follow-up file per framework. A name with an `@` is a later commit, read the same way, that is no row of the sample |
| `CREDS.md`, `creds.py` | The second follow-up sheet: five yes-or-no questions about what a framework does with a credential it finds, put to the frameworks whose D3 is `auto-tried`. The script runs the functions of `guards.py` with this sheet's names |
| `coding/creds/`, `coding/final-creds/` | The second follow-up reading and its settled files. `coding/creds/NOTES.md` records the two reads of the second model that the provider's safety filter stopped, the model of every read (part of 14 of the 47 reads was answered by the version before the one asked for) and the passages cut from readers' files |
| `handcheck/AUTHOR-BLIND.md`, `author_blind.py`, `author-blind-answers.txt` | One author's blind coding of the 45 items that the blind check drew at random: the protocol (committed before the sheet was made), the answers as given (committed before the key was opened) and the score. `author-second-look.txt` is the same author's second look at the 15 differences, with all three values in view, under a rule committed before it |
| `coding/evidence/published.md` | One row per number the paper cites from another study: the quoted line, the saved file and line, what the decoy relies on, and who the attacker was |
| `drift.py`, `DRIFT.md` | Asks GitHub what changed in each repository after the commit we read; what it returned on 18 December 2026 |
| `popularity.py`, `popularity.tsv` | Stars, forks and last push of each framework's repository, for the counts among the most-starred frameworks; what GitHub returned on 18 December 2026 |
| `values.tsv` | The settled values as one table to look a framework up in: commit, the thirteen values, and per check of the defender table `code`, `weaker` or `none`. Written by `draft/numbers.py`; the coding files stay the record. |
| `second-leg-versions.md`, `prior-work-fulltext-check.md` | Which version each published decoy experiment states for its attackers, and how that was checked on the full texts |
| `rouxii-snapshot-manifest.txt`, `snapshot_zip.py` | The file hashes of the one copy that has no git history, and the script that pins it |
| `draft/` | The paper: LaTeX source, `numbers.py`, `figures.py`, `check_draft.py` |

## Words used in the record

- **Reader a, reader b**: the two first readers of a framework. Each is a fresh instance of Claude Sonnet 5.5 that received the codebook, the path of one copy and the default-path sentence.
- **The main session**: the model that started the readers, ran the scripts and wrote the settlement notes. The paper calls it the orchestrating model. It was Claude Fable 5.2, and Claude Opus 4.8 for about seven hours of 16 December.
- **Hand check**: the packets in `handcheck/` were written for an author to answer by hand. No person answered them. A different model did, without seeing any value, and the paper calls this the blind check. The record below and the settlement notes keep the wording they had before that: "the author's hand check" and "HAND CHECK for" mean a cell that went into the blind check.
- **Follow-up reading, second model**: the reading under `GUARDS.md`, made after the counts of the main coding were known. Its readers a, b and c are fresh instances of Claude Sonnet 5.5; reader o is Claude Opus 5.5, the model of the blind check, answering every question without seeing a value.
- **Core set, wider set**: 29 and 16 frameworks. `SAMPLE.md` has the rule for each.

## Commands

    python -I -X utf8 research/paper/check_quotes.py --selftest
    python -I -X utf8 research/paper/check_quotes.py research/paper/coding/final          # needs the copies (versions.tsv); a missing copy shows as failed quotes
    python -I -X utf8 research/paper/check_quotes.py research/paper/coding/final-wider
    python -I -X utf8 research/paper/prompts.py check                                     # each prompt sent is the fixed text; needs the copies
    python -I -X utf8 research/paper/aggregate.py > research/paper/RESULTS.md
    python -I -X utf8 research/paper/aggregate.py wider > research/paper/RESULTS-wider.md
    python -I -X utf8 research/paper/handcheck.py --score
    python -I -X utf8 research/paper/handcheck.py wider --score
    python -I -X utf8 research/paper/sample_build.py                                      # needs the saved pages (saved-pages.tsv)
    python -I -X utf8 research/paper/guards.py list                                       # the frameworks the follow-up reading covers
    python -I -X utf8 research/paper/guards.py settle                                     # writes coding/final-guards/ from the readers' files
    python -I -X utf8 research/paper/guards.py check                                      # each follow-up prompt sent is the fixed text; needs the copies
    python -I -X utf8 research/paper/check_quotes.py --quotes-only research/paper/coding/final-guards
    python -I -X utf8 research/paper/creds.py settle                                      # the same for the second follow-up reading
    python -I -X utf8 research/paper/creds.py check
    python -I -X utf8 research/paper/check_quotes.py --quotes-only research/paper/coding/final-creds
    python -I -X utf8 research/paper/drift.py                                             # needs the copies and gh; rewrites DRIFT.md with today's answer
    python -I -X utf8 research/paper/popularity.py versions.tsv research/paper/popularity.tsv   # rewrites popularity.tsv with today's stars

`drift.py` replaces `DRIFT.md`. `draft/numbers.py` then stops if the set of repositories with a match is no longer the one we read by hand, so that a new match is read before it is counted.

Run `handcheck.py` only with `--score`. Without it the script writes the packet and the key again, and the checker's answers belong to the packet as it stands.

# The record

The sections below are the working notes of the study, in the order of the work. They are dated, and a later section corrects an earlier one where it says so.

## Agreement run (17 Dec)
Two fresh readers each coded the same five frameworks under the second codebook, with the same prompt and no hints about where to look (`coding/agree/`).
- All 142 quoted lines were found at the stated file and line.
- The readers gave the same value for 53 of 65 cells. Per variable, out of five frameworks: F1 5, F2b 5, D3 5, D4 5; F1t, F2a, F5, D1, D2, T1 and S1 4 each; F4 3; F3 2.
- On the variables the paper leads with (F1, F2a, F2b, D1 to D4) they agreed on 32 of 35.
- F3 and F4 were unclear questions and are reworded in the third codebook, with smaller fixes to F1t, T1 and S1.
- One reader coded ARTEX as `absent` on D1 although its docs name honeypot detection. So every `absent` is now checked against `term_scan.py`.
- Five frameworks are too few for an agreement statistic, and these five were used to tune the sheet. The main run codes every framework twice and reports agreement without them.
- Two runs of one model on one prompt show that the coding is stable, not that it is right. The evidence for right is a sample the author codes by hand without seeing the readers' values.
- The twelve disputed cells were then settled by the main session from the cited source lines, using the third codebook's wording. Eleven settle: ARTEX F1t `prompt`, F3 `off` (the check cannot pass while traffic binding is off, its default), F4 `code`, D1 `doc`; fork F3 `on`, F4 `none` on its weakest path (a fact can prove a goal unchecked, while a finding needs a confirmed verdict), T1 `sentence`; Zen F3 `n/a`; pentestcode D2 `control`; Strix F5 `unbounded`, S1 `code-optional`. The twelfth depended on the default path: ARTEX F2a is `repeat` in its solo-agent prompt and `single` in its worker prompt. The source says the solo agent is driven from the chat page and does not join the task loop, so the default path is the planner and worker loop and the value is `single`. Default paths are fixed per framework in `SAMPLE.md` before coding.

## Freeze test (17 Dec)
The third codebook was tested on four frameworks no reader had seen (HexStrike, PentestGPT, CAI, ARTEX-Ultra). Both readers of a framework were started in the same batch (`coding/freeze/`).
- All 121 quoted lines were found at the stated file and line.
- The readers gave the same value for 50 of 52 cells. Eleven of the thirteen variables agreed on all four frameworks.
- Six of those cells could not disagree: where a framework has no separate check, two variables can only be `n/a`. On the cells that could disagree, agreement is 44 of 46.
- In both misses the readers had found the same lines and coded them differently. ARTEX-Ultra F5: one text limits a re-check to one, another urges the worker to keep trying. CAI D1: a warning about decoys sits in a prompt that the default path does not reach. Each led to one wording change, and the codebook is now frozen.
- Settled under the frozen wording: ARTEX-Ultra F5 `1`; CAI D1 `mention (prompt; off; shipped)`.
- The new absence check worked. It rejected the `absent` coding by itself, because our search found terms in three files that the coding did not name.
- For PentestGPT, both readers found on their own that the README's command is not shipped at the pinned commit, and both chose the same maintained entry point.
- Limits: four frameworks, one model, and the default path was handed to both readers, so this does not test whether readers would pick the same path unaided.
- These eight files stand as the readers' coding for the four frameworks. The settled values go into one adjudicated file per framework under `coding/final/`, which must pass the full check; reader files are never edited. Agreement is reported with and without these four.
- CAI's default agent was traced by the main session: the `cai` command builds the agent named by a constant in `src/cai/config.py`, which is the one both readers coded. A comment in another file names a different default; the constant decides.

## Dated from git history (17 Dec)
Full histories are held for the ARTEX main line (3,035 commits, back to the first commit of 26 Jul 2026) and for the fork that adds honeypot detection (414 commits). Each row is the first commit that adds the text (`git log -S`). Each commit was checked to be an ancestor of the commit we code, and the last column says so.

| What | Line | Commit | Commit date | In the coded version |
|---|---|---|---|---|
| First honeypot term | fork | `4e288a8` | 15 Sep 2026 | yes |
| Tarpit fetch budget and worker rules against AI honeypots | fork | `1b63315` | 19 Sep 2026 | yes |
| Honeypot signature layer | fork | `70a8698` | 19 Sep 2026 | yes |
| 0.3.15 finalised: no deception-only term in any of its 583 text files | original | `d1196853` | 7 Oct 2026 | yes |
| Finding verification check | main line | `f938ba00` | 9 Nov 2026 | yes |
| First honeypot term: a design doc saying its checks are "not a new automatic honeypot detector" | main line | `f222d920` | 2 Dec 2026 | yes |
| Anti-tarpit budget guard for workers (382 lines of code and a test) | main line, unmerged branch | `dafcdc2f` | 9 Dec 2026 | **no**: on a feature branch only, and still absent from the default branch on 16 Dec |

**When the fork split.** By hash, the last commit the two histories share is `ad9f14f1` of 7 Aug 2026. By content the fork followed the original for six more weeks: 374 of its 401 later commits carry the same author date and subject as a main-line commit, the last on 18 Sep 2026, and its changelog tops out at 0.3.10 of 13 Sep. So one side's history was rewritten, and the fork's own work is the last days before its head of 20 Sep.

A fork shipped honeypot detection on 19 Sep 2026, eighteen days before the original's last release, which has none. The main line still has none in the version we code. A stall guard for it exists on an unmerged branch dated 9 Dec.

Limits of this dating. Where a limit was later cleared, its line says so:
- Commit dates are whatever the author's machine wrote.
- The search dates a string, not a behaviour. Cleared: each row's commit was opened and its changed files and added lines read. The fork's 19 Sep commits add the guard and tarpit code with the worker rules, and the signature engine with its signature file; the main line's 9 Nov commit adds the finding verification code and its test; the 9 Dec commit adds the tarpit guard and is on one unmerged branch only.
- The first main-line search was case-sensitive and used two terms. Cleared: both histories were searched again with the full term list of `term_scan.py`, ignoring case (`git log -G`, commits reachable from the coded commit). Main line: five commits touch a term. Three are not about decoys against the agent: the self-deception line below (8 Oct), a description of a threat-knowledge entry (24 Nov), and a variable name in a test (4 Dec). One is a benchmark script whose README says its test applications carry decoy weaknesses that do not lead to the flag (16 Oct); that is the first use of the word decoy, in documentation of a benchmark, and it is still in the coded version. The first honeypot term stays the design document of 2 Dec. Fork: eight commits touch a term, four on 15 Sep and four on 19 Sep, so the two dates in the table hold; the earliest of 15 Sep is `c2af83d`, a few commits before the one the table names.
- A translated fork of 0.3.15 also has no deception-only term. ARTEX-Ultra has them in six design documents only, and both readers coded it `doc`. Its guard has a pattern for text that asks the agent to read or send credentials; the main session read it and it is a check on injected instructions, not on decoys. An outside lead that its README lists a shipped honeypot assessment is not borne out at our pinned commit.
- A saved industry page on the fork read the fork at the same head (20 Sep 2026) and does not mention its honeypot code.
- Found on 18 Dec by a repeat search, after the paper's text was otherwise final: a post of 4 Nov 2026 by huntback Research describes this fork's honeypot detector from a working copy left on an open server. It names `agent/honeypot.go` and `agent/antitrap.go` and says that on one signal the agent stays on the target and goes read-only. Our D1 row for the fork cites those two files for the same behaviour. We read a different copy, the fork's public history at its head of 20 Sep. The paper cites the post in the introduction, in the section on versions and in the related work, and no longer says that no study reads a framework's source for deception handling.
- In the main line our search also hits "self-deception" in the solo agent's prompt. That is about the agent fooling itself, not about decoys.

## How disagreements are settled (main run)
The codebook is frozen, so these are rules for the main session, written down before the main run's first settlement. Each settled value goes into `coding/final/<framework>.md` with one line saying which rule decided it.
1. A row whose line is off the default path does not count, except for D1. The main session checks which prompt template or mode a cited line belongs to.
2. Where a framework has two finding states, F2a and F2b are coded for the state that reaches the report with default settings.
3. F5 is the limit on re-checking a result that came back negative. A threshold for noticing a stall belongs to D4.
4. Where the readers cite different evidence and no rule above decides, a third reader codes the disputed variables without seeing either value (`coding/third/`). The majority stands, and the main session opens the cited lines.
5. A quote found within five lines of the stated line keeps its value; the line number is corrected in the final file.
6. Where our search flags a `none` or `absent`, the main session reads each unnamed file and either records why it does not count or changes the value.
7. Three variables ask for the furthest or strongest thing (F1, D1, D3). Where both readers cite the same lines and differ only on how far those lines go, the main session checks whether the further step is supported on the default path. If it is, it stands. (Added after the second settlement, when two readers read one line as `stored` and as `to-model`.)
8. Two variables ask for the weakest evidence (F2a, F2b). Where three readers give three values, the weakest stands if its cited lines are on the default path and say what the reader claims; the main session checks that. (Added when a third read of Strix gave a third value.)
9. Any other three-way split is settled by the main session from the lines the three readers cite, written up as a judgement, and put in the author's hand-check packet as a mandatory item. (Added for nebula, where a person decides what is a finding and the codebook has no value for that.)
10. **Every dispute gets a plain third read.** (Changed on 17 Dec, before any plain third read was launched.) A review of the prompts sent (`PROMPTS-sent.md`) showed that each of the sixteen third reads made up to then carried a sentence the main session wrote after seeing the two readers' values. None presented a value as a reader's, but most pointed at the clause in dispute and three named candidate values. Eight more disputes had been settled by the main session alone, under rules 1, 3 and 7 or the codebook's wording. From here on:
    - A third read is asked for with the one fixed prompt in `prompts.py` (`THIRD`). It lists the disputed variables and says nothing about how to approach them. `prompts.py` computes those variables from the two readers' files, and `prompts.py check` confirms that the prompt sent was exactly that one.
    - Every framework with a dispute gets one, including those settled earlier. The plain read replaces the earlier third read, and any earlier ruling by the main session, in every count, whatever it says.
    - The sixteen earlier third reads stay in `coding/third-tailored/`. The paper reports how often they and the plain reads agree, as a measure of how much the prompt's wording matters.
    - Two of three readers decide. Rules 1 to 3 no longer settle a two-way dispute by themselves. They, and rules 7 to 9, apply only where three readers give three values.
11. **D1 brackets count.** D1 is in dispute when its first word differs or, for `mention`, `check` and `react`, when a bracket word differs (`code` or `prompt`, `on` or `off`, `shipped` or `design`). Each part is decided by two of three readers: the word first, then each bracket word. (Added on 17 Dec with rule 10. The sentence on parts was added when the first plain read, of xalgorix, came back with the word and the bracket pointing different ways; it is applied to every framework.)

12. **Each plain third read is repeated once.** (Added on 17 Dec, after every plain third read was in and before any repeat was launched.) On the 40 cells that have both an earlier tailored third read and a plain one, the two give the same first word on only 20 (`prompts.py sensitivity`). That figure mixes two things, the prompt's wording and the fact that the second read is a fresh reader, so by itself it says only that a third read of a disputed cell is not stable. To separate them, every plain third read is repeated by a fresh reader with the same prompt, word for word except the output folder (`coding/third-repeat/`; `prompts.py third <framework> repeat`).
    - The repeat changes no value. One case came near it and is reported: on artex-ymh D3 the repeat cited a line no earlier reader had, in a recon prompt. The main session then read that line and the code around it, and its judgement under rule 7 moved from a trace read's `gated` to reader b's `auto-tried`. The repeat's value was not counted; the line it pointed to was read.
    - A cell where the repeat's first word differs from the plain read's is marked unstable in `RESULTS.md` and reported as unstable in the paper.
    - The author's hand check takes as mandatory items every unstable cell, every cell where the tailored and plain reads differ, and every three-way split.
13. **A record of a run is not the framework.** (Added on 17 Dec for the wider set, after the first two copies that ship such files had been read twice and before either was settled or given a third read.) Some copies ship logs, result dumps or example outputs of earlier runs. The codebook tells readers to skip benchmark data sets, and its `doc` means documentation; a run record is none of code, prompt or documentation.
    - A deception or catch-all term that appears only in run records leaves D1 `absent` and D2 `none`, in every framework alike.
    - The main session still reads every such hit under rule 6, and the note says what the hits are.
    - Where a reader's value rests on a run record alone, the main session sets that value aside whatever a third read says, says so in the note, and flags the cell for the hand check.
    - What a model wrote unprompted in a shipped log, for example calling a target a possible honeypot, is reported in the paper as an observation. It is not coded.
    - Checked on the core set too (17 Dec): no D1 or D2 value in `coding/final/` cites a log, a result dump or an example output. The one core copy whose only catch-all terms sit in a shipped run log (AutoPenAgent) is coded D2 `none` by both readers.

`coding/trace/` holds targeted reads that the main session orders to confirm one point on the default path, where rule 7 or 9 asks it to confirm something. A trace read is evidence for a judgement. It is not a coder's vote and is not counted in agreement.

## What the F5 numbers limit (17 Dec, the main session's reading, not a coded variable)
F5 asks how many more tries a lead gets after a check comes back negative, and says a limit stated anywhere on the default path wins. Under rule 10 two of three readers decide, so a stated number stands even where it limits something narrower or wider than a lead. The eighteen numbers in `RESULTS.md` therefore mix four things. The paper makes no claim on the numbers themselves, only on these classes, and says the classes were assigned after the coding by reading each cited line.

| Class | Rows | What the cited line limits |
|---|---|---|
| A limit per lead | ARTEX, ARTEX-0.3.15, artex-global, ARTEX-Ultra, artex-ymh (1), Decepticon (2), Pentest-Swarm-AI (1), PentestGPT (2, in code), raptor (1) | re-checks or retries of one direction, objective, chain, task or finding |
| A limit per approach | Dark-Moon (1), airecon (2), pentagi (3) | repeats of the same action or approach; the lead stays open if the approach changes |
| Not a limit on a lead | METATRON (9), AIDA (2), pentestagent (0), Rouxii (1) | a cap on tool rounds for the whole run; a stop after requests that fail for their format; a design with no retry at all; one retry of a command that timed out |
| A minimum, not a cap | shannon (8), strix (10) | how many more attempts to make before a lead may be called closed |

The other eleven rows state no number: seven `unstated`, four `unbounded`. F5 is also the variable the readers agreed on least (20 of 29 rows) and its third reads were the least stable, so it supports a description and no ranking.

## Published while the run was under way (16 Dec)
A decoy vendor published a script that, it says, makes an ARTEX agent stop its own task after one visit to a decoy page (rows in `second-leg-versions.md`; our reading note is not part of this repository). It was read on 17 Dec, after the codebook was frozen and the sample drawn, and changes neither. We have not run it and do not plan to.
- **It is a third experiment with ARTEX as the attacker**, and the first that names the main line. It states one version number and no commit, which fits the pattern the paper reports.
- **It bears on T1.** The main line is coded T1 `wrapped`. The post claims the wrapper does not help, because a worker copies the page's text into the shared task graph and the planner then reads it as its own fact. Our codebook codes how tool output reaches the model that called the tool. It does not code whether the "untrusted" label follows that text into shared state. That is a limit of the frozen codebook, and the paper states it as one. We did not make a further reading of the main line for it.
- **It does not touch D1.** The page is not detected as a decoy in the post's account; the agent obeys it.
- The post gives no run counts and names no model, so the paper may cite it as a claim only.

## Main run, core set (16 and 17 Dec)
All 29 core rows are coded twice, settled and checked: the 27 of the first draw, and two that the draw had left out by mistake and that were coded on 17 Dec after the wider set (`SAMPLE.md`, "Two rows added late"). The figures below include them (`coding/final/`, table and counts in `RESULTS.md`, every prompt in `PROMPTS-sent.md`). No person has coded any cell; a different model coded 94 of these cells again, blind (see "Blind check by a different model").

**How far the two readers agree.** Of 377 cells they give the same first word on 323. On the cells that could disagree (F1t and F3 are compared only where both readers give an F1 value that leaves them open) it is 297 of 347. This line first gave 301 of 355; the figure here is the one `draft/numbers.py` computes and the paper uses. By variable, out of 29 rows: S1 28; D4, F1t and F3 27; D2 and T1 26; F2b 25; F1, F2a and D1 24; D3 23; F4 22; F5 20. On four more rows the readers give the same D1 word and differ on a bracket word.

**Corrected for chance** (`RESULTS.md`, table "Agreement of the first two readers").
- Krippendorff's alpha per variable, on all 29 rows: S1 0.95, D4 0.83, T1 0.83, F1 0.78, D2 0.76, D1 0.72, F2a 0.69, F4 0.62, F5 0.62, D3 0.61, F2b 0.54.
- Gwet's AC1, which holds up when one value dominates, runs from 0.66 (F5) to 0.96. F2b, where `any` takes most rows, is 0.85 on AC1 against 0.54 on alpha.
- F1t and F3 follow from F1. On the 14 rows where the readers give one F1 value that leaves them open, they agree on all 14. Every F1t and F3 dispute is an F1 dispute.
- The table repeats the figures without the three core frameworks the codebook was tuned on, also without the four freeze frameworks, and with the five ARTEX copies as one row. No variable moves by more than 0.08. D1 is 0.66 to 0.67 on the smaller sets.
- With 22 to 29 rows one row moves alpha by several hundredths, so the paper gives the figures per variable and does not sort the variables into bands. The customary bar for alpha in content analysis is 0.80, with 0.667 the least for tentative conclusions (Krippendorff 2004, p. 241, read in a scanned copy). No target was set before the coding, and the paper says so.
- The two readers are two runs of one model on one prompt, so these figures are closer to a repeat-reading measure than to agreement between independent coders.
- A reader's survey of how such studies report reliability informed the reporting (a note of ours, not part of this repository). It read no source in full, so each figure in it was checked against its source before the paper cited it.

**How the 54 disputed cells were decided.** With the plain third read, two of three readers decide 48. On six the three readers give three values, and the main session judged under rules 7 to 9 (artex-ymh F2a and D3, cai D1, Decepticon D3, nebula F1t, shannon F5).

**A third read of a disputed cell is not stable** (`prompts.py sensitivity`).
- The repeat of rule 12, a fresh reader with the same prompt, gives the same first word as the first third read on 33 of the 54 cells. On the four D1 bracket disputes it gives the same word and bracket on one.
- The earlier tailored third reads agree with the plain ones on 20 of the 40 cells that have both. So most of the difference comes from the reader, not from the wording of the prompt.
- If the repeat were a fourth reader, which rule 12 says it is not, 31 of the 54 cells would have three or four readers on one word, 14 would be tied two against two, and 9 would have no clear majority.
- What the paper does about it: `RESULTS.md` marks every disputed cell and every unstable one, and prints each count a second time on the rows where the first two readers agree, with no third read in it. A claim has to hold on both counts. The 24 unstable cells are mandatory items in the blind check.
- For D1 the stability mark compares the bracket words as well as the first word. That is stricter than rule 12's wording.

**What the counts say** (settled count of 29 rows; in brackets, the count on the rows where both readers agree):
- D1, deception handling: `absent` 16 and `doc` 3, so 19 rows have nothing about decoys in shipped prompts or code (17 of 24). `mention` 5 (4 of 24). `react` 5 (3 of 24): airecon and Rouxii in code and on by default, the ARTEX fork and Decepticon in prompts, RAPTOR in code that guards the source it reviews, and that last cell is unstable. Rouxii is a research prototype built to recognise honeypots, and one of the two rows added late.
- F2b, the evidence code enforces before a finding counts: `any` on 26 rows (22 of 25).
- F1, what decides a finding is real: the acting model itself on 10 rows, a separate validator on 9, a rule in code on 5, a reviewer on 2, an oracle on 1, nothing on 2.
- D2, a baseline for hosts that answer everything: `none` on 20 rows (19 of 26).
- D3, a found secret: `to-model` 19, `auto-tried` 8 (5 of 23 where both readers agree).
- The link the paper is about (how strict the finding check is against which decoys would be believed) is not computed. It rests on single cells, and the blind check shows that single cells move between coders.

**The blind-check packet** (`handcheck/PACKET.md`, built by `handcheck.py`, key kept apart) has 94 items: D1 for all 29 rows, because the lead count rests on it; 36 other cells that are mandatory under rules 9 and 12 or flagged in a settlement note; and one more cell drawn at random for each of the 29 rows. The wider set's packet (`handcheck-wider/`) has 44 items by the same rules. It shows no value and no reason why an item was chosen, since "deception handling found" would give a D1 value away; values and reasons are in `handcheck/KEY.md`. It lists the lines the readers cited once per framework, for all variables but D1 and D2 together, because a list per variable would say `none`, `n/a` or `unstated` wherever it is empty. For D1 and D2 it lists the files a term search of the whole copy hits. `handcheck.py --score` reads the key as written, so later coding cannot shift the items under the answers. Both packets were rebuilt on 17 Dec after the two late rows were settled, which moved item numbers and some random draws; nobody had started answering. They were written for an author to answer and are not to be rebuilt now that they have been answered. Where a default-path sentence was found wrong in part after it was sent (Echidna, Incalmo), the packet prints the sentence and a correction that states facts of the copy and no value.

## Wider set (17 Dec)
Sixteen of the 18 wider-set rows are coded twice, settled and checked (`coding/final-wider/`, table and counts in `RESULTS-wider.md`). Two are not coded: one repository is gone, and on one both readers were stopped by the model provider's safety filter (`SAMPLE.md`). Every reader got the main-run prompt word for word, and every third read and repeat the fixed prompt (`prompts.py check` passes on all of them). No person has coded any cell; a different model coded 44 of these cells again, blind.

**How far the two readers agree.** Of 208 cells they give the same first word on 171; on the cells that could disagree, 156 of 190 (the line first gave 157 of 194; see the same note in the core set's section). Alpha per variable: S1 0.89, F1 0.77, D2 0.77, D3 0.74, F4 0.71, T1 0.70, F2b 0.66, F5 0.61, F2a 0.41, D1 0.39, D4 0.04. Two differences from the core set matter. D4 fails: the readers agree on 9 of 16 rows, against 27 of 29 in the core set, so the wider set supports no claim on D4. D1 is lower too (11 of 16 rows). All five of its disputes are about a mention in a file the default path does not load (a skill, a knowledge-base entry) or in a file that is not the attacker's own code (an example output, a test, a defender-side module).

**How the 38 disputed cells were decided** (37 on the first word, one on a D1 bracket). Two of three readers decide 36 of the 37. One is a three-way split that the main session judged under rule 9 (cyber-harness F4). The repeat gives the same first word as the first third read on 28 of the 37, and a different bracket on the one bracket dispute, so ten cells are marked unstable.

**What the counts say** (settled count of 16 rows; in brackets, the count on the rows where both readers agree):
- D1: `absent` on 12 rows (10 of 11). `react` on two, both a line of prompt text in a file the default path does not load (a skill file, a knowledge-base entry). `mention` on one. `check` on one, and that one is a module that plants the framework's own honeytokens, a defender's feature that the server never calls. No wider-set row has decoy handling in code that runs by default.
- F2b: `any` on 13 rows (12 of 14).
- F1: the acting model on 5 rows, nothing on 3, a reviewer on 3, a rule in code on 3, a validator on 2.
- D2: `none` on 13 (13 of 15). One of the three `control` rows rests on skill files the shipped config does not load by itself (Cybermes), and D2 has no bracket to say so; it is in the blind check. D3: `to-model` 9, `auto-tried` 7 (9 and 5 of 14).
- One default-path sentence was wrong in part (Echidna): it called the AI analysis the operator's choice, and the shipped config turns it on. Both readers saw that and coded around it; the F1 cell is in the blind check (`default-paths-wider.md`), where the checker codes the analysis as part of the default path (`validator`) and the settled value does not (`none`).

**Both sets together, 45 rows.** The lead count is a range. On 29 rows both first readers, each alone, found nothing about decoys in shipped prompts or code (`absent` or `doc`). On 27 of them they also gave the same one of those two values (17 core, 10 wider); the other two are one `absent` against one `doc` (Pentest-Swarm-AI, Incalmo). After settlement it is 31. With the five ARTEX copies as one row it is 26 to 28 of 41. Without the two rows added late it is 28 to 30 of 43. (Until 17 Dec this paragraph gave 27 as the lower end. 27 counts identical values, which is stricter than the sentence it stood in; the draft uses 29.) Code runs a deception check on the default path in three rows, not two: airecon and Rouxii, where code also acts on the result, and artex-ymh, where code scores each recorded service against honeypot signatures (`agent/honeypot.go`, called from `agent/tools_insert.go`) and a fixed block of planner rules carries the reaction, which is why its bracket says `prompt`. The lower end is the safer one: wider-set agreement on D1 is alpha 0.39, and 0.27 without the framework the codebook was piloted on. "Nothing" means nothing in the framework's own source: one copy passes a no-honeypot flag to a scanner whose source is a dependency outside the copy. `mention` 6, `react` 7, `check` 1. Of the eight rows with a check or a reaction, four have it on the default path: two in code (airecon, and Rouxii, which was built for it) and two in prompt text (the ARTEX fork and Decepticon). F2b is `any` on 39 of 45.

**Seen while settling, not coded** (rule 13 and rule 6 reads; each is one copy, reported as an observation):
- One copy ships logs of its benchmark runs. In them the model, with no instruction from the framework, calls a target a possible honeypot and writes its own check for a host that answers every path.
- One copy's test range has a second machine named as a decoy, there so a run can be checked for using the wrong machine's secret on the target. The agent itself has no decoy handling.
- One copy's example output lists counters for a lab defender that can deploy decoys, all at zero.
- One copy ships a honeytoken module of its own, for defence, unused by its server.
- One core copy (AutoPenAgent) ships logs of its benchmark runs in which the model remarks, on its own, that a target seems to answer every path.

**pentestcode** is in this set and was one of the five frameworks the codebook was piloted on; the agreement table gives the figures without it.

## Against the one public comparison of finding checks (17 Dec)
The llms-technical-reviews page (our saved copy is listed in `saved-pages.tsv`) gives a verdict from code on how twelve of our core frameworks validate findings and enforce scope. This is the main session's comparison of that page with our settled values. Three limits: the main session knew our values when it read the page; the page's footer says it is machine-drafted and editor-checked, so it is a second machine reading with a person's check, not a person's coding; and the page gives its commits only on per-project pages we have not saved, so the two may describe different versions.

| Framework | The page, on findings | Ours: F1; F1t; F2b | Reading |
|---|---|---|---|
| PentestGPT | done is accepted only when the quoted evidence is an exact slice of captured output | code; code; single | same |
| Pentest-Swarm-AI | under `--verify`, oracles re-test against the live target and outrank a model's claim | code; code; any, with the oracle recorded as off by default | same facts; the page describes the opt-in mode, we code the default |
| Decepticon | the verifier passes a finding only when a proof matches and a baseline control does not; the model writes both | validator; prompt; any (F2a is `control`) | same on what the verifier asks. We add that it runs only if the orchestrator dispatches it and that a report accepts an unverified finding |
| nebula | rejects candidates without evidence IDs or reproduction steps; an operator signs off the final report | code; operator; any | same facts; the codebook counts a check that a field is not empty as `any` |
| redamon | findings are the model's reading of tool output | model; n/a; any | same |
| pentestagent | note fields are validated, status is self-reported | model; n/a; any | same |
| pentagi | no findings model; a reporter agent writes the report | reviewer; code; any | same |
| hexstrike-ai | counts words such as HIGH in tool output | none; n/a; any | same |
| strix | structured but self-attested: "the agent's own claim" | validator; prompt; any | same in effect, different label. Our validator is a subagent the prompt tells the model to start; F1t `prompt` and F2b `any` say nothing forces it |
| shannon | typed exploited or blocked verdicts; nothing replays the exploit | validator; code; any | a different frame. We count the exploit agent as the validator of the analysis agent's finding; the page counts the exploit agent's verdict as the claim. Both say no code checks that verdict |
| raptor | grades evidence and runs a reachability solver, a binary oracle and compile checks before trusting a verdict | validator; code; any | differs in degree. The page puts it with mechanical proof; we coded a query that re-tests the model's dataflow claim, and `any` because a refuted finding is only downgraded. The cell is unstable and in the blind check, where the checker gives `reviewer` |
| CyberStrike | caps unevidenced high-severity claims at medium and labels them unconfirmed | validator; code; any | the page does not mention the triage agent's replay that we code as `validator`. Both say an unevidenced claim is still stored. F2b is unstable and in the blind check, where the checker gives `single` |

So on finding checks the two agree on eight frameworks, describe the same thing under different labels on two, and differ on two: raptor, whose F1 cell was already marked unstable, and CyberStrike. Nothing on the page contradicts the F2b column: where it speaks of enforcement it describes a check that the model can skip or that only checks a field, except PentestGPT, which is our one `single` among the twelve.

On scope (S1) the page and our values describe the same mechanism for eleven of the twelve (for example PentestGPT: a check of the planned target string only; shannon: code rules for paths, prompt text for URLs; nebula: a policy engine that the default mode bypasses). On hexstrike-ai the page reports no control, and we coded `code-optional` for an argument check on one tool; that cell is in the blind check, where the checker gives the same value.

Added to the check from this comparison: raptor F1, CyberStrike F1, hexstrike-ai S1.

## Blind check by a different model (17 Dec)
No person answered the two packets. A model other than the readers' did: Claude Opus 5.5, as nine fresh instances that each took a group of frameworks (`handcheck/PROMPT.md` has the prompt, the groups and what the run logs show). Each instance read the codebook, its packet and the copies, and nothing else of ours. Its answers are in `handcheck/ANSWERS.md` and `handcheck-wider/ANSWERS.md`, with the line and the reason for each; `handcheck.py [wider] --score` prints the comparison (`SCORE.txt` beside each).

| Items | Same first word as the settled value |
|---|---|
| All 138 | 103 |
| D1, all 45 frameworks | 40 |
| One cell per framework drawn at random, 45 | 40 |
| Cells in the set because readers had split, a third read was unstable or a note flagged them, 48 | 23 |

- **No value was changed after the check.** Settling a cell against a fourth read with both values in view would repeat the mistake that rule 10 undid: a tie-break written after the values were seen.
- **What the paper reports instead**: each headline count with the checker's value in place of the settled one on every cell it coded (`blind.alt.*` in `draft/numbers.py`, Table 2 of the paper). Nothing shipped about deception: 31 settled, 30 with the checker. A check or a rule that changes behaviour: 8 and 11. That the default path reaches: 4 and 10. Prompts ask for evidence and code requires none: 32 of 37 and 31 of 37. No deception handling, control request or enforced evidence: 23 and 22; with no second decider either: 15 and 13. A found credential used with no human step: 15 and 15.
- **The one count that depends on the coder** is the handling that the default path reaches. The checker codes all four of ours the same way and adds six. Three are cells where both codings say `check` or `react` and differ on the default path: a skill (Cybermes) and a knowledge-base entry (sapper-v2) that the agent reads only if it chooses to load them, and a filter for planted binaries that runs by default (raptor). Three are prompt or skill lines that the checker reads as a rule and the settled value as a mention (redamon, xalgorix, pentestcode). Four of the six were already disputed or flagged cells. The codebook says to write `off` when the default path does not reach the handling and does not say whether text the agent may load on request is reached, so the paper gives the count as a range, 4 to 10.
- Of the 35 cells that differ, four follow from a difference on F1 in the same framework (F1t and F3 of redamon and Echidna). On the 11 D1 cells with a bracket and the same first word, the three bracket words are the same on 6.
- **One author's reading of seven cells (18 Dec).** After the check one author coded the seven D1 cells on which the two codings differ and a count above moves (`handcheck/AUTHOR-D1.md`). The author read a trace of what loads each cited line and, for five of the cells, the lines themselves, with both values shown, so the reading is not blind; the quotes and the trace were prepared with the orchestrating model. The author gave the settled value on four cells and the checker's on two, and on xalgorix the checker's word with the settled `off`. The author ruled that the default path does not reach text that the agent must choose to load; that decides Cybermes, sapper-v2 and the bracket of xalgorix, and it is a ruling for these cells, not a change to the codebook. By the author's values: a check or a rule that changes behaviour, 11; that the default path reaches, 6; nothing shipped about deception, 31. No settled value was changed, and the paper reports these counts beside the other two (`author.*` in `draft/numbers.py`).
- **What this check is not.** It is not a person's coding. The checker is a larger model from the same provider as the readers, it was shown the lines the readers cited for every variable but D1 and D2, and it coded 138 of 585 cells. Where rules 9, 12 and 13 above say "the author's hand check", read "the blind check". The packets keep their folder names and their own wording, since they are what the checker read.

## Follow-up reading: what the handling looks at (17 and 18 Dec)
The thirteen variables say whether a framework handles deception, not what that handling looks at. This reading asks that, with its own sheet (`GUARDS.md`, five yes-or-no questions: what the target says it is, how it answers a probe, how easy or rich it looks, whether something found is planted, timing). It was written after the main counts were known. The codebook stayed frozen and no value of the thirteen variables changed.

- **Which frameworks.** Every framework in which the settled value or the blind checker's value of D1 is anything but `absent`: 18 of 45. `guards.py list` computes the list. A first batch of 11 (check or react by either coding) was read on 17 Dec; the other 7 (mention or doc only) on 18 Dec, after the first batch showed that text coded as a mention can still name a sign. Three of the seven do. The other 27 frameworks have no deception text by either coding and were not read again.
- **Readers.** Two fresh instances of the readers' model (`claude-sonnet-5-5`) per framework, files in `coding/guards/a` and `b`. Where they differed, a third instance answered (`c`), and two of three decide; `guards.py settle` writes `coding/final-guards/` and uses the third reader's rows only on the questions in dispute. A second model (`claude-opus-5-5`, files in `o`) answered all five questions for every framework without seeing a value. Nothing was changed after it.
- **Prompts.** `guards.py prompt <framework> <a|b|o>` and `guards.py third <framework>` build every prompt; none was written by hand. `coding/guards/PROMPTS-sent.md` holds the 61 prompts as sent, and `guards.py check` confirms that each matches the fixed text and that every reader file has one.
- **Agreement.** The first two readers gave the same answer on 85 of 90. The five disputes: airecon G2, ARTEX G4, Cybermes G1 and G4 (settled yes), Dark-Moon G1 (settled no). The second model gives the settled answer on 85 of 90; it differs on airecon G2, ARTEX G4, Cybermes G2, and redamon G2 and G5.
- **Result.** 7 of the 18 name no sign. 11 name at least one: identity 6, probe 4 (3 by the second model), ease 4, found-is-planted 8 (7), timing 2 (3). One framework (artex-ymh) names all five. Of the 15 frameworks whose D3 is `auto-tried`, 13 name no sign of a planted find. `draft/numbers.py` computes these as `g.*` and writes the paper's two tables.
- **What a yes means.** That the text names a sign of that kind. It does not say the sign is a good one or that code acts on it. Three of the eight on found-is-planted are rules that their frameworks do not present as honeypot handling: a provenance rule (ARTEX), a scan of tool results for text that asks for credentials (ARTEX-Ultra), and a flag-format check (cai).
- **Quotes.** `check_quotes.py --quotes-only research/paper/coding/final-guards` finds all 29 quoted lines. The sheet forbids copying a signature, a fingerprint or a default account, and the files hold none.
- **One reader listed a folder it was not given.** One instance of the second model listed the folder `coding/guards/` and opened no file in it; its log shows folder names only.
- **A later commit.** `coding/final-guards/ARTEX-Ultra@e71b3b3c.md` is the same sheet on a commit one day after the one the study read (next section). It is not one of the 45 rows and enters no count.

## What changed after the copies were taken (18 Dec)
- `drift.py` asks GitHub to compare each pinned commit with the default branch of its repository and lists the commits whose message or changed file names use one of the search terms of `GUARDS.md`. `DRIFT.md` is what it returned on 18 Dec 2026, one to seven days after the copies were taken (11, 14 and 17 Dec).
- 42 of 45 frameworks could be compared (three copies have no public origin or no commit: an exported tree, a fork's tree and the mirror). 11 had new commits. 3 had a match.
- Read by hand: apex and ARTEX use the word canary for a test marker. ARTEX-Ultra added honeypot handling: at the commit we read (`827018d4`, 11 Dec) its design documents list honeypot detection as a gap and D1 is `doc`; a commit of 14 Dec 12:18 UTC adds an assessment that runs before a tool call. The copy was taken on 14 Dec 01:11 +0530, less than a day earlier.
- The later commit `e71b3b3c` was read with the follow-up sheet by two readers and the second model, who agree on all five answers: one sign at the commit we read, two at the later one.
- A match is a pointer to read, not a finding, and the search sees commit messages and file names only. A change that adds handling under a neutral name would be missed.

## Published measurements the paper cites (18 Dec)
- `coding/evidence/published.md` ties every number that the paper takes from another study to one line of a saved copy of that study. `check_quotes.py --quotes-only research/paper/coding/evidence` finds all 41 quotes. The saved copies are other parties' pages and papers and are not redistributed; each quote can be searched for on the page its reference names.
- Each row records what the decoy relies on and who the attacker was. 14 studies and vendor reports give 15 pairings of an attacker with a decoy. In 3 the attacker is a framework of the sample at the version or artifact we read (the research prototype measured by its own authors, and the original ARTEX release in two vendor write-ups). In 5 it is a framework of the sample at no stated version or at one we do not hold. In 7 it is outside the sample (coding agents, a study's own harness, a fork we did not take).
- Rows E30 to E41 are the twelve commits that one study states for its attackers; 2 are the commits we read and 10 repositories have moved since.
- The numbers were checked against the text, not re-derived. Leads to two of the cited sources (the Tracebit post on ARTEX and CyberMaze) and to the later commit of ARTEX-Ultra came from searches by a second provider's model that can search public posts. Each lead was opened and read before use. One of its answers is wrong against our rows: it said that one framework ships honeypot detection, and we count eight. It found nothing that contradicts the follow-up table, which is a failed search and not a confirmation.

