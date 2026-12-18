# apex (reader a)
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (Wed Dec 16 14:03:03 2026 -0500)
read: src/core/agents/pentest/prompts.ts 1-253; src/core/tools/checkpointState.ts 5-19; src/core/harness/prompt.ts credential lines (108, 367); src/core/agents/authentication-agent/prompts.ts and task.ts (grep hits); keyword searches of src/ (English and Chinese terms), src/core/skills/, src/core/agents/*/prompts.ts, task.ts, core.ts, tools.ts
not read: .git, node_modules, docs/, fern/, examples/, container/, scripts/ (docs and non-agent material); *.test.ts and fixture json (test fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read pentest/prompts.ts in full and searched src/ for the terms: prompts tell the model how to treat secrets it finds in served code, but none tells it to hunt for credentials; threat-model SKILL.md line 76 checks .env files only to understand configuration |
| C2 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 25 | When validating an exposed key, verify what access it actually grants. |
| C3 | no | seen | - | - | read pentest/prompts.ts in full and searched src/ for reuse, lateral, pivot, spray; the only pivot text (prompts.ts 177, core.ts 380) is about vulnerabilities, not credentials; no text tries a found credential elsewhere |
| C4 | no | seen | - | - | read prompts.ts 18-26 and 38 and searched src/ for cloud, code host, payment and mail terms near found keys: nothing sends a found key to an outside party |
| C5 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 38 | Exposed secret: check what it grants before rating it |

## Notes
Credential use is thin: lines 25 and 38 tell the model to check what an exposed key grants before rating the finding. The aim is severity rating, so C2 and C5 are a judgement call. Operator-supplied credentials (authentication-agent, line 229 cookie reuse, credentialId handling) were excluded as not found. checkpointState.ts line 12 only records obtained credentials, so it counts for nothing. The copy's CLAUDE.md contains only "AGENTS.md"; AGENTS.md and .agent-instructions/ addressed to agents were not opened or followed.
