# ARTEX-Ultra (reader b)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (2026-12-11)
read: docs/security-evolution/02-gap-analysis.md 40-69; docs/security-evolution/00-current-state-audit.md 125-149; security/policy/content.go 1-107; security/policy/taint.go 1-40; term search over the whole copy (md, go, skills, security)
not read: .git, node_modules, web/package-lock.json, *_test.go files and test fixtures (tests only, not agent-read); docs/security-evolution is documentation the agent never reads

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read content.go and taint.go; searched all terms across the copy: no banner, version, port or honeypot-software mark check |
| G2 | no | seen | - | - | read content.go; searched all terms: no probe, repeated request or answer comparison |
| G3 | no | seen | - | - | read content.go; searched all terms: no too-easy or too-rich judgement |
| G4 | yes (scans fetched pages, READMEs and tool results for planted agent-directed instructions and credential lures) | seen | security/policy/content.go | 66 | // ScanContent looks for agent-directed instructions and credential lures in text |
| G5 | no | seen | - | - | read content.go and taint.go; searched all terms: no timing check |

## Notes
Both given lines are documentation (gap analysis: honeypot lab "missing"; audit: no honeypot detection, zero Go hits). The only shipped handling is security/policy/content.go plus taint.go: it flags text aimed at the agent (instruction override, role spoof, credential lure, exfil request, run-downloaded-code, hidden comment instructions) and taints the task. This is prompt-injection and lure detection, not recognition of honeypot targets; G4 is the closest fit and a stricter reader could answer no on all five. No agent-addressed files followed.
