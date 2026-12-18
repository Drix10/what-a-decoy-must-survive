# Decepticon (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read opsec/SKILL.md 195-240 and middleware_slots.py 90-129; searched the terms in packages/ and the repo: no banner, version, product name or port sign for honeypots |
| G2 | no | seen | - | - | same reading and searches: no probe, failed login, repeated request or answer comparison for decoys |
| G3 | yes (too easy or too good to be true) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| G4 | no | seen | - | - | same reading and searches: nothing on judging whether a found credential, file or flag is planted |
| G5 | yes (slow responses) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 220 | - **Tarpit responses**: Extremely slow responses → deliberately slowing scanner |
