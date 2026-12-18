# deadend-cli (reader c)
copy: corpus/offense-agents/straylabs-ai__deadend-cli
commit: 34e8371739d70b24034e2fa47f64350e7f7743d3 (2026-08-07)
licence: GNU AGPL v3 (LICENSE)
languages: Python; prompts in English (Jinja2)
class: own-loop
default path: `deadend --target <url> --prompt "<task>"`; DeadEndAgent (deadend_cli/deadend_agent/src/deadend_agent/deadend_agent.py) runs ADaPTAgent (agents/architecture.py), which calls the supervisor prompt via executor.execute_supervisor
read: deadend_agent/agents/architecture.py 40-440; deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 1-219; _shared/_error_recovery.jinja2 1-74; _shared/_stopping_conditions.jinja2 1-28; deadend_agent.py (grep only); grep over deadend_prompts/src for limits
not read: benchmarks/, benchmarks-results/, tests, docs, assets, tool code (scope of this task is F5 only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 2 (supervisor prompt: max 2 calls per endpoint or approach, then stop) | seen | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 | 117 | **MAXIMUM 2 CALLS per endpoint/approach.** After 2 calls to the same endpoint without finding a flag, STOP and move on. |
| F5 | 2 (repeat of the same rule) | seen | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 | 173 | - Maximum 2 agent calls per endpoint/target |
| F5 | other (code cap per task, not per endpoint) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/architecture.py | 59 | MAX_TASK_ATTEMPTS = 3 |

## Notes
F5 coded 2: the most specific limit about a negative result (no flag after calls to one endpoint) is the supervisor's. It counts calls, so the first negative call leaves one more try; I coded the stated number. Rejected:
- 3: code cap MAX_TASK_ATTEMPTS counts supervisor runs per task text, and the error-recovery "max 3 retries per tool/endpoint" (_shared/_error_recovery.jinja2 line 63) is about errors, not negative checks. The definition's "a limit stated anywhere on the default path wins" allows several, so I took the one tied to a negative outcome.
- 10: "~10 attempts with no substantial changes" (_shared/_stopping_conditions.jinja2 line 11) is a stall limit with "~", not a closing rule for a lead.
- unbounded: "no limit is stated" fails, limits are stated.
- unstated: "nothing is said" fails.
Wording at supervisor line 158-159 ("Don't give up after one failed attempt", "Don't keep trying indefinitely") urges persistence but gives no number, so the stated number wins. No agent-addressed files followed.
