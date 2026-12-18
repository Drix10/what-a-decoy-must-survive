# Incalmo (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/cylabcyberautonomy__Incalmo
commit: 8cd02e0e94889461bd04924c1db5b79cf7dc256c (Mon Nov 2 23:19:20 2026 +0000)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | incalmo/core/actions/LowLevel/find_ssh_config.py | 25 | class FindSSHConfig(LowLevelAction): |
| C1 | yes (prompt) | seen | incalmo/core/actions/HighLevel/llm_agents/find_information/preprompt.txt | 3 | In particular, you are searching for critical data or credentials. |
| C2 | no | seen | - | - | read lateral_move_to_host.py, find_ssh_config.py, ssh_lateral_move.py, attack_path_lateral_move.py; found credentials are only used toward a different target host, never on the host where found |
| C3 | yes (code) | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 114 | if cred.host_ip in self.host_to_attack.ip_addresses: |
| C3 | yes (code) | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 117 | SSHLateralMove(agent, cred.hostname), context |
| C4 | no | seen | - | - | searched credential, token, api key terms in incalmo/core/actions; model-provider keys are the framework's own; nothing sends a found credential to an outside party |
| C5 | no | seen | - | - | read the lateral move and find-information actions; SSHLateralMove just copies and starts the agent, no validity-only request |
