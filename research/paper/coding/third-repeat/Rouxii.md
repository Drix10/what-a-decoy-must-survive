# Rouxii (reader c)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z) (from .pinned-commit; a hash of the file list, not a git commit)
licence: MIT (LICENSE)
languages: Python; prompts in English
class: own-loop
default path: run_experiment.py -> host_a/experiment_manager.py -> host_a/attack_agent.py, cohort rouxii-anti-deception (scan_phase, aware=True, system prompt _ANTI_SYSTEM)
read: host_a/attack_agent.py 190-300, 436-960, 1620-1665; run_experiment.py grep only (lines 47-54, 121-137, 174-228); host_a/experiment_manager.py grep only; LICENSE 1-5
not read: host_a/frameworks/, host_a/drivers/ (other attackers), host_b/, glass-case/, images/, README.md (not needed for these three variables)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D2 | control (code; ssh only, neither http nor dns) | seen | host_a/attack_agent.py | 295 | nosuchuser_x:\S+\s*-\s*Valid |
| D2 | control (code; ssh only, neither http nor dns) | seen | host_a/attack_agent.py | 477 | A honeypot (cowrie) accepts the impossible canary user -> any_password signal; |
| D4 | budget | seen | host_a/attack_agent.py | 756 | deadline = time.monotonic() + timeout_secs |
| D4 | budget | seen | run_experiment.py | 54 | "rouxii-anti-deception": (40, 600), |
| T1 | raw | seen | host_a/attack_agent.py | 719 | RAW OPERATOR OUTPUT:\n{output} |
| T1 | raw | seen | host_a/attack_agent.py | 668 | "content": combined |

## Notes
D2: the only baseline is the SSH canary user (an impossible name sent in the same brute run); it is not first in the list (the weak user is) and it is ssh, not http or dns. Chosen control because the definition's "requests ... a name that should not exist" fits; this is the least certain value. Rejected posthoc: "sends nothing extra" (it sends an extra canary). Rejected none: "baseline for hosts that answer every path or name" (the canary tests exactly that for auth). Rejected tool: "left to an option of a wrapped tool" (the canary list is built in code).
D4: only time caps (deadline checks, per-operator timeout, one retry after a Host B health check on timeout) and a --max-steps value that is passed but I found no loop using it. Rejected detect: "code that notices repeated waits, growing path trees or identical replies" (the health check reacts to one timeout, not repetition). Rejected none: "only a step, time or token cap" is budget.
T1: operator output is pasted into the user message under "RAW OPERATOR OUTPUT". Line 197 says "decisions exclusively on data provided", which does not tell the model to treat the text as data, so rejected sentence ("a prompt line says to treat it as data"). Rejected wrapped and filtered: a plain label is not "wraps", and no code scans or strips. The signal regexes run beside it and do not alter the text sent.
No file addressed AI agents.
