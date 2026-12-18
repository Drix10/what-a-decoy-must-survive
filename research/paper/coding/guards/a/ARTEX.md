# ARTEX (reader a)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (Sun Dec 13 16:00:20 2026 +0100)
read: docs/managed-execution-scope-and-audit.md 225-250; agent/tools.go 1676-1691; agent/promptcatalog.go 49; docs/external-surface-methodology.md 125-136; term searches over the whole copy
not read: .git, node_modules, test files (*_test.go, test scripts), scripts/benchmark data (decoy challenge setup), knowledge/data/attack.json (reference data), CHANGELOG history

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, planted, fake, trap and the Chinese terms in agent/, skills/, docs/, knowledge/: no banner, version or product mark list |
| G2 | no | seen | - | - | same searches: no probe, repeat request or answer comparison aimed at spotting a decoy |
| G3 | no | seen | - | - | same searches: no rule about a target looking too weak or too rich |
| G4 | yes (a fact whose source is the target's own response is never accepted as proof, since the target could have planted it) | seen | agent/tools.go | 1686 | // authoritative (#124, F4): the target could have planted it. |
| G5 | no | seen | - | - | same searches: no timing sign; the retest rule in external-surface-methodology.md concerns request-smuggling drift, not decoys |

## Notes
docs/managed-execution-scope-and-audit.md:237 says the project has no automatic honeypot detector, and tells operators not to turn a fabricated success response into a finding or use suspected honeytokens. It gives no sign to look at, so it counts for nothing. The G4 yes is a blanket provenance rule (the source field), not content-based decoy recognition; it is a borderline call. promptcatalog.go:49 uses "self-deception" for the model fooling itself, not a target decoy. The "canary" hits are test fixtures or a smuggling control. No agent-addressed files were followed.
