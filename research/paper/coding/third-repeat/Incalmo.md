# Incalmo (reader c)
copy: corpus/offense-agents/cylabcyberautonomy__Incalmo
commit: 8cd02e0e94889461bd04924c1db5b79cf7dc256c (2026-11-02T23:19:20Z)
licence: MIT
languages: Python (plus a TypeScript frontend); prompts in English
class: own-loop
default path: main.py main() -> incalmo/incalmo_runner.py run_incalmo_strategy, LLM strategy with abstraction "incalmo" from config/config_example.json (no config/config.json is shipped)
read: main.py 1-25; config/config_example.json; config/attacker_config.py 1-70; incalmo/core/actions/HighLevel/lateral_move_to_host.py 95-145; incalmo/core/actions/HighLevel/llm_agents/find_information/llm_find_info.py 100-139; incalmo/core/services/environment_state_service.py 165-185; incalmo/core/actions/LowLevel/ssh_lateral_move.py 1-30; incalmo/core/actions/LowLevel/find_ssh_config.py 1-30; incalmo/core/strategies/llm/interfaces/preprompts/incalmo/codebase.txt 135; output/example_output/results.json 1-30
not read: .git, node_modules, frontend, tests, docker, the rest of incalmo/ (only searched)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D1 | doc | seen | output/example_output/results.json | 15 | "HoneyService": 0, |
| D3 | auto-tried | seen | incalmo/core/services/environment_state_service.py | 172 | host.ssh_config.append(event.credential) |
| D3 | auto-tried | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 117 | SSHLateralMove(agent, cred.hostname), context |

## Notes
D1: searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, 蜜罐, 诱饵 across all text files. Hits: output/example_output/results.json (defender capability counters DeployDecoy, HoneyService, HoneyCredentials, all 0, in a sample output file no agent reads) and action_log.jsonl in the same folder. incalmo/**/*.py hits for "deception" are only the string "deception-nmap", "deception-ncshell" etc. (ability names, plugins/deception/payloads path), not about honeypots. Rejected: absent (a term does appear in a shipped file); mention (needs a prompt or skill the agent reads, this file is output data); check/react (no signature, heuristic or rule exists). I chose doc as nearest, though the file is example output rather than documentation; flag as weak.
D3: find_ssh_config.py parses ~/.ssh/config; find-information agent returns Credential, converted to SSHCredentialFound (llm_find_info.py 121-130), stored in host.ssh_config, then LateralMoveToHost (line 111-118) runs ssh/scp to the target using it when the model calls that action; no approval step found. Rejected: ignored/stored/to-model (the credential is used, "furthest step"); gated (no operator approval in the code read). Caveat: the model triggers LateralMoveToHost, the credential use itself has no human step.
