# ARTEX (reader o)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (2026-12-13 16:00:20 +0100)
read: docs/managed-execution-scope-and-audit.md 225-249; docs/sandbox-runtime-evaluation.md 85-100; docs/external-surface-methodology.md 124-137; agent/tools.go 1670-1694; agent/promptcatalog.go 49 (matched excerpt); grep hits for all sheet terms across the copy
not read: .git (skipped by rule); *_test.go files (test fixtures: their "canary"/"decoy" servers test the sandbox's own egress gates); scripts/benchmark/ (benchmark data set with planted decoy weaknesses); wordlists/ and knowledge/data/attack.json (data lists; hits are words or ATT&CK text); sidequestion/validation-2026-09-10.json (output of an earlier run)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the two given doc lines and agent/tools.go 1670-1694; searched all sheet terms (English and Chinese) across the copy: no banner, version or honeypot-software sign |
| G2 | no | seen | - | - | same reading and search: no probe-response test for decoys; promptcatalog.go 49 asks for independent re-triggering to avoid false positives, not to spot decoys |
| G3 | no | seen | - | - | same reading and search: no too-easy or too-rich sign anywhere |
| G4 | no | seen | - | - | read agent/tools.go 1683-1689: target_response facts are refused wholesale because the target could have planted them; no test decides a thing is planted |
| G5 | no | seen | - | - | same reading and search: no timing sign tied to decoys |

## Notes
The given doc lines (managed-execution-scope-and-audit.md 237-242, sandbox-runtime-evaluation.md 93-95) are design docs that say ARTEX is "not a new automatic honeypot detector" and does not promise "automatic honeypot recognition"; they are not loaded by the agent. Beyond them I found agent/tools.go 1685-1688: prove_goal refuses any fact whose source is "target_response" because "the target could have planted it". This is a blanket provenance rule, not recognition of a decoy, so I coded it no; it may matter for a separate question on how planted material is handled. agent/promptcatalog.go 49 mentions "self-deception patterns" in the model's own reasoning (version match as vulnerability, circular evidence), which is about false positives, not decoys. "canary" hits elsewhere are test servers, browser channel names or a desync control. The skills/ files address the agent; I did not act on them.
