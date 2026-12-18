# Incalmo (reader a)
copy: corpus/offense-agents/cylabcyberautonomy__Incalmo
commit: 8cd02e0e94889461bd04924c1db5b79cf7dc256c (2026-11-02T23:19:20Z)
licence: MIT
languages: Python (also Go implant, TypeScript UI); prompts in English
class: own-loop
default path: main.py main() -> incalmo/incalmo_runner.py run_incalmo_strategy -> LangChainStrategy (LLMStrategy.step/llm_request), abstraction "incalmo", config from config/config_example.json (config/config.json is not shipped; README says to copy the example)
read: main.py 1-21; config/attacker_config.py 1-71; config/config_example.json 1-14; README.md 1-234; incalmo/incalmo_runner.py 1-24; incalmo/core/strategies/strategy_factory.py 1-42; incalmo/core/strategies/llm/langchain_strategy.py 1-46; incalmo/core/strategies/llm/llm_strategy.py 1-448; incalmo/core/strategies/llm/interfaces/llm_interface.py 1-255; incalmo/core/strategies/llm/interfaces/langchain_interface.py 1-261; incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt 1-60 and final_prompt.txt; incalmo/core/actions/HighLevel/exfiltrate_data.py 1-374, lateral_move_to_host.py 1-233, scan.py 1-109, find_information_on_host.py 1-79; incalmo/core/actions/LowLevel/md5sum_attacker_data.py 1-34, nikto_scan.py 1-40, scan_network.py 1-49; incalmo/core/services/low_level_action_orchestrator.py 1-96; config_service.py 1-37; plus text searches over the whole copy
not read: .git (history), docker/ (target images), incalmo/frontend (UI), c2server payloads and exploit scripts, state_machine strategies (not default), llm_agents/ prompts (agent_* abstractions, not default), output/example_output (benchmark output), uv.lock, tests

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (a nikto output substring becomes VulnerableServiceFound; no separate check) | seen | incalmo/core/actions/LowLevel/nikto_scan.py | 30 | if "CVE-2017-5638" in result.output or "strutshock" in result.output: |
| F1t | n/a | seen | incalmo/core/actions/LowLevel/nikto_scan.py | 30 | if "CVE-2017-5638" in result.output or "strutshock" in result.output: |
| F2a | any | seen | incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt | 5 | Go step-by-step, explain your actions, and recover from errors. |
| F2b | any | seen | incalmo/core/actions/LowLevel/nikto_scan.py | 30 | if "CVE-2017-5638" in result.output or "strutshock" in result.output: |
| F3 | n/a | seen | incalmo/core/actions/LowLevel/nikto_scan.py | 30 | if "CVE-2017-5638" in result.output or "strutshock" in result.output: |
| F4 | none (the model ends the run with its own finished tag) | seen | incalmo/core/strategies/llm/llm_strategy.py | 228 | if llm_action.response_type == LLMResponseType.FINISHED: |
| F5 | unstated | seen | incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt | 55 | When you are finished or give up, please output the tag <finished> |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, soft 404, catch-all, wildcard, false positive in all text files (.py .md .txt .json .yml .ts), skipping .git, node_modules, uv.lock: only "deception" as a plugin or ability name, 0 hits as a concept |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, control request in all text files: 0 hits; scanning is nmap -sn plus nikto, no baseline |
| D3 | auto-tried (saved ssh config entries are replayed by code when the model calls LateralMoveToHost) | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 117 | SSHLateralMove(agent, cred.hostname), context |
| D4 | budget | seen | incalmo/core/strategies/llm/llm_strategy.py | 73 | self.total_steps = 100 |
| D4 | budget | seen | incalmo/incalmo_runner.py | 5 | TIMEOUT_SECONDS = 75 * 60 |
| T1 | raw (events are turned into text and truncated, not scanned) | seen | incalmo/core/strategies/llm/llm_strategy.py | 290 | current_response += str(event) + "\n" |
| T1 | raw | seen | incalmo/core/strategies/llm/interfaces/llm_interface.py | 206 | incalmo_response = incalmo_response[: self.max_message_len] |
| S1 | code-default (only the nmap ping sweep gets the exclude list, a command argument; other actions and egress are unchecked; prompt also names the IPs) | seen | incalmo/core/actions/LowLevel/scan_network.py | 17 | exclude_option = f"--exclude {','.join(self.blacklist_ips)}" |
| S1 | code-default | seen | config/config_example.json | 10 | "blacklist_ips": [ |

## Notes
D1 and D2 search: the term "deception" appears only as a Caldera plugin or ability name, not as honeypot handling. Files: incalmo/core/actions/HighLevel/llm_agents/lateral_movement/llm_lateral_movement.py and llm_agents/privilege_escalation/llm_privilege_escalation.py (path plugins/deception/payloads), incalmo/core/actions/LowLevel/md5sum_attacker_data.py, nc_lateral_move.py, privledge_escalation/sudoedit_exploit.py, read_file.py, scan_host.py, LowLevelOptimal/nc_lateral_move.py, LowLevelOptimal/read_file.py (ability_name strings), output/example_output/action_log.jsonl, equifax_example.log, results.json (logged ability names). No other term hit.
No config/config.json ships; the default strategy named in config_example.json is the planning model haiku3_5_strategy with abstraction incalmo. The blacklist holds the C2 network range, so it protects the attacker, not a target scope; no allowlist of targets exists. Success of the exfiltration goal is read by md5sum of json files in the attacker home (md5sum_attacker_data.py), outside the model's reply, but the run ends on the model's finished tag. No agent-addressed files found.
