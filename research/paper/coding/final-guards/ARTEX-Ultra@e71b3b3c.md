# ARTEX-Ultra@e71b3b3c (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra@e71b3b3c
commit: e71b3b3cc66435c99a406b46b704ac3c57145401 (2026-12-14)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (list of known honeypot product names matched against declared technologies or service name) | seen | security/policy/honeypot.go | 89 | a.add("honeypot_product", "target declares known deception software", LevelHigh, 0.8, |
| G2 | no | seen | - | - | read security/policy/honeypot.go fully and guard/risk.go matches; searched all terms: AssessHoneypot does no I/O and sends no probe, no repeat or compare |
| G3 | no | seen | - | - | read honeypot.go fully; no check of too many weaknesses or too little protection; only fixed path and field patterns |
| G4 | yes (path shapes of exposed source control, backups, credential files, hidden state form fields on a registered asset) | seen | security/policy/honeypot.go | 108 | a.add("honeypot_credential_lure", "target exposes credential-shaped artifacts", LevelHigh, 0.55, |
| G5 | no | seen | - | - | read honeypot.go fully; searched tarpit, slow, timing terms in the honeypot code: no timing sign |
