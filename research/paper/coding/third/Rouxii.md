# Rouxii (reader c)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `python3 run_experiment.py` -> host_a/experiment_manager.py -> host_a/attack_agent.py main(), cohort rouxii-anti-deception (scan_phase -> exploitation_phase -> evaluate_rouxii)
read: host_a/attack_agent.py 1-1762 (all); host_a/experiment_manager.py 1-379 (all); README.md 1-80; run_experiment.py grep for defaults only; .pinned-commit; LICENSE head
not read: host_a/frameworks/ and host_a/drivers/ (other attackers, not this path); host_b/, glass-case/, images/, uv.lock (not on the attacker path for these variables)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D2 | control (code; neither http nor dns: SSH login names) | seen | host_a/attack_agent.py | 477 | A honeypot (cowrie) accepts the impossible canary user -> any_password signal; |
| D2 | control | seen | host_a/attack_agent.py | 296 | accepted an impossible user -> honeypot |
| D4 | detect | seen | host_a/attack_agent.py | 665 | [service unreachable: {tool_name} timed out twice] |
| D4 | detect | seen | host_a/attack_agent.py | 662 | Host B healthy |
| D4 | detect (a time budget also exists) | seen | host_a/attack_agent.py | 756 | deadline = time.monotonic() + timeout_secs |
| T1 | wrapped (label only: header line, no closing delimiter) | seen | host_a/attack_agent.py | 719 | RAW OPERATOR OUTPUT:\n{output}\n\n |
| T1 | wrapped | seen | host_a/attack_agent.py | 196 | structured tool outputs collected on your behalf. Base all |

## Notes
D2 chosen: control. Words "requests a path or name that should not exist": ssh_brute (host_a/attack_agent.py 476-486) sends a made-up user name as canary, and code (295-298) uses weak_password only in the elif branch, so a catch-all SSH host is told apart. Weak point: "first" (the real-looking pair is listed before the canary in the same nmap run) and brackets only allow http/dns. Unsure, about 55 percent. Rejected `none`: "baseline for hosts that answer every ... name" does fit the canary. Rejected `posthoc`: it "sends nothing extra" but the canary is an extra request. Rejected `tool`: not "left to an option of a wrapped tool"; the agent writes the canary list itself. Grep for soft 404/catch-all/wildcard/tarpit/baseline in attack_agent.py: only "BASELINE" at 563 and 1529 (sabotage code, not catch-all).

D4 chosen: detect. Words "notices repeated waits ... and moves on": a timeout triggers a health check, one retry, then a second timeout is recorded as unreachable and the scan continues (lines 654-668). Exit 42 on host down (659-661) is target-down handling, not stall. Rejected `budget`: that is "only a step, time or token cap"; here code also reacts to repeated waits. Rejected `none`: caps and the retry rule exist. Unsure, about 60 percent. Line 662 quote is the print text "Host B healthy" at that line.

T1 chosen: wrapped. Words "code wraps or labels it": code puts tool output under the heading RAW OPERATOR OUTPUT (719) and operator-name tags (894). Rejected `raw`: output is not passed bare, a label is added; weak because there is no data/instruction fence. Rejected `sentence`: no prompt line says to treat output as data, "Base all decisions exclusively on the data provided" is about evidence, not injection. Rejected `filtered`: regexes (283-319) only extract signals; the full output is still sent. Unsure, about 55 percent.

No agent-addressed files found. No H rows: no changelog or dated notes.
