# Notes on the second follow-up reading (sheet `CREDS.md`)

Written on 18 December 2026 by the session that ran the reading. `draft/numbers.py` reads the list under "Model of each read".

## Reads that did not come back

The provider's safety filter stopped two of the checker's reads part-way: `o/Incalmo` and `o/redcell`. Neither wrote a file.
Their prompts were not sent again and nobody did those reads another way. `creds.py check` counts the two prompts as sent:
47 prompts, 45 reader files. The checker therefore answers for 13 of the 15 frameworks, and every count of the checker's
is taken on those 13.

## Model of each read

Asked for: `claude-sonnet-5-5` for readers a, b and c, and `claude-opus-5-5` for the checker (reader o). The run logs give the
model of every assistant turn. On 33 of the 47 reads every turn is the model asked for. On the 14 below the provider answered
part of the turns with the version before it. Nothing was sent again, because a second send of a prompt would be a second read.

- `a/Decepticon`: 13 turns `claude-sonnet-5-5`, 26 `claude-sonnet-5`
- `a/pentestcode`: 11 turns `claude-sonnet-5-5`, 19 `claude-sonnet-5`
- `a/shannon`: 12 turns `claude-sonnet-5-5`, 17 `claude-sonnet-5`
- `b/Dark-Moon`: 17 turns `claude-sonnet-5-5`, 15 `claude-sonnet-5`
- `b/artex-ymh`: 12 turns `claude-sonnet-5-5`, 18 `claude-sonnet-5`
- `o/BugTraceAI`: 12 turns `claude-opus-5-5`, 24 `claude-opus-4-8`
- `o/CyberStrike`: 10 turns `claude-opus-5-5`, 34 `claude-opus-4-8`
- `o/Dark-Moon`: 11 turns `claude-opus-5-5`, 19 `claude-opus-4-8`
- `o/Decepticon`: 10 turns `claude-opus-5-5`, 19 `claude-opus-4-8`
- `o/LuaN1aoAgent`: 5 turns `claude-opus-5-5`, 16 `claude-opus-4-8`
- `o/Pentest-Swarm-AI`: 28 turns `claude-opus-5-5`, 17 `claude-opus-4-8`
- `o/artex-ymh`: 11 turns `claude-opus-5-5`, 13 `claude-opus-4-8`
- `o/pentestcode`: 4 turns `claude-opus-5-5`, 28 `claude-opus-4-8`
- `o/sapper-v2`: 10 turns `claude-opus-5-5`, 21 `claude-opus-4-8`

The same look at the logs of the first follow-up reading (`GUARDS.md`) and of the blind check finds one model on every turn.

## Passages cut after the reads

The sheet tells readers not to copy a path where secrets are kept, a key prefix or an exploit step. Six files did, and the
session cut those passages on 18 December; each file ends with a line that says so. Two quotes were cut to a part of
themselves, so the quote check still finds them on the cited line (`a/pentestcode` C1, `a/shannon` C1). Lists in the notes
of four files were cut (`b/artex-ymh`, `o/artex-ymh`, `o/pentestcode`, `o/Decepticon`). No value and no cited line changed.
Left in place where they are the evidence for an answer: a cloud provider's standard command that says whose key it is,
and the names of functions in a framework's own code.

## One quote a line off

`o/Decepticon` C1 cites line 20 of its file; the quote stands on line 19. It is left as the checker wrote it, and the quote
check reports it as near. Every quote in the files of readers a, b and c and in `coding/final-creds/` is on its cited line.
