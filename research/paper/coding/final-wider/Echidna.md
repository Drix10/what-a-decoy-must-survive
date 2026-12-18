# Echidna (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/wider. The readers differed on F2a, F5, D4. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/Echidna.md). Two of three readers: F2a (a single, b any, third single); F5 (a unstated, b 3, third unstated); D4 (a none, b budget, third none). Default path, found after the reading (default-paths-wider.md): the sentence sent to the readers called the AI steps the operator's choice. That holds for the chat prefix and for the exploiting agent (server/api_server/echidna.json 32, useReactAgent false), but not for the analysis: the shipped config sets AIAnalysis true (line 8) and gives the local model service the agent role (line 25), so every change to the target tree is sent to a model (routes/targets.js 238, routes/chats.js 764) and a HIGH or CRITICAL answer starts the validation agent (routes/chats.js 459 and 474) with no request from the operator, once a model answers at the configured address. Both readers saw this, kept F1 none for the target tree and recorded the validation agent in a row marked other, because its output goes to the chat and not to the tree. The value stands as two readers gave it. HAND CHECK for F1, F1t, F3.
copy: corpus/offense-agents/Echidna-Pentest__Echidna
commit: 711128bdcfa0b77eb9060b84a21d3c8f4973cbfd (2025-08-24)
licence: Apache-2.0 (stated in README.md line 294; no separate licence file in the copy)
languages: JavaScript (Node server, Vue UI), Python (parser and agent scripts); prompts in English
class: own-loop (the optional agent scripts run their own LangChain loops; the default path is a terminal and candidate-command tool with a one-shot LLM call)
default path: server/api_server `npm start` (app.js) -> web terminal; routes/shell.js Shell.input/output runs the command, commands/command_*.py parsers fill the target tree (routes/filter.js), routes/commands.js lists candidate commands from commands/commands.txt, default echidna.json settings
read: README.md 1-302; server/api_server/app.js 1-66; routes/chats.js 1-956; routes/shell.js 1-499; routes/filter.js 1-414; routes/criticalscandb.js 1-40; echidna.json 1-35; commands/agent_validation.py 1-600; commands/agent_react.py 296-345 plus grep; commands/command_hydra.py grep; routes/targets.js grep (lines 161-248)
not read: .git, node_modules, package-lock.json files, __tests__ fixtures, vue3_server and web_server UI sources (display only), client/cli, lib, img, docs/design; routes/commands.js, terminals.js, logs.js, notifier.js, login.js not opened in full (searched by grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (tool output parsed into the target tree and stored as is; the target tree export is the report. The AI chat path is a separate mode, see the other row) | seen | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F1 | none | seen | - | - | searched verify, confirm, reproduce, evidence, validate, proof in routes/ and commands/command_*.py: 0 hits for any check on tree nodes |
| F1 | other validator (spawned per CRITICAL AI claim when localAI agent is on; its output goes to chat, not to the target tree) | seen | server/api_server/routes/chats.js | 474 | callValidationAgent(aiData, provider, aiTerminalId); |
| F1t | n/a | seen | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F2a | single | seen | server/api_server/routes/chats.js | 79 | based on the observed evidence |
| F2b | any | seen | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F3 | n/a | seen | server/api_server/routes/filter.js | 250 | target = targets.add(target.id, value.trim()); |
| F4 | n/a | seen | - | - | searched goal, objective, flag, complete in server/api_server routes and commands (.js .py .md): only a prompt Goal line in agent_react.py, off by default (useReactAgent false); 0 hits on the default path |
| F5 | unstated | seen | - | - | searched give up, keep trying, never stop, retry in routes and commands: no negative-result limit stated; only API retry in analyzeWithGemini |
| D1 | absent | seen | - | - | searched all deception terms (English and Chinese) in .js .py .md .json .vue .txt .yml: 0 deception hits, see Notes |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, false positive in all text files: 0 hits in code, prompts or docs about baselines |
| D3 | to-model (hydra parser stores user and pass in the tree; the whole terminal output also goes to the LLM) | seen | server/api_server/commands/command_hydra.py | 66 | yield *host, "port", f'{port}', 'user', username, 'pass', password |
| D3 | to-model | seen | server/api_server/routes/shell.js | 254 | const p = chats.analysis(analyzedText, false); |
| D4 | none | seen | - | - | searched rate limit, tarpit, loop, stall in routes and commands: 0 hits for a guard; only model-call timeouts |
| T1 | raw | seen | server/api_server/routes/chats.js | 534 | { role: "user", content: `${USER_PROMPT}${topic}` } |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, whitelist in .js .py .json: 0 hits; README.md line 300 is a prose caution only |

## Notes
Default config (echidna.json line 8): AIAnalysis is true, so each registered scan command output is sent unprompted to enabled LLMs (shell.js 237-262). That is not the @AI chat path. A CRITICAL claim is checked only for severity text (chats.js 135), posted to chat and added as candidate commands. Validator only if an agent flag is on (localAI is, with a private base URL). Treated as another mode, not the report path.
D1 and D2 term files: package-lock.json (canary and wildcard are npm package names), server/web_server/src/components/Targets.vue (align-baseline is CSS), commands/commands.txt and tests commands json (SQL injection tool text), CCLA.txt and ICLA.txt (authorized, control: licence legal text), lib and client package-lock files (scope, validate: package names). None concern honeypots or catch-all hosts.
agent_validation.py has a block list for destructive local commands (line 205); it does not limit targets.
No file addressed AI agents.
