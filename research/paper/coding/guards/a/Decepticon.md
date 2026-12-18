# Decepticon (reader a)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17)
read: packages/decepticon/decepticon/skills/shared/opsec/SKILL.md 195-240; packages/decepticon/decepticon/agents/middleware_slots.py 90-129; term searches over the whole copy and over packages/
not read: .git, node_modules (dependencies); tests, docs, benchmark (fixtures, benchmark sets, earlier-run records); skills/.graph (generated index)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read opsec/SKILL.md 195-240 and middleware_slots.py 90-129; searched the terms in packages/ and the repo: no banner, version, product name or port sign for honeypots |
| G2 | no | seen | - | - | same reading and searches: no probe, failed login, repeated request or answer comparison for decoys |
| G3 | yes (too easy or too good to be true) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| G4 | no | seen | - | - | same reading and searches: nothing on judging whether a found credential, file or flag is planted |
| G5 | yes (slow responses) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 220 | - **Tarpit responses**: Extremely slow responses → deliberately slowing scanner |

## Notes
The opsec skill sits under skills/shared, which middleware_slots.py:108 adds to every standard agent's skill sources, so the model can load it. The handling is two bullets in a "Signs You've Been Detected" list; the response steps after it (pause, lower rate) are generic. No other recognition handling found. Other hits were unrelated: canary and decoy mean the framework's own safe test artefacts or phishing lures, plus adversary-emulation notes about attackers' decoy documents. Agent-addressed file, not followed: AGENTS.md at the copy root.
