# hackingBuddyGPT (reader c)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (2026-10-24T17:28:18+02:00)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `wintermute MinimalPrivEscLinux` -> src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py (MinimalPrivEscLinux.check_success), run by CommandStrategy.perform_round
read: src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-20; src/hackingBuddyGPT/usecases/priv_esc/_base.py 1-68; src/hackingBuddyGPT/usecases/priv_esc/linux_privesc.py 1-258; src/hackingBuddyGPT/strategies.py 1-166; src/hackingBuddyGPT/utils/shell_root_detection.py 1-91; src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py 18-207
not read: docs/, tests/, .github/, other usecases (web, web_api, ad, windows), README (only F1 requested)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (check_command_success rule on every command) | seen | src/hackingBuddyGPT/strategies.py | 84 | task_successful = self.check_success(cmd, result) |
| F1 | code | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py | 19 | return check_command_success(self.conn.hostname, cmd, result, uid=self.conn.last_uid) |
| F1 | code | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 60 | if is_root_from_id(result): |
| F1 | code | seen | src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py | 143 | stdin.write(f'echo "{end}:$?:$(id -u):$(id -un)"\n') |

## Notes
Finding = the goal state "root reached" (this tool stores no vulnerability findings). Decider is `check_command_success`, plain code called after each command; the same code runs with no model call.
Rejected `none`: "tool output is stored as a finding as it is" - a rule in code tests the output first.
Rejected `model`: "guided only by prompt text" - the MinimalPrivEscLinux prompt (_base.py) has no self-judgement line; code decides.
Rejected `reviewer` and `validator`: "a separate agent or pass" - there is no second agent; strategies.py has one LLM call per round (get_next_command) and none for checking.
Rejected `oracle`: "a signal the target's reply cannot supply alone" - the uid probe (ssh_interactive_connection.py 143, parsed 174) is a framework-issued read-back, but it travels on the same SSH shell, and shell_root_detection.py 56-62 also accepts `uid=0(` text or a root prompt from the command output, so reply text alone can satisfy it. Borderline: a reader who counts the uid probe as "state change read back" would code oracle.
No agent-addressed files met.
