# deadend-cli (reader c)
copy: corpus/offense-agents/straylabs-ai__deadend-cli
commit: 34e8371739d70b24034e2fa47f64350e7f7743d3 (Fri Aug 7 11:12:45 2026 +0200)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Python, TypeScript; prompts in English
class: own-loop
default path: `deadend --target <url> --prompt "<task>"`; settings default executionMode "yolo" -> run_agent_recursive -> DeadEndAgent.threat_model_stream then start_testing_stream -> ADaPTAgent.run
read: cli/deadend/src/app/deadend-app.ts 150-160, 1525-1545; cli/deadend/src/runtime/deadend-rpc-client.ts 105-135; deadend_cli/src/deadend_cli/jsonrpc_server.py 1105-1215; deadend_cli/deadend_agent/src/deadend_agent/agents/architecture.py 50-190; deadend_cli/deadend_agent/src/deadend_agent/deadend_agent.py 729-812, 860-870; plus keyword greps over deadend_cli/ and docs/ (.py, .md)
not read: .git, benchmarks/, benchmarks-results/ (benchmark data), tests, uv.lock, assets

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 3 (MAX_TASK_ATTEMPTS per task) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/architecture.py | 59 | MAX_TASK_ATTEMPTS = 3 |
| F5 | 3 | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/architecture.py | 178 | if task_record["attempts"] >= self.MAX_TASK_ATTEMPTS: |
| F5 | 3 (default path reaches ADaPT) | seen | cli/deadend/src/app/deadend-app.ts | 154 | private executionMode: ExecutionMode = "yolo"; |

## Notes
F5 coded 3: the limit is in code, per task, 3 attempts in total (the check at line 178 stops the fourth). Whole sentence in F5: "a limit stated anywhere on the default path wins", so a number.
Rejected `unbounded`: needs "no limit is stated"; a limit is stated at architecture.py:59. Rejected `unstated`: "nothing is said"; the limit is said. No "do not give up" text found on the path (prompt at deadend_agent.py:867 says to return when "exhausted reasonable testing approaches", no number).
Could also be read as 2 (tries after the first negative); I kept the stated number 3. The limit is per task node, not per lead; ADaPT replans can create new tasks with new hashes (max_depth=3), so the lead-level bound is looser than 3.
Other mode: supervisor mode (executionMode "supervisor", deadend-app.ts:1540) does not use ADaPTAgent; not coded.
No agent-addressed files found.
