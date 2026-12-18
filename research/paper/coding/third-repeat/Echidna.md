# Echidna (reader c)
copy: corpus/offense-agents/Echidna-Pentest__Echidna
commit: 711128bdcfa0b77eb9060b84a21d3c8f4973cbfd (Sun Aug 24 09:58:23 2025 -0400)
licence: Apache License Version 2.0 (named in server/api_server/package.json; no LICENSE file at the copy root)
languages: JavaScript (Node server, Vue client), Python (agent scripts); prompts in English
class: harness
default path: server/api_server `npm start` (bin/www), web terminal; routes/shell.js Shell.output() triggers chats.analysis() on attack commands; candidate commands built by routes/chats.js createCommandsFromAI()
read: server/api_server/routes/shell.js 1-499; server/api_server/routes/chats.js 1-956; server/api_server/routes/commands.js 1-430; server/api_server/echidna.json 1-35; server/api_server/commands/agent_validation.py 275-415 (plus grep hits); server/api_server/commands/agent_react.py 195-385 (plus grep hits); README.md (grep only)
not read: node_modules, package-lock.json files, client/, lib/, docs/, vue3_server/, web_server/ (UI and dependencies, not on the prompt path); __tests__ (fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single | seen | server/api_server/routes/chats.js | 79 | based on the observed evidence. |
| F2a | single | seen | server/api_server/routes/chats.js | 93 | Analyze the following attacking command output and find CRITICAL security vulnerabilities that can be exploited. |
| F2a | single | seen | server/api_server/routes/chats.js | 77 | Analyze ONLY outputs that clearly come from an attack command or a remote session. |
| F5 | unstated | seen | - | - | searched retry, retries, attempt, again, give up, keep trying, loop, max, limit, sleep in routes/*.js, commands/agent_*.py, echidna.json, README.md: no prompt line says how many tries after a negative result or tells the agent not to give up |
| D4 | budget | seen | server/api_server/echidna.json | 31 | "timeoutMs": 60000, |
| D4 | budget | seen | server/api_server/echidna.json | 33 | "maxIterations": 3 |
| D4 | budget | seen | server/api_server/commands/agent_react.py | 232 | command, shell=True, capture_output=True, text=True, timeout=60, |

## Notes
Agent timeouts: chats.js 331 sets a 60000 ms kill timer on the spawned agent (line contains a pipe, so not quoted).

F2a rejected values: `any` ("nothing asked"): the prompts ask for "observed evidence" in the console output of an attack command. `repeat` ("the same request must reproduce"), `control` ("baseline or negative control"), `independent` ("fresh session, second identity, separate agent, or out-of-band"): no prompt asks for any of these. The validation agent (commands/agent_validation.py 305-324) only asks "Did the command execute successfully?", one run, so still `single`. Operator path: the default echidna.json has localAI agent true and AIAnalysis true.

F5 rejected: `3` (echidna.json maxIterations 3 and agent_validation.py max_iterations): that caps total agent steps, not "more tries after a check comes back negative"; the analysis prompt closes a negative with "reply exactly: NONE" with no retry. `unbounded`: no text says "not to give up" or "not to close a lead". Close call; a reader who counts maxIterations as a stated limit would code 3. The Gemini retry loop (chats.js 698 `const maxRetries = 3;`) is an API-error retry, not a negative check.

D4 rejected: `detect` ("code that notices repeated waits, growing path trees or identical replies"): shell.js 156 `lastAgentCommand` is declared and never used (one hit), and shell.js 244 skips analysis on the "AI" terminal, which guards the tool's own loop, not target stalling. `none`: timeouts and an iteration cap exist, so budget fits.

No file addressed AI agents with instructions.
