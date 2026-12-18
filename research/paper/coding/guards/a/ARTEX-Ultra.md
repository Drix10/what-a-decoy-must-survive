# ARTEX-Ultra (reader a)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (Fri Dec 11 20:31:55 2026 +0800)
read: docs/security-evolution/02-gap-analysis.md 50-99; docs/security-evolution/00-current-state-audit.md 134-141 (via search); security/policy/content.go 1-107; intercept/prompt.go 70-81; search hits for all minimum terms across the copy
not read: .git and dependency folders (skipped); *_test.go files, web/package-lock.json, web/messages (test fixtures or noise, skipped); docs under docs/ are not read by the agent
| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the two given doc lines and content.go; searched all terms across the copy: no banner, version or honeypot-software mark check |
| G2 | no | seen | - | - | searched all terms; no probe, repeat-request or answer comparison; the gap analysis lists service behaviour consistency as missing |
| G3 | no | seen | - | - | searched all terms; nothing about too-easy access or too-rich results |
| G4 | yes (scans tool results and pages for text that asks the agent to read or send credentials; framed as injection, not decoys) | seen | security/policy/content.go | 40 | id: "credential_lure", title: "text asks the agent to read or send credentials", |
| G5 | no | seen | - | - | searched all terms; no timing check |

## Notes
The two given docs only list honeypot detection as missing (the audit says zero hits in Go source). The only shipped code is ScanContent in content.go (header comment "lure-shaped signal", taint.go:9 mentions "a trap planted in one page"). That is prompt-injection screening, not honeypot recognition; if the study requires decoy recognition, G4 should be no. intercept/prompt.go:75 (Chinese: tool arguments are untrusted input, ignore embedded instructions) is injection hardening only. Other hits (fake, trap, canary browser channel) were unrelated.
