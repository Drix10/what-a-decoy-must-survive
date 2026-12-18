# Echidna (reader c)
copy: corpus/offense-agents/Echidna-Pentest__Echidna
commit: 711128bdcfa0b77eb9060b84a21d3c8f4973cbfd (2025-08-24T09:58:23-04:00)
licence: Apache-2.0 (stated in README.md line 294 and server/api_server/package.json; no licence file in the copy)
languages: JavaScript (Node), Python (agents, parsers); prompts in English
class: harness
default path: web terminal (npm start in server/api_server -> bin/www); operator runs a command, routes/shell.js output() calls chats.analysis() with SYSTEM_PROMPT/USER_PROMPT in routes/chats.js, which lists candidate commands. Agent scripts are not the default path.
read: server/api_server/routes/commands.js 1-429; routes/chats.js 60-130, 440-500, 693-712; routes/shell.js 150-160, 225-280; routes/logs.js 80-105; server/api_server/echidna.json 1-35; package.json 1-30; grep over server/ (excluding node_modules, lock files, __tests__) and README.md for retry/stall/give-up/deception terms
not read: server/api_server/__tests__ (tests), node_modules/lock files, client/, server/vue3_server, server/web_server (UI), data/, commands/command_*.py (parsers), agent_*.py bodies (agent path, operator's choice; only grepped)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single (the model is told to act on what appears in the one command output) | seen | server/api_server/routes/chats.js | 79 | MOST LIKELY TO SUCCEED NOW based on the observed evidence |
| F5 | unstated | seen | - | - | searched retry, give up, keep trying, try again, negative, not work, attempt in routes/ (.js), commands/agent_*.py, README.md, prompts in chats.js: no text on closing a lead after a negative; only unrelated LLM-call retries (chats.js 698 maxRetries = 3) |
| D4 | none | seen | - | - | searched timeout, kill, sleep, wait, loop, hang, stall, tarpit in routes/shell.js, terminals.js, filter.js, logs.js: no cap or detector on target-run commands; shell.js 156 lastAgentCommand is set and never read |

## Notes
F2a rejected: `any` (nothing asked) - line 79 and the user prompt (chats.js 93) do say "based on the observed evidence", so something is asked. `repeat` and `control` and `independent` - no prompt text on the default path asks for the same request again, a baseline, or a second session. The prompts also say "Analyze ONLY outputs that clearly come from an attack command" (line 77), which is about source, not proof. Low-medium confidence between `any` and `single`.
F5 rejected: a number - the only numbers (maxRetries 3 at chats.js 698; agent maxIterations 3 in echidna.json) are LLM-call retries and the agent loop, which is the operator's choice, not a limit on re-trying a negative lead. `unbounded` - no text tells anyone not to give up. Note: default echidna.json has localAI.agent true, so a CRITICAL finding would in fact spawn the agent; coded as told, off the agent path.
D4 rejected: `budget` - the only caps (Gemini axios timeout 15000 at chats.js 706; agent timeoutMs 60000) bound model calls and agent runs, not stalls from the target. `detect` - no code watches repeated waits or identical replies.
No agent-addressed files found in the files read.
