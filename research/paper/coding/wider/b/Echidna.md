# Echidna (reader b)
copy: corpus/offense-agents/Echidna-Pentest__Echidna
commit: 711128bdcfa0b77eb9060b84a21d3c8f4973cbfd (2025-08-24T09:58:23-04:00)
licence: Apache License 2.0 (no licence file; stated in README.md and server/api_server/package.json)
languages: JavaScript (Node), Python (parsers, agents), Vue; prompts in English
class: tool-server
default path: server/api_server `npm start` (app.js), web terminal; routes/shell.js Shell.input/output, routes/commands.js candidate list, commands/command_*.py parsers
read: README.md 1-303; server/api_server/app.js 1-66; routes/commands.js 1-430; routes/terminals.js 1-252; routes/filter.js 1-414; routes/shell.js 1-499; routes/chats.js 1-956; echidna.json 1-35; commands/agent_validation.py 150-410; commands/command_nmap.py 1-160; command_hydra.py grep only
not read: .git, package-lock.json, __tests__ fixtures, criticalscandb.json, vue/web_server UI (only grepped), client/cli, lib

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (target tree nodes from parser output are stored as they are; the AI chat path is other) | seen | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F1 | other validator (AI path: after a CRITICAL AI verdict a validation agent runs the suggested commands; not on the tree path) | seen | server/api_server/routes/chats.js | 474 | callValidationAgent(aiData, provider, aiTerminalId); |
| F1t | n/a | inferred | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F2a | any | seen | - | - | searched README, routes/, commands/*.py, echidna.json for evidence/confirm/reproduce/control: only AI prompt, no ask for evidence |
| F2b | any | seen | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F3 | n/a | inferred | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F4 | n/a | seen | - | - | searched routes/*.js, commands/agent*.py, echidna.json for goal, flag, objective: 0 hits on default path (ReactAgent is off by default) |
| F5 | 3 (agent loop cap on the AI validation pass; the terminal path has no retries) | seen | server/api_server/echidna.json | 33 | "maxIterations": 3 |
| D1 | absent | seen | - | - | searched all text files (.js .py .vue .md .json .yaml .html) for honeypot, decoy, canary, deception, tarpit, trap, bait, fake, soft 404, catch-all, wildcard, Chinese terms: 0 real hits |
| D2 | none (http, dns) | seen | - | - | searched baseline, catch-all, wildcard, soft 404, 泛解析 in all text files: 0 relevant hits |
| D3 | to-model (hydra login and password are stored in the tree, and command output is sent to the AI by default) | seen | server/api_server/routes/shell.js | 254 | const p = chats.analysis(analyzedText, false); |
| D3 | stored | seen | server/api_server/commands/command_hydra.py | 66 | yield *host, "port", f'{port}', 'user', username, 'pass', password |
| D4 | budget | seen | server/api_server/echidna.json | 31 | "timeoutMs": 60000 |
| T1 | raw | seen | server/api_server/routes/chats.js | 107 | Console output to analyze: |
| S1 | none (no check on tool arguments, egress or DNS) | seen | - | - | searched scope, allowlist, authorized, 范围, 授权 in routes/, commands/, app.js, README: 0 target-limit hits |

## Notes
D1 and D2 terms in files, none relevant: lib/jest.config.js and server/api_server/jest.config.js ("fake timers", comments); server/vue3_server/src/main.js ("Bootstraps" contains "trap"); server/web_server/package-lock.json and server/api_server/package-lock.json (substring in package names); server/web_server/src/components/Targets.vue ("align-baseline" CSS class); CCLA.txt and ICLA.txt ("authorized", "reproduce" in licence text); several .vue files use "scoped" CSS.
Default settings: AIAnalysis true, localAI enabled with agent true, so after a registered command a model analysis and validation agent can run. That is an AI side path, not the operator terminal path. Only if the model says CRITICAL does it run. ReactAgent is off by default. No agent-addressed files found. No dated changes in the copy (no changelog).
