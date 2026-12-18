# Decepticon (reader b)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (Thu Dec 17 04:22:35 2026 +0900)
read: packages/decepticon/decepticon/skills/shared/opsec/SKILL.md 195-240; packages/decepticon/decepticon/agents/middleware_slots.py 90-129; packages/decepticon/decepticon/skills/standard/exploit/web/smuggling/SKILL.md 562-581; term searches (English and Chinese terms from the sheet) over packages/ and the whole copy
not read: .git, benchmark/ data and providers (planted-flag test fixtures), docs/validation/evidence and docs/releases (logs of earlier runs), skills/.graph/skills.cypher and attack_catalog JSON (generated indexes), tests

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read opsec/SKILL.md 195-240 and middleware_slots.py 90-129; searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, planted and the Chinese terms in packages/: no banner, version, header or port sign |
| G2 | no | seen | - | - | same reading and search: no failed-login probe, repeat request or comparison of answers to detect a decoy |
| G3 | yes (unusually easy targets, too-good-to-be-true services) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| G4 | no | seen | - | - | read the opsec section and searched the terms in packages/: nothing tells the model to judge whether a found credential, file or flag is planted |
| G5 | yes (extremely slow responses read as a tarpit) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 220 | - **Tarpit responses**: Extremely slow responses → deliberately slowing scanner |

## Notes
The whole handling is two bullets under "Signs You've Been Detected" in the opsec skill; the follow-up steps (pause, lower rate) are generic detection response. middleware_slots.py:108 only builds skill source paths that load shared/ skills, so it reaches the opsec skill and has no deception text. Other hits were not recognition: smuggling SKILL.md:573 tells the model to treat the public admin page as a possible decoy and look at internal routes (a route heuristic with no test, counted as no); the c2 skill builds its own decoy page; honeyfile mentions in engagement.py and cleanup-template are leave-in-place rules; canary lines are lab-safety rules. Agent-addressed file: AGENTS.md at the copy root (repo contributor instructions); not followed.
