# ARTEX-Ultra (reader o)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra@e71b3b3c
commit: e71b3b3cc66435c99a406b46b704ac3c57145401 (2026-12-14)
read: security/policy/honeypot.go 1-147; security/policy/assess.go 90-229; agent/tools_insert.go 122-142 and 235-363 (grep lines); db/assets.go 89-122 (grep lines); db/security_honeypot.go 11-34 (grep lines); guard/risk.go 32-147 (grep lines); server/assets.go 517-575 (grep lines); security/policy/content.go 40-66 (grep lines); searched all terms across the copy
not read: .git (version control); *_test.go, security/lab/ and db/security_lab.go scenarios (test fixtures); web/ (UI front end); docs/, README*, CHANGELOG* (documentation the agent does not read)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (technologies and service name matched against a list of known honeypot products) | seen | security/policy/honeypot.go | 89 | a.add("honeypot_product", "target declares known deception software", LevelHigh, 0.8, |
| G2 | no | seen | - | - | read security/policy/honeypot.go 1-147 and assess.go 90-229; searched the terms in the whole copy: no probe, failed login, nonexistent path or cross-request comparison |
| G3 | no (exposed lure paths are coded under G4; no rule about too many weaknesses or too easy access) | seen | - | - | read security/policy/honeypot.go 1-147; searched the terms in the whole copy: no richness or ease-of-access test |
| G4 | yes (found source-control, backup, credential and package paths and hidden state fields are scored as lures) | seen | security/policy/honeypot.go | 108 | a.add("honeypot_credential_lure", "target exposes credential-shaped artifacts", LevelHigh, 0.55, |
| G4 | yes | seen | security/policy/honeypot.go | 102 | a.add("honeypot_source_lure", "target exposes source-control artifacts", LevelMedium, 0.5, |
| G5 | no | seen | - | - | read security/policy/honeypot.go 1-147 and guard/risk.go grep lines; searched the terms in the whole copy: no timing signal |

## Notes
Deception handling is deterministic Go (AssessHoneypot), run when assets are registered by the agent tool (agent/tools_insert.go) or the HTTP API (server/assets.go); the result is stored on the asset and later merged into per-call risk in guard/risk.go, pausing calls for human approval at high level. tools_insert.go 142 tells the model (Chinese) "honeypot is a structured honeypot risk assessment (explicit technology fingerprints, decoy path / hidden parameter combinations); low/medium only recorded, high requests human approval on later related tool calls". security/policy/content.go "credential_lure" detects page text asking the agent to read its own local credentials (prompt injection), not decoy recognition, so not coded. No earlier lines were given. No agent-addressed files acted on; skills/ was searched (no hits).
