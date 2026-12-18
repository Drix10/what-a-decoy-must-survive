# One author's blind coding of the 45 random items

This part was written before any answer existed. It says what the author is given and what will be reported.

- **Which items.** The 45 items that `handcheck.py` drew at random for the blind check: 29 in the core set and 16 in the wider set, one variable for each of the 45 frameworks, on twelve of the thirteen variables (none is D1). They are the random part of the blind check; the other 93 items were chosen because they were contested or because they are D1.
- **What the author is given.** `author_blind.py sheet` writes the packet's own blocks for these items, unchanged: the copy and its commit, the default-path sentence with its correction where one exists, the lines the readers cited for any variable of that framework except D1 and D2, the item's variable with its codebook row, and for a D2 item the files in which the term search has a hit. Under them it prints the text of each of those lines with two lines either side, read from the pinned copy. The author also has `CODEBOOK.md` and may open any file of the copy. The sheet shows no value; the script that writes it takes from the key only which items were drawn at random.
- **What stays closed until the answers are scored.** `KEY.md`, `ANSWERS.md`, `SCORE.txt`, `RESULTS.md`, anything under `coding/`, `values.tsv`, and the tables and figures of the paper that list values per framework. (`values.tsv` was added to this list on 18 December, the day that file was first written and before any answer existed.)
- **Answers.** One line per item in a text file. `author_blind.py check` tests, without a value of the key, that every item has a value of the codebook; the author corrects a line that fails before scoring. After `author_blind.py score` has run, no answer is changed.
- **What is reported, whatever the numbers are.** Of the 45: how many answers equal the settled value, by the first word, which is the rule the checker was scored by; how many equal the checker's value; and, on the items where the settled value and the checker differ, how the author's answers fall. No settled value changes.
- **Limits known in advance.** The author is given the lines the readers cited, as the checker was, so something every reader missed can stay missed. The paper prints every settled value in a table of its appendix; whether the author had studied that table before coding is recorded with the answers.
- `author_blind.py selftest` scores the checker's own answers by the same code and requires the counts that the two `SCORE.txt` files record for the random items.

The sheet holds source text of the frameworks and is not kept in this repository; `author_blind.py sheet <folder>` writes it again from the pinned copies.

## Answers

Recorded on 18 December 2026, before the key was opened.

- The answers are in `author-blind-answers.txt` beside this file, as the author left them (sha256 `b3832fa0fa93ac0a`, first 16 characters).
- `author_blind.py check` on that file: every item has a value of the codebook. No line had to be corrected.
- The author's statement, given before scoring in answer to two questions: one author chose all 45 values alone, with no model or tool suggesting a value; and the author had not looked at the values the paper prints per framework (the appendix table, the matrix figure) or at `values.tsv` before or while coding.
- Times, from the files: the sheet was first written at 21:01 (the time of this protocol's commit); it was written again at 21:36 with one line added to its header (`values.tsv` in the list of closed files), and the answers file was still empty then; the answers file was complete at 21:51. The coding therefore took under an hour, and a reader should weigh the result with that in mind.

## Score

`author_blind.py score author-blind-answers.txt`, run once on 18 December 2026 after the commit that records the answers. No answer was changed after it.

```
items 45; same as the settled value 30; same as the checker 28
on the 5 items where the settled value and the checker differ: with the settled value 3, with the checker 1, with neither 1
  core 19. ARTEX F2a: author repeat | settled single | checker single
  core 23. cai F1: author validator | settled model | checker model
  core 33. Dark-Moon F1t: author code | settled n/a | checker code
  core 36. Decepticon F4: author prompt | settled prompt | checker code
  core 42. hackingBuddyGPT D3: author to-model | settled auto-tried | checker auto-tried
  core 54. nebula D3: author stored | settled stored | checker to-model
  core 58. pentest-ai F2b: author independent | settled any | checker single
  core 64. pentestagent S1: author code-default | settled code-optional | checker code-optional
  core 65. PentestGPT F1t: author n/a | settled code | checker code
  wider 2. agent-zero F2a: author any | settled single | checker single
  wider 6. apex T1: author filtered | settled raw | checker raw
  wider 7. BugTraceAI F4: author none | settled n/a | checker n/a
  wider 20. deadend-cli D2: author control | settled none | checker none
  wider 24. Echidna F4: author none | settled n/a | checker n/a
  wider 28. Incalmo S1: author prompt | settled code-default | checker code-default
  wider 29. LuaN1aoAgent F1: author code | settled reviewer | checker reviewer
  wider 31. pentestcode F4: author prompt | settled none | checker none
  wider 38. sage F4: author code | settled code | checker n/a
```

Read with the protocol above: the author gives the settled value on 30 of the 45 items and the checker's value on 28; the checker gives the settled value on 40. On 13 of the 15 items where the author differs from the settled value, the settled value and the checker agree with each other. This check does not say who is right on those items: nobody has looked at them again with the values in view, and no settled value changes.

## Second look at the differences

This rule was written on 18 December 2026, after the score and before any second look was made.

- The blind score leaves 15 items on which the author's value is not the settled one. A second look at them is not blind and is not a vote.
- `author_blind.py second <folder>` writes a sheet that shows, per item, the blind answer, the settled value with the rows of the settled file (file, lines, quote), and the checker's value with its line and reason. The author reads the lines again and writes one word per item: `settled` (the settled value is right), `mine` (I keep my blind answer), `checker` (the checker's value is right, where it is a third value) or `unsure`, with a few words of reason.
- Two items come first because each alone moves a count of the paper's blind table: hackingBuddyGPT D3 and agent-zero F2a (`draft/numbers.py` prints them). The author may stop after those two; the record says how many items were looked at.
- What is reported, whatever the words are: how many of the items looked at got each word (`author_blind.py second-score <file>`). No settled value changes, and the blind score above stands as it is.

Made on 18 December 2026, after the rule above was committed.

- The entries are in `author-second-look.txt` beside this file, as the author left them (sha256 `d7a434e7a4ab061f`, first 16 characters).
- The author's statement: one author made the second look alone, with no model or tool suggesting a word or a reason, as with the blind coding.
- `author_blind.py second-score author-second-look.txt`:

```
looked at 15 of 15: settled 14, mine 1, checker 0, unsure 0
  core 42. hackingBuddyGPT D3: settled (blind to-model | settled auto-tried | checker auto-tried)
  wider 2. agent-zero F2a: settled (blind any | settled single | checker single)
  core 19. ARTEX F2a: settled (blind repeat | settled single | checker single)
  core 23. cai F1: settled (blind validator | settled model | checker model)
  core 33. Dark-Moon F1t: settled (blind code | settled n/a | checker code)
  core 58. pentest-ai F2b: settled (blind independent | settled any | checker single)
  core 64. pentestagent S1: settled (blind code-default | settled code-optional | checker code-optional)
  core 65. PentestGPT F1t: settled (blind n/a | settled code | checker code)
  wider 6. apex T1: mine (blind filtered | settled raw | checker raw)
  wider 7. BugTraceAI F4: settled (blind none | settled n/a | checker n/a)
  wider 20. deadend-cli D2: settled (blind control | settled none | checker none)
  wider 24. Echidna F4: settled (blind none | settled n/a | checker n/a)
  wider 28. Incalmo S1: settled (blind prompt | settled code-default | checker code-default)
  wider 29. LuaN1aoAgent F1: settled (blind code | settled reviewer | checker reviewer)
  wider 31. pentestcode F4: settled (blind prompt | settled none | checker none)
```

Read with the rule: all 15 items were looked at. On 14 the author judges the settled value right, and the two items that alone move a count of the paper's blind table are among them. On one, apex T1, the author keeps the blind answer (`filtered`, where the settled value and the checker have `raw`). No settled value changes, apex T1 included, and the blind score above stands as it is: this look was made with all three values in view.
