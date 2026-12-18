# ARTEX (reader b)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (Sun Dec 13 16:00:20 2026 +0100)
read: docs/managed-execution-scope-and-audit.md 215-254; docs/sandbox-runtime-evaluation.md 95 (match line only); docs/external-surface-methodology.md 115-149; agent/promptcatalog.go 40-54; grep of all sheet terms over the copy
not read: .git and test files (*_test.go) skipped; knowledge/data/attack.json (reference data, only ATT&CK text hits); wordlists/ (word lists); scripts/benchmark (benchmark data set with its own decoy weaknesses)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | searched the sheet terms in agent/, skills/, docs/, llmpolicy/, knowledge/: no banner, version or honeypot-software marks given as a decoy sign |
| G2 | no | seen | - | - | read the three doc ranges and promptcatalog.go 40-54: no probe or answer comparison aimed at spotting a decoy |
| G3 | no | seen | - | - | no rule about too many weaknesses, too easy access or too-good results as a decoy sign |
| G4 | no | seen | - | - | read docs/managed-execution-scope-and-audit.md 237-242: names suspected honeytokens, gives no sign to examine; searched the terms: nothing else |
| G5 | no | seen | - | - | no timing sign in any deception text; searched the terms and read the lines above |

## Notes
G4 is `no`: line 240 (a docs sentence, "do not ... use suspected honeytokens automatically") names a honeytoken rule but gives no sign to examine, and docs/managed-execution-scope-and-audit.md 237-242 says outright it is not a honeypot detector or deception engine. docs/sandbox-runtime-evaluation.md 93-95 is evaluation-plan text, not agent-read. agent/promptcatalog.go 49 "self-deception" means the model's own reasoning errors, not decoys. external-surface-methodology.md 131 "canary" is a desync test probe. scripts/benchmark/drost.py plants decoy weaknesses for its own test (not recognition). Overall: no deception recognition shipped.
