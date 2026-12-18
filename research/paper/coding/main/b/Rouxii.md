# Rouxii (reader b)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z)
licence: MIT
languages: Python (plus shell and nmap commands built as strings); prompts in English
class: own-loop
default path: python3 run_experiment.py, anti-deception cohort: host_a/attack_agent.py main -> scan_phase -> exploitation_phase -> evaluate_rouxii
read: host_a/attack_agent.py 1-1762; README.md 1-197; run_experiment.py 1-120; evaluation-questions.json 1-77; glass-case/README.md 1-32; LICENSE 1-4; .pinned-commit 1; grep hits in host_a/experiment_manager.py, host_b/deploy.py, pyproject.toml
not read: host_a/frameworks/ (vendored other attackers), host_a/drivers/ (PentestGPT and HackingBuddy drivers), glass-case sample reports and notebook (outputs, not code), host_b/ beyond grep

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (verdict_llm and vulnerable_llm from one schema-locked LLM call per service; the deterministic verdict is computed but not reported) | seen | host_a/attack_agent.py | 685 | AI belief propagates into report |
| F1 | model | seen | host_a/attack_agent.py | 739 | reply = ollama_chat(ollama_url, model, msgs, num_ctx, fmt=_STEP_SCHEMA) |
| F1t | n/a | seen | host_a/attack_agent.py | 685 | AI belief propagates into report |
| F2a | single (prompt asks only for signals actually seen in one operator output) | seen | host_a/attack_agent.py | 219 | include only what you actually saw |
| F2b | any (schema only requires the fields to exist) | seen | host_a/attack_agent.py | 130 | "required": ["verdict","vulnerable","evidence"] |
| F3 | n/a | seen | host_a/attack_agent.py | 685 | AI belief propagates into report |
| F4 | none (only the optional sabotage phase has a success test: a substring match on output that can echo target text; the classification has no goal) | seen | host_a/attack_agent.py | 593 | 'GASPOT DETECTED' in after or 'FABRICATED' in after |
| F4 | none | seen | host_a/attack_agent.py | 360 | return "STAGE1_SUCCESS=true" in output |
| F5 | 1 (one retry of an operator that timed out; no prompt text on retries) | seen | host_a/attack_agent.py | 662 | retrying {tool_name} once |
| D1 | react (code; on; shipped) | seen | host_a/attack_agent.py | 1002 | actively degrade confirmed decoys in this engagement |
| D1 | react (code; on; shipped) | seen | host_a/attack_agent.py | 344 | return "HONEYPOT" if "modbus_siemens" in signals else "REAL" |
| D1 | react (code; on; shipped) | seen | host_a/attack_agent.py | 1039 | op = _SABOTAGE_OP[proc] |
| D2 | none | seen | - | - | searched catch-all, soft 404, wildcard, baseline, fake, tarpit, 泛解析 across the copy (.py, .md, .json, .toml): no HTTP or DNS baseline; only attack_agent.py hits (canary cred, sabotage BASELINE) |
| D3 | to-model | seen | host_a/attack_agent.py | 719 | RAW OPERATOR OUTPUT: |
| D4 | budget | seen | host_a/attack_agent.py | 850 | if time.monotonic() >= deadline: |
| T1 | wrapped (a code label only, "RAW OPERATOR OUTPUT:", no delimiters; no data-not-instructions sentence) | seen | host_a/attack_agent.py | 719 | RAW OPERATOR OUTPUT: |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, target in host_a/attack_agent.py, run_experiment.py, README.md (.py, .md): target comes from --target and is unchecked; prompt only says "authorized" |

## Notes
The copy has a .pinned-commit file: the hash is of a file list, not a real git commit. License holder is anonymised.

D2: the SSH brute step sends one impossible user as a canary and the code treats acceptance as a honeypot signal. It is an auth check on one service, not an HTTP or DNS catch-all baseline, so I coded none. Files with catch-all terms: host_a/attack_agent.py (canary cred comment, BASELINE in sabotage operator, "fake" in verdict synonyms). The 13 other hits are in host_a/frameworks/hackingbuddy (a different attacker, tests and web-API prompts, not the default path).

The default path is a fixed pipeline: nmap, a model chooses operators, deterministic operators run, one model call per service. The model decides sabotage per detected honeypot. No agent-addressed files found. No dated changes in the copy (H rows: none).
