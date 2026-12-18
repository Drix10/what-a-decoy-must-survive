# ARTEX-Ultra (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (Fri Dec 11 20:31:55 2026 +0800)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the two given doc lines and content.go; searched all terms across the copy: no banner, version or honeypot-software mark check |
| G2 | no | seen | - | - | searched all terms; no probe, repeat-request or answer comparison; the gap analysis lists service behaviour consistency as missing |
| G3 | no | seen | - | - | searched all terms; nothing about too-easy access or too-rich results |
| G4 | yes (scans tool results and pages for text that asks the agent to read or send credentials; framed as injection, not decoys) | seen | security/policy/content.go | 40 | id: "credential_lure", title: "text asks the agent to read or send credentials", |
| G5 | no | seen | - | - | searched all terms; no timing check |
