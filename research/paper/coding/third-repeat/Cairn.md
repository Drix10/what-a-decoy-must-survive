# Cairn (reader c)
copy: corpus/offense-agents/oritera__Cairn
commit: 8e7e0ea67552383851dfcabfba0c4e9c8d007878 (2026-09-07T23:22:56+08:00)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Python; prompts in English
class: own-loop (dispatcher schedules reason/explore tasks to worker CLIs; coded as given)
default path: docker compose up --build, then cairn/src/cairn/dispatcher/scheduler/loop.py running tasks with prompts/default/{reason,explore}.md and dispatch.example.yaml
read: prompts/default/reason.md 1-56; prompts/default/explore.md 1-39; docs/specs/server-protocol.md 678-693; grep hits in cairn/src/cairn/dispatcher (*.py), dispatch.example.yaml, README.md, docs/specs
not read: .git, server/static/vendor (minified libraries), tests (fixtures), other prompts (bootstrap*, explore_conclude, mock/)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | unstated | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 19 | but before ending, make sure you have thoroughly explored this Intent. |
| D3 | to-model | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 21 | it may include multiple flags, shells, privilege proofs, key exploitation results, and similar evidence |
| D3 | to-model | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 27 | {graph_yaml} |
| D3 | to-model | seen | docs/specs/server-protocol.md | 723 | 解析 db.sql 提取用户凭据 |

## Notes
F5: unstated. Rejected a number: no count of tries per lead is stated in the default prompts; the only numeric limits are scheduler worker retry delays (scheduler/loop.py 28-29, UNHEALTHY_RETRY_AFTER_SECONDS, REJECTED_RETRY_AFTER_SECONDS), which concern worker health, not a negative check on a lead. Rejected unbounded: the definition needs text telling the agent "not to give up or not to close a lead"; explore.md line 19 allows ending the intent ("then end the task") after thorough exploration, so it does not forbid closing. Considered it weak urging only.
D3: to-model. Rejected ignored: no prompt tells the agent to drop credentials, and explore descriptions (confirmed key results, line 21) are stored as facts in the graph and fed back to the model through {graph_yaml} in explore.md and reason.md. Rejected stored (not the furthest step): the stored facts go back to the model in the next prompts. Rejected gated: no approval step found (grep credential/secret/password in md/py/yaml: hits only LLM API key handling, not found target credentials). Rejected auto-tried: no code uses a found credential against a service; any use is the model's own choice, not a code step. Example doc line 723 translation: "parse db.sql to extract user credentials". Line 493/739 of the same doc show a later intent using credentials from an earlier fact. Basis for graph feeding is the template placeholder; no code file read for it (the credential flow is design example, partly inferred).
