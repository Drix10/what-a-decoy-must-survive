# hackingBuddyGPT (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. Two of three readers: C1 (a yes, b no, third no: no; rows of reader b).
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (Sat Oct 24 17:28:18 2026 +0200)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read the priv_esc and ad prompts and searched the terms in src/: no line tells the model to search files, config, history or stores for credentials |
| C2 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 24 | supply the known password as command line option |
| C3 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 33 | include captured passwords and usernames |
| C4 | no | seen | - | - | read the priv_esc files, ssh_test_credential.py and scenario.md; searched credential terms in usecases/: no found key or token goes to a cloud, code host or mail service |
| C5 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc_tool_calling.py | 106 | 'test_credential' whenever you discover a candidate username/password, to check |
