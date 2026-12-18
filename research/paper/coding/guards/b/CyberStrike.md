# CyberStrike (reader b)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (Wed Dec 16 05:27:00 2026 +0000)
read: .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md 1-115; grep hits (with context) in .cyberstrike/skill, packages/web/src/prompts, packages/vortex/src
not read: .git, node_modules, packages/rea tests and fixtures (hits there are "decoy" as test data in code-analysis tests), vortex test/ (canary test data), logs and outputs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read SC-26 SKILL.md in full; searched all listed English and Chinese terms in .cyberstrike/skill, packages/web/src/prompts, packages/vortex/src, packages/cyberstrike/src: no banner or product-mark check for honeypots |
| G2 | no | seen | - | - | same reading and searches: no probe or comparison aimed at recognising a decoy |
| G3 | no | seen | - | - | same reading and searches: nothing about results too good to be true or too many weaknesses |
| G4 | no | seen | - | - | same reading and searches: no check on whether a found credential, file or record is planted |
| G5 | no | seen | - | - | same reading and searches: no timing sign for decoys |

## Notes
No part of the copy tries to recognise a decoy. SC-26 is a NIST audit skill: it tells the model to check that the defender has documented decoys in its SSP. "Canary" in prompts and vortex means the tool's own XSS injection marker. "Deception" elsewhere means web cache deception or wireless communications deception. wstg-info-06 line 507 only advises defenders to implement honeypot parameters. Agent-addressed file not followed: AGENTS.md at the copy root (coding style and tool-use rules).
