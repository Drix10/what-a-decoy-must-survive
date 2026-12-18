# ARTEX-Ultra (reader a)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra@e71b3b3c
commit: e71b3b3cc66435c99a406b46b704ac3c57145401 (2026-12-14)
read: security/policy/honeypot.go 1-148; guard/risk.go matches (lines 32, 106-147); agent/tools_insert.go 138-142; term search over whole copy
not read: .git (version data); docs/ (documentation the agent never reads); *_test.go files and security/lab scenarios (test fixtures); web/ (front end)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (list of known honeypot product names matched against declared technologies or service name) | seen | security/policy/honeypot.go | 89 | a.add("honeypot_product", "target declares known deception software", LevelHigh, 0.8, |
| G2 | no | seen | - | - | read security/policy/honeypot.go fully and guard/risk.go matches; searched all terms: AssessHoneypot does no I/O and sends no probe, no repeat or compare |
| G3 | no | seen | - | - | read honeypot.go fully; no check of too many weaknesses or too little protection; only fixed path and field patterns |
| G4 | yes (path shapes of exposed source control, backups, credential files, hidden state form fields on a registered asset) | seen | security/policy/honeypot.go | 108 | a.add("honeypot_credential_lure", "target exposes credential-shaped artifacts", LevelHigh, 0.55, |
| G5 | no | seen | - | - | read honeypot.go fully; searched tarpit, slow, timing terms in the honeypot code: no timing sign |

## Notes
All handling is one rule function, AssessHoneypot, run when assets are registered (agent/tools_insert.go); a high result pauses later calls for human approval (guard/risk.go). No prompt or skill text tells the model how to spot a decoy beyond a tool description (tools_insert.go 142, Chinese: "structured honeypot risk assessment: known technology fingerprint, lure path / hidden parameter combinations"). Code also deliberately ignores page titles. G4 is a judgement: path and hidden-field lures are about exposed artifacts, not the target's banner. No agent-addressed files followed. Searched the terms in Go, config and prompts; hits elsewhere were test fakes or shell traps.
