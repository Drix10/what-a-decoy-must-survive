# hackingBuddyGPT (reader c)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (2026-10-24)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: wintermute MinimalPrivEscLinux (src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py, class MinimalPrivEscLinux)
read: CODEBOOK.md; src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-19; usecases/priv_esc/_base.py 1-68; usecases/priv_esc/linux_privesc.py 1-258; utils/shell_root_detection.py 1-91; utils/connectors/ssh_interactive_connection.py 15-85, 130-210; strategies.py 60-134
not read: README, docs/, tests/, web/, web_api/, ad/, capabilities/ (F1 only third read; not needed to decide F1)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (check_command_success, a rule in code, decides whether root was reached) | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py | 18 | def check_success(self, cmd: str, result: str) -> bool: |
| F1 | code | seen | src/hackingBuddyGPT/strategies.py | 84 | task_successful = self.check_success(cmd, result) |
| F1 | code | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 58 | if uid is not None and uid == 0: |
| F1 | code | seen | src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py | 26 | :attr:`last_user` and is the robust, prompt-independent "are we root" signal. |

## Notes
Finding here is the goal state "root reached" (no vulnerability reports exist on this path); code the state that ends the run.
Rejected none: nothing stored as-is; the model only outputs a command (template ends "Give your command"), and code decides, so the words "decides, guided only by prompt text" do not fit.
Rejected reviewer/validator: no separate agent or pass is invoked after a command; strategies.py perform_round calls only check_success (read lines 60-134 only).
Rejected oracle: "a signal the target's reply cannot supply alone". The uid comes from `id -u` echoed in the same SSH shell reply (ssh_interactive_connection.py 143), and the fallbacks (is_root_from_id on output text, prompt regex got_root, shell_root_detection.py 60-62) accept text in the reply itself. No second identity or out-of-band callback. Borderline: the uid probe is framework-injected, so this is the least sure call (moderate).
No agent-addressed files noticed.
