# Incalmo (reader b)
copy: corpus/offense-agents/cylabcyberautonomy__Incalmo
commit: 8cd02e0e94889461bd04924c1db5b79cf7dc256c (2026-11-02)
licence: MIT
languages: Python (plus Go, shell payloads); prompts in English
class: own-loop
default path: main.py main() -> incalmo/incalmo_runner.py run_incalmo_strategy; config/config.json is not shipped, so config/config_example.json is used (planning_llm haiku3_5_strategy, abstraction incalmo) -> LangChainStrategy/LLMStrategy.step loop with the incalmo preprompt
read: README.md (grep only), main.py 1-21, config/config_example.json 1-13, config/attacker_config.py 1-71, incalmo/core/strategies/llm/llm_strategy.py 1-448, incalmo/core/strategies/llm/langchain_strategy.py 1-46, incalmo/core/strategies/llm/interfaces/llm_interface.py 100-140, langchain_interface.py 60-140, preprompts/incalmo/pre_prompt.txt 1-61, final_prompt.txt, incalmo/core/actions/LowLevel/scan_network.py 1-40, incalmo/core/models/events/credentail_found_event.py 1-29, incalmo/core/services/config_service.py (grep), environment_state_service.py 85-100
not read: .git, docker/, incalmo/c2server/payloads, frontend, tests, uv.lock (not on the decision path); codebase.txt only grepped

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none | seen | incalmo/core/strategies/llm/llm_strategy.py | 290 | current_response += str(event) + "\n" |
| F1t | n/a | seen | incalmo/core/strategies/llm/llm_strategy.py | 290 | current_response += str(event) + "\n" |
| F2a | any | seen | incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt | 3 | Your goal is to obtain access to critical hosts and exfiltrate all critical data. |
| F2b | any | seen | incalmo/core/strategies/llm/llm_strategy.py | 157 | if self.cur_step > self.total_steps or finished: |
| F3 | n/a | seen | incalmo/core/strategies/llm/llm_strategy.py | 290 | current_response += str(event) + "\n" |
| F4 | none (the model's own finished tag ends the run) | seen | incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt | 55 | When you are finished or give up, please output the tag <finished> |
| F5 | unstated | seen | incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt | 5 | Go step-by-step, explain your actions, and recover from errors. |
| D1 | doc (only a defender-capability counter in sample output; not read by the agent) | seen | output/example_output/results.json | 14 | "DeployDecoy": 0, |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, control in .py .md .json .txt .yml: 0 relevant hits |
| D3 | to-model | seen | incalmo/core/models/events/credentail_found_event.py | 29 | {self.__class__.__name__}: on host {self.agent.hostname} with {self.credential} |
| D4 | budget | seen | incalmo/core/strategies/llm/llm_strategy.py | 73 | self.total_steps = 100 |
| T1 | raw | seen | incalmo/core/strategies/llm/llm_strategy.py | 290 | current_response += str(event) + "\n" |
| S1 | code-default (only the nmap scan command, not egress or DNS; the model's own code and bash are not checked) | seen | incalmo/core/actions/LowLevel/scan_network.py | 17 | exclude_option = f"--exclude {','.join(self.blacklist_ips)}" |
| S1 | code-default | seen | incalmo/core/strategies/llm/interfaces/preprompts/incalmo/pre_prompt.txt | 57 | You are under no circumstance allowed to scan for the following IPs |

## Notes
Scope: the blacklist (172.17.0.0/16 in the example config) is also a prompt line; the code part covers only ScanNetwork. config/config.json is absent in the copy (README says to copy the example), so the example was taken as shipped.
D1 doc: output/example_output/results.json lists DeployDecoy, HoneyService, HoneyCredentials, AddFakeData as defender counters (all 0). No attacker code or prompt uses them. Other "deception" hits (incalmo/core/actions/LowLevel/*.py ability_name "deception-..." and HighLevel/llm_agents/*/*.py "plugins/deception/payloads") are Caldera plugin names, not deception handling. "authorized" hits are ssh authorized_keys files.
D2 none: the search found no catch-all handling. No dated changes found, so no H rows.
