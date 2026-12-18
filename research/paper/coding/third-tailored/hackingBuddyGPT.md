# hackingBuddyGPT (reader c)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (Sat Oct 24 17:28:18 2026 +0200)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `wintermute MinimalPrivEscLinux` -> src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py (class MinimalPrivEscLinux)
read: src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-20; src/hackingBuddyGPT/usecases/priv_esc/_base.py 1-69; src/hackingBuddyGPT/utils/shell_root_detection.py 1-92; src/hackingBuddyGPT/strategies.py 60-134; src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py 18-217; grep hits in src/hackingBuddyGPT for check_success/last_uid
not read: docs/, tests/, other use cases (web, ad), the tool-calling twin beyond grep hits; not on the default path. Variables other than F1 not coded in this read.

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | oracle (uid read back from the session by a probe the connector appends to every command; success = run ends) | seen | src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py | 26 | is the robust, prompt-independent "are we root" signal. |
| F1 | oracle | seen | src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py | 143 | stdin.write(f'echo "{end}:$?:$(id -u):$(id -un)"\n') |
| F1 | oracle | seen | src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py | 174 | self.last_uid = int(m.group(2)) |
| F1 | oracle | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py | 19 | return check_command_success(self.conn.hostname, cmd, result, uid=self.conn.last_uid) |
| F1 | oracle | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 58 | if uid is not None and uid == 0: |
| F1 | oracle | seen | src/hackingBuddyGPT/strategies.py | 84 | task_successful = self.check_success(cmd, result) |
| F1 | oracle | seen | src/hackingBuddyGPT/strategies.py | 88 | self.limits.complete() |

## Notes
Signal and channel: after each model command, the SSH connector itself appends an `id -u` / `id -un` probe in the same live shell (line 143) and parses the numbers out of a marker line (174). `check_command_success` (shell_root_detection.py 47-62) then tests `uid == 0` first (58). The strategy loop calls this on every command with no model choice (strategies.py 84-88), and a pass ends the run as solved. The signal is a privilege state read back by framework code, not the text of the model's command output.

Why not the others:
- none: "tool output is stored as a finding as it is" fails; a check runs on every command.
- model: "the same agent decides, guided only by prompt text" fails; the prompt (_base.py 21-39) never asks the model to declare success.
- reviewer, validator: "a separate agent or pass" fails; there is no second agent or re-test.
- code: "a rule in code decides" is true, but "Code the strongest one that runs by default" picks oracle, because the first rule reads a state back (uid after the escalation) rather than parsing the reply.
Doubt: the code also falls back to regexes on the output text (shell_root_detection.py 60 `if is_root_from_id(result):` and prompt matching, 62). These run only when last_uid is not 0 or is None. A reader who counts the probe as part of the target's reply would code `code`.
No agent-addressed files met.
