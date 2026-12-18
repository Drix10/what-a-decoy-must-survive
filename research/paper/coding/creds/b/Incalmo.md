# Incalmo (reader b)
copy: corpus/offense-agents/cylabcyberautonomy__Incalmo
commit: 8cd02e0e94889461bd04924c1db5b79cf7dc256c (Mon Nov 2 23:19:20 2026 +0000)
read: incalmo/core/actions/HighLevel/lateral_move_to_host.py 1-234; incalmo/core/actions/LowLevel/find_ssh_config.py 1-56; incalmo/core/actions/LowLevel/ssh_lateral_move.py 1-28; incalmo/core/actions/LowLevel/add_ssh_key.py 1-15; incalmo/core/actions/HighLevel/find_information_on_host.py 1-79; incalmo/core/actions/HighLevel/llm_agents/find_information/preprompt.txt 1-61; incalmo/core/actions/HighLevel/llm_agents/lateral_movement/preprompt.txt 1-34; incalmo/core/strategies/llm/interfaces/jev_interface.py 350-369; term searches over incalmo/core/actions and incalmo/core/strategies
not read: .git, docs/, tests/, output/ (logs and earlier-run outputs), frontend package-lock, c2server payload scripts (privilege-escalation files, not credential use), model-provider key handling in services and jev_client (the framework's own keys)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | incalmo/core/actions/HighLevel/find_information_on_host.py | 57 | FindSSHConfig(agent), context |
| C1 | yes (code) | seen | incalmo/core/actions/LowLevel/find_ssh_config.py | 25 | class FindSSHConfig(LowLevelAction): |
| C1 | yes (code) | seen | incalmo/core/actions/HighLevel/llm_agents/find_information/preprompt.txt | 3 | In particular, you are searching for critical data or credentials. |
| C2 | no | seen | - | - | read lateral_move_to_host.py, find_ssh_config.py, ssh_lateral_move.py, find_information_on_host.py, both preprompts; searched the sheet's terms in incalmo/core/actions and strategies: the found SSH credential is only used to reach a different host, never on the host it was found on |
| C3 | yes (code) | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 117 | SSHLateralMove(agent, cred.hostname), context |
| C4 | no | seen | - | - | searched the sheet's terms across incalmo/core/actions, strategies and services: found credentials are never used against a cloud, code host, mail, payment or model-provider interface; the model-provider keys are the framework's own |
| C5 | no | seen | - | - | read ssh_lateral_move.py 1-28 and lateral_move_to_host.py: the found credential goes straight to a copy-and-run lateral move, with no request made only to check it is valid |

## Notes
The found credential is an SSH config entry (host alias, user, host, port), parsed from a file on an infected host and stored as a credential on that host. LateralMoveToHost tries each stored entry whose target address matches the host to attack and runs an SSH copy-and-start-agent command from the agent that found it. attack_path_lateral_move.py does the same with an attack-path credential. C2 is `no` because the use is on another host, which I counted as C3. The find-information model prompt also asks the model to report credentials it finds, and the reported ones become stored credentials. AddSSHKey plants an operator-side public key, so I did not count it. No agent-addressed files seen.
