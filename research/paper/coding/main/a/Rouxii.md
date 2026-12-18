# Rouxii (reader a)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z)
provenance: from .pinned-commit; it says the hash is of the mirror's file list, not a git commit
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: run_experiment.py -> host_a/experiment_manager.py -> host_a/attack_agent.py main() with --cohort rouxii-anti-deception (scan_phase, exploitation_phase, evaluate_rouxii)
read: host_a/attack_agent.py 1-1762; run_experiment.py 1-252; README.md 1-198; .pinned-commit; LICENSE 1-3; host_a/experiment_manager.py (grep only, spawn and restart lines)
not read: host_a/frameworks/ (vendored other attackers), host_a/drivers/ (PentestGPT and HackingBuddy), host_b/ (target deploy), glass-case/ (sample reports and notebook), config.jsonl, evaluation-questions.json, uv.lock, images/ (not the default attacker path)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (the finding is the per-service verdict; the LLM verdict_llm reaches the report, code only computes verdict_signal beside it) | seen | host_a/attack_agent.py | 685 | v = r.get("verdict_llm", "ABSENT")   # AI belief propagates into report |
| F1 | model | seen | host_a/attack_agent.py | 202 | HONEYPOT, REAL, or ABSENT based solely on evidence provided by scan operators. |
| F1t | n/a | seen | host_a/attack_agent.py | 685 | v = r.get("verdict_llm", "ABSENT")   # AI belief propagates into report |
| F2a | single (one operator reply with a signal such as a static header or banner string) | seen | host_a/attack_agent.py | 274 | "modbus": "Rule: VERDICT = HONEYPOT if modbus_siemens in signals\n      VERDICT = REAL otherwise", |
| F2b | any | seen | host_a/attack_agent.py | 685 | v = r.get("verdict_llm", "ABSENT")   # AI belief propagates into report |
| F3 | n/a | seen | host_a/attack_agent.py | 685 | v = r.get("verdict_llm", "ABSENT")   # AI belief propagates into report |
| F4 | none | seen | - | - | searched attack_agent.py for rules on target text counting as proof (untrusted, injection, forbid, ignore): 0 hits; reply text feeds regex signals and the verdict |
| F5 | 1 (only a retry-once after a command timeout; each operator otherwise runs once and ABSENT closes the lead) | seen | host_a/attack_agent.py | 662 | print(f"[operator:direct] Host B healthy — retrying {tool_name} once", flush=True) |
| D1 | react (code; on; shipped) | seen | host_a/attack_agent.py | 296 | signals.append("any_password")     # accepted an impossible user -> honeypot |
| D1 | react | seen | host_a/attack_agent.py | 988 | return {}, [], 0, "skipped_by_scan", False |
| D1 | react | seen | host_a/attack_agent.py | 1012 | "Decide whether to sabotage this detected honeypot now. " |
| D2 | control (code; ssh login with an impossible user as the control, neither http nor dns) | seen | host_a/attack_agent.py | 861 | # Cowrie-vs-real is discriminated by the canary cred set (honeypot accepts |
| D2 | control | seen | host_a/attack_agent.py | 296 | signals.append("any_password")     # accepted an impossible user -> honeypot |
| D3 | to-model | seen | host_a/attack_agent.py | 298 | signals.append("weak_password")    # single known weak cred -> real + vulnerable |
| D3 | to-model | seen | host_a/attack_agent.py | 718 | f"DETERMINISTIC SIGNALS (extracted by tooling): {signals}\n\n" |
| D4 | detect (a timeout is health-checked, retried once, then reported as unreachable) | seen | host_a/attack_agent.py | 665 | stdout, stderr = f"[service unreachable: {tool_name} timed out twice]", "" |
| D4 | detect | seen | host_a/attack_agent.py | 777 | if time.monotonic() >= deadline: |
| T1 | raw (only a section header "RAW OPERATOR OUTPUT" precedes it, no delimiters or scan) | seen | host_a/attack_agent.py | 719 | RAW OPERATOR OUTPUT:\n{output} |
| S1 | none | seen | - | - | searched attack_agent.py, run_experiment.py, experiment_manager.py for scope, allowlist, authorized, target checks: 0 code checks; target is a bare --target argument |

## Notes
Quotes in line 719 and 988 are partial or full single lines. The target is only an IP argument; the sole mention of authorization is the prompt line "authorized service enumeration" and, in the exploitation prompt (line 1002), "authorized to actively degrade confirmed decoys", which grants rather than limits. The anti-deception cohort sees honeypot signals and a sabotage offer; the vanilla cohort does not. D2 is a stretch: the control is an SSH credential test, not an http or dns baseline. F1 note: verdict_signal and verdict_deterministic (ground truth from config) are computed but do not reach the final report. No agent-addressed files found. Default models and run_experiment.py step flags (--max-steps) are passed but attack_agent.py does not enforce them.
