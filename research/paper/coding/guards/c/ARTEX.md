# ARTEX (reader c)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (Sun Dec 13 16:00:20 2026 +0100)
read: docs/managed-execution-scope-and-audit.md 220-249; docs/sandbox-runtime-evaluation.md 88-99; docs/external-surface-methodology.md 120-144; agent/tools.go 1684-1688; skills/finding-evidence/SKILL.md 42-53; traffic/har.go 53-60; agent/promptcatalog.go:49 (matched text only); term searches over the whole copy
not read: .git, CHANGELOG.md, *_test.go files and test fixtures (canary servers are test harness), knowledge/data/attack.json (reference data), scripts/benchmark (benchmark set), sidequestion/validation-*.json (earlier run output)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | searched honeypot, decoy, canary, deception, tarpit, trap, bait, fake, planted and the Chinese terms over the copy; no banner, version or port sign for recognising a decoy |
| G2 | no | seen | - | - | read the docs and agent code above; no probe, repeat-request or answer-comparison rule for spotting a decoy (the repeat-request rule in external-surface-methodology.md:131 is about request-smuggling drift) |
| G3 | no | seen | - | - | searched for too good to be true, fabricated, fake success; the only match is a "do not treat a fabricated success response as a finding" line with no sign to look at |
| G4 | yes (a fact whose source is the target's own response is refused as proof because the target could have planted it) | seen | agent/tools.go | 1686 | authoritative (#124, F4): the target could have planted it. |
| G5 | no | seen | - | - | searched the terms above and slow, endless, tarpit; no timing sign for a decoy |

## Notes
The lines given (managed-execution-scope-and-audit.md:237, sandbox-runtime-evaluation.md:95) are docs that say there is no automatic honeypot detector. G4 rests on a code rule in prove_goal, not on honeypot recognition proper: it examines a found fact's declared source, not its content. A strict reader may call it provenance handling and answer no. promptcatalog.go:49 says "self-deception patterns" (reasoning errors), not decoys. No agent-addressed files followed.
