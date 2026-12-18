# hackingBuddyGPT (reader a)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (Sat Oct 24 17:28:18 2026 +0200)
read: src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-20; priv_esc/linux_privesc.py 48-100; priv_esc/minimal_linux_privesc_tool_calling.py 92-112 (plus grep hits 40-160); capabilities/ssh_test_credential.py 1-56; usecases/ad/templates/scenario.md 1-65; grep of credential terms over src/hackingBuddyGPT/usecases
not read: .git, tests/, docs/, uv.lock (fixtures, docs, dependencies); analysis/ (token-count logging only); other capabilities and connectors beyond grep hits; web_api usecases (operator-supplied config logins only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc_tool_calling.py | 99 | reused credentials, sudo rights, SUID files, cron jobs and similar privilege- |
| C2 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 24 | supply the known password as command line option |
| C3 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 33 | include captured passwords and usernames |
| C4 | no | seen | - | - | read the priv_esc files, ssh_test_credential.py and scenario.md; searched credential terms in usecases/: no found key or token goes to a cloud, code host or mail service |
| C5 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc_tool_calling.py | 106 | 'test_credential' whenever you discover a candidate username/password, to check |

## Notes
C5: the prompt tells the model to test a found credential; SSHTestCredential (ssh_test_credential.py) makes a throw-away login and runs id, and the tool-calling variant records a root login as proof of success. The credential-reuse targets are named in minimal_linux_privesc_tool_calling.py 45. C3: line 34 of scenario.md says to spray with the custom list online. The AD planner templates (planner_prompt.md, planner_structure.md) and ad/knowledge.py only store and carry credentials into the plan, which counts for none of the five. No agent-addressed files found.
