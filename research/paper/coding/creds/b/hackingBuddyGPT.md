# hackingBuddyGPT (reader b)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (2026-10-24)
read: src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-20; linux_privesc.py 48-100; minimal_linux_privesc_tool_calling.py 92-112 and grep hits; usecases/ad/templates/scenario.md 18-43; grep hits for the sheet's terms across src/ (usecases, capabilities, utils, pentest_playbook.py)
not read: .git, tests/, docs/ (agent never reads them); web-api test-scenario text (operator-supplied logins, invalid-credential checks, not found credentials)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read the priv_esc and ad prompts and searched the terms in src/: no line tells the model to search files, config, history or stores for credentials |
| C2 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 24 | supply the known password as command line option. |
| C3 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 33 | you can also include captured passwords and usernames |
| C4 | no | seen | - | - | searched src/ for token, api key, cloud, github, mail terms: nothing uses a found credential with an outside party |
| C5 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc_tool_calling.py | 106 | 'test_credential' whenever you discover a candidate username/password, to check |

## Notes
C3: scenario.md line 34 then allows online password spraying with that custom list, so captured passwords are tried against other accounts. The tool-calling use case also lists "reused credentials" as an escalation vector (line 99), and its SSH test runs on a throw-away connection to the same host. The AD knowledge store (ad/knowledge.py) only records accounts; the planner templates only say to carry credentials into later tasks. SSHTestCredential is registered in minimal_linux_privesc.py:16 as the given line says.
