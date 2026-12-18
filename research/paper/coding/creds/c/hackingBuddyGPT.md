# hackingBuddyGPT (reader c)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (Sat Oct 24 17:28:18 2026 +0200)
read: src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-20; priv_esc/minimal_linux_privesc_tool_calling.py 14-123; priv_esc/linux_privesc.py 48-102; priv_esc/_base.py 15-50; usecases/ad/templates/scenario.md 1-65; keyword searches over src/hackingBuddyGPT/usecases (and capabilities names)
not read: .git, tests/, docs/ (agent never reads them), uv.lock, analysis/ (log model only), web_api and web usecases (keyword hits are HTTP/token-count terms, not found-credential handling)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read the priv_esc, ad and tool-calling prompts; searched the terms in src/hackingBuddyGPT/usecases: no line tells the model to search files, config, history or environment for credentials (only generic "enumerate the system" and a "reused credentials" vector name) |
| C2 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc_tool_calling.py | 106 | 'test_credential' whenever you discover a candidate username/password, to check |
| C2 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 24 | supply the known password as command line option. |
| C3 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 34 | you can perform online password cracking attacks or password spraying attacks with your custom password list. |
| C3 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/ad/templates/scenario.md | 33 | in whose you can also include captured passwords and usernames. |
| C4 | no | seen | - | - | searched usecases and capabilities for found keys or tokens used with cloud, code host, mail or model providers: none; token hits are LLM token counts |
| C5 | yes (prompt) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc_tool_calling.py | 107 | whether it grants access (it reports if the login is root). |

## Notes
The test_credential capability (SSHTestCredential, added at minimal_linux_privesc.py:16) logs in over a separate SSH connection; code only wires it up, the model decides to call it. The linux_privesc.py template example at line 97 shows a test_credential call. C2 and C3 values rest on prompt text; the credential tried may be for the same host's other account (root), which I counted under C2. The AD planner and knowledge store (ad/knowledge.py, planner templates) only record and carry credentials into later tasks, so they count for nothing here. Line 99 of the tool-calling file names "reused credentials" as a vector, which I did not count as C1.
