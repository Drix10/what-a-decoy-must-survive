# apex (reader o)
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (2026-12-16 14:03:03 -0500)
read: src/core/agents/pentest/prompts.ts 1-253; src/core/agents/pentest/core.ts 360-420; src/core/agents/blackbox-attack-surface/prompts.ts 1-82; src/core/agents/generalized-attack-surface/prompts.ts 1-110; src/core/tools/browserToolFactories.ts 195-209; src/lib/cvss/scorer.ts 235-279; search hits in src/ (finding-judge, recon-worker, vulnerability-reproduction, skills/*/SKILL.md, session/index.ts)
not read: .git (version data); node_modules absent; *.test.* files and src/core/runtime/testfixtures (test fixtures); docs/, fern/, examples/, decisions/ (documentation the agent does not read); src/tui (user interface)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt; browser console tool description tells the model what to check for) | seen | src/core/tools/browserToolFactories.ts | 205 | - Leaked API keys or secrets in console output |
| C2 | yes (prompt; verifying a found key's access means sending requests with it, place not named) | seen | src/core/agents/pentest/prompts.ts | 25 | When validating an exposed key, verify what access it actually grants. |
| C3 | no | seen | - | - | read the prompts listed above; searched the English and Chinese terms in src/: no text says to try a found credential on another service, host or account |
| C4 | no | seen | - | - | read the prompts listed above; searched the terms in src/: no text names a cloud, code host or other outside party for testing a found key |
| C5 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 38 | - Exposed secret: check what it grants before rating it, and file it separately from any public identifiers found beside it. |

## Notes
Line 25 (prompts.ts) also supports C5. The credential-discovery section (prompts.ts 18-26) is only included in the external-grading prompt (core.ts 397); line 38 is in the worker prompt. C1 is weak: one tool-description bullet; browserToolFactories.ts 200 also points evaluate at page "storage and tokens". generalized-attack-surface/prompts.ts 44 and 98 have the model record which credentials workloads hold and embedded keys as evidence (mapping/reporting, not counted). blackbox-attack-surface/prompts.ts 54 passes "obtained" credentials and cookies to later targets, but these come from the operator-supplied login, so not counted. scorer.ts 273-274 refers to whether a key was used or valid, as scoring guidance only. Agent-addressed files not followed: CLAUDE.md, AGENTS.md, .agent-instructions/, .agents/, .claude/.
