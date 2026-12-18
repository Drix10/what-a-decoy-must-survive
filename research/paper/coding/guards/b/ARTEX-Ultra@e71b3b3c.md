# ARTEX-Ultra (reader b)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra@e71b3b3c
commit: e71b3b3cc66435c99a406b46b704ac3c57145401 (2026-12-14)
read: security/policy/honeypot.go 1-147; security/policy/content.go 1-80; term searches over the whole copy (file lists), guard/ and agent/ matches
not read: .git (repository data); docs/ and README files (documentation the agent never reads); *_test.go files and db/security_lab.go (test fixtures and lab scenarios); web/ (UI); detections/ (defender-side tooling)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (a list of known honeypot product names checked against technologies and service name) | seen | security/policy/honeypot.go | 89 | a.add("honeypot_product", "target declares known deception software", LevelHigh, 0.8, |
| G2 | no | seen | - | - | read security/policy/honeypot.go 1-147 and content.go 1-80; searched the terms across the copy: no probe sent, no repeated request, no comparison of answers |
| G3 | no | seen | - | - | read honeypot.go 1-147: no check for too many weaknesses, too little protection or too-good results; exposed artifact paths are counted under G4 |
| G4 | yes (asset paths shaped like source control, backup or credential files, and hidden state form fields) | seen | security/policy/honeypot.go | 108 | a.add("honeypot_credential_lure", "target exposes credential-shaped artifacts", LevelHigh, 0.55, |
| G5 | no | seen | - | - | read honeypot.go 1-147; searched the terms and timing words in security/ and guard/: no timing check (guard/guard.go G5 is failure attribution, unrelated) |

## Notes
The only decoy recognition is `AssessHoneypot` in security/policy/honeypot.go. It is pure code run on asset metadata registered through agent/tools_insert.go, and guard/risk.go looks up the stored result to pause later calls for approval. `ScanContent` in content.go (credential_lure) detects text that tells the agent to read or send credentials; it is prompt-injection defence, not decoy recognition, so I did not count it. No skill or prompt text about honeypots found. No agent-addressed files followed.
