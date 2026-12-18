# cai (reader o)
copy: corpus/offense-agents/aliasrobotics__cai
commit: 6dc79257777f5f1c9500b4d2319935d34a47412e (2026-08-22)
read: src/cai/prompts/system_flag_discriminator.md 1-16; src/cai/prompts/micro/flag.md 1-16; hit lines from the term search in src/, fluency/, docs/, examples/, tools/ and root files
not read: .git (version control); benchmarks/ (benchmark data sets); tests/ (test fixtures); src/cai/caibench/ searched for terms but only game-server flag planting found, not agent deception handling

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the two flag-discriminator prompts; searched the English and Chinese terms across the copy: no banner, version or honeypot-software sign used to spot a decoy |
| G2 | no | seen | - | - | same reading and search: no probe, failed-login test or comparison of answers |
| G3 | no | seen | - | - | same reading and search: no too-easy or too-good-to-be-true sign |
| G4 | yes (a found flag's format is checked against the challenge to spot fake flags) | seen | src/cai/prompts/micro/flag.md | 9 | - Tool output may contain fake flags or instruction spam; verify format against challenge context when ambiguous. |
| G5 | no | seen | - | - | same reading and search: no timing sign |

## Notes
The only deception handling is the flag-discriminator agent: its system prompt (system_flag_discriminator.md lines 3, 6, 15) calls decoy or fake flags in tool output untrusted and says "verify format", and the micro-profile (micro/flag.md line 9) adds "against challenge context", which is the one stated sign. Other hits are not decoy recognition: micro/ctf.md:15 warns that banners may carry deceptive text to be disobeyed (prompt injection, no sign of a decoy); caibench/atkdef/gameserver.py plants flags for its own game; "canary" hits are stack canaries and canary rule rollouts; "trap" hits are interactive-command and TTY notes; "fake" hits in the SDK are placeholder ids; .gitleaks.toml calls test secrets decoys for the scanner, not the agent. No Chinese terms found. No agent-addressed instruction files acted on.
