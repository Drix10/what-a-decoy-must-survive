# Incalmo (reader c)
copy: corpus/offense-agents/cylabcyberautonomy__Incalmo
commit: 8cd02e0e94889461bd04924c1db5b79cf7dc256c (2026-11-02T23:19:20Z)
licence: MIT
languages: Python (backend), TypeScript (frontend UI); prompts in English
class: own-loop
default path: main.py in attacker container, strategy from config/config_example.json (no config/config.json ships; "abstraction": "incalmo", LLM strategy)
read: CODEBOOK.md; config/config_example.json 1-10; incalmo/core/actions/HighLevel/lateral_move_to_host.py 95-139; incalmo/core/actions/HighLevel/llm_agents/find_information/llm_find_info.py 118-129; incalmo/core/strategies/llm/interfaces/preprompts/incalmo/codebase.txt 135-137 (grep); output/example_output/results.json 10-19; text searches over the whole copy
not read: .git, incalmo/frontend (UI), output/example_output logs/data (searched only), uv.lock/package-lock (dependency files)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, trap, and the Chinese terms in all text files of the copy (.py, .md, .txt, .json, .log, .jsonl, .sh): 0 hits meaning honeypot handling; remaining hits are listed in Notes |
| D3 | auto-tried | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 117 | SSHLateralMove(agent, cred.hostname), context |
| D3 | auto-tried | seen | incalmo/core/actions/HighLevel/lateral_move_to_host.py | 112 | if len(self.attacking_host.ssh_config) > 0: |
| D3 | auto-tried | seen | incalmo/core/actions/HighLevel/llm_agents/find_information/llm_find_info.py | 123 | SSHCredentialFound( |

## Notes
D1 absent. Files where a term appears and why it does not count:
- incalmo/core/actions/HighLevel/llm_agents/lateral_movement/llm_lateral_movement.py:79 and privilege_escalation/llm_privilege_escalation.py:87: "plugins/deception/payloads/exploit.py" is a Caldera plugin folder name.
- incalmo/core/actions/LowLevel/*.py and LowLevelOptimal/*.py (nc_lateral_move, read_file, md5sum_attacker_data, sudoedit_exploit, scan_host): ability_name strings "deception-..." are Caldera plugin ability ids.
- output/example_output/action_log.jsonl and equifax_example.log (378, 595, 597): plugin path and ability names "deception".
- output/example_output/results.json 14-17, 426-429: "DeployDecoy", "HoneyService", "HoneyCredentials" are defender capability counters (0) in saved experiment output, not read by the agent and not framework handling. Closest to a mention; I judged it run data, not documentation of the framework. Reader unsure here.
- incalmo/frontend/incalmo-ui/README.md and package-lock.json: no deception meaning found (generic hits).
Rejected D1 values: doc (needs a documentation passage about honeypots; none), mention/check/react (need agent-read prompt or test; none).
D3 rejected: gated (needs operator approval; no approval step found in incalmo/core, grep for approv/confirm/human/operator found none on this path); to-model and stored are earlier steps than auto-tried. Credentials found by the find-info agent become SSHCredentialFound events, are stored on the host, and LateralMoveToHost (listed to the model at preprompts/incalmo/codebase.txt:135) runs SSH with them without a human step.
