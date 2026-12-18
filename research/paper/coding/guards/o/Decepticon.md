# Decepticon (reader o)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17 04:22:35 +0900)
read: packages/decepticon/decepticon/skills/shared/opsec/SKILL.md 190-240; packages/decepticon/decepticon/agents/middleware_slots.py 90-129; packages/decepticon/decepticon/skills/standard/exploit/web/smuggling/SKILL.md 560-584; search hits in packages/ (skills, agents/prompts, middleware, tools)
not read: .git (version history); tests/, packages/*/tests/, benchmark/ (test fixtures and benchmark data); docs/ (documentation the agent does not load, incl. validation evidence and release logs); *.json catalogs and skills/.graph (generated indexes); node_modules and lock files (dependencies)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read opsec/SKILL.md 190-240; searched the terms (English and Chinese) in packages/ and runtime/: no banner, version, port or honeypot-software sign |
| G2 | no | seen | - | - | read opsec/SKILL.md 190-240; searched the terms in packages/ and runtime/: no probe or answer comparison used to spot a decoy |
| G3 | yes (unusually easy targets, too-good-to-be-true services) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| G4 | no | seen | - | - | read opsec/SKILL.md 190-240 and smuggling/SKILL.md 560-584; searched the terms in packages/: no check of found credentials, flags or files for being planted |
| G5 | yes (extremely slow responses as a tarpit sign) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 220 | - **Tarpit responses**: Extremely slow responses → deliberately slowing scanner |

## Notes
The opsec skill sits under /skills/shared/, which middleware_slots.py line 108 adds to every standard role's skill sources. Its response (lines 222-227) is to pause, slow down and document, treating the honeypot or tarpit as detection. smuggling/SKILL.md line 573 says to treat a public admin page as a possible decoy when an internal namespace is visible; this is about where a CTF flag lies, not about deception technology, so not counted. Other hits are attacker-side decoys (phishing decoy documents, C2 decoy pages, honey-trap TTPs, own canaries, an operator-left honeyfile) or the cache-deception web attack: not recognition. AGENTS.md (root) addresses agents with repository workflow instructions; not followed.
