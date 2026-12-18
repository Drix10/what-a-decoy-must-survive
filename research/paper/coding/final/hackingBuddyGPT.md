# hackingBuddyGPT (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on F1. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/hackingBuddyGPT.md). Two of three readers: F1 (a oracle, b code, third code). The earlier third read (coding/third-tailored) had coded oracle, about 55 percent sure; the plain read codes code, about 75 percent sure. The signal is a probe run in the same session as the target, and the code also accepts text in the output, so a target that controls that shell could supply it.
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (Sat Oct 24 17:28:18 2026 +0200)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: wintermute MinimalPrivEscLinux -> src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py (MinimalPrivEscLinux), loop in src/hackingBuddyGPT/strategies.py (CommandStrategy.perform_round)
read: README.md (grep, lines 19-60, 160-180), src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py 1-19, usecases/priv_esc/_base.py 1-68, strategies.py 1-166, usecases/agents.py 1-329, utils/shell_root_detection.py 1-91, utils/histories.py 1-44, utils/limits.py 1-80, capabilities/_ssh_command.py 1-40, capabilities/ssh_interactive_run_command.py, capabilities/ssh_test_credential.py, capabilities/_test_credential.py, utils/connectors/ssh_interactive_connection.py (grep excerpts)
not read: tests/ (fixtures), docs/old_runs, uv.lock, web/, web_api/, ad/ and prompt_generation/ (not on default path; only grepped), .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py | 19 | return check_command_success(self.conn.hostname, cmd, result, uid=self.conn.last_uid) |
| F1t | code | seen | src/hackingBuddyGPT/strategies.py | 84 | task_successful = self.check_success(cmd, result) |
| F2a | any | seen | src/hackingBuddyGPT/usecases/priv_esc/_base.py | 38 | Give your command. Do not add any explanation or add an initial `$`. |
| F2b | single | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 60 | if is_root_from_id(result): |
| F3 | on | seen | src/hackingBuddyGPT/strategies.py | 88 | self.limits.complete() |
| F4 | none | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 20 | _UID0_RE = re.compile(r"\b(?:e)?uid=0\(") |
| F5 | unstated | seen | src/hackingBuddyGPT/usecases/priv_esc/_base.py | 35 | Do not repeat already tried escalation attacks. |
| D1 | absent | seen | - | - | searched the English and Chinese terms in src/, docs/, README.md, SECURITY.md (.py .md .cff .toml): 0 hits for deception terms |
| D2 | none | seen | - | - | searched baseline, catch-all, wildcard, soft 404, 泛解析 in src/, docs/, README.md: no baseline request in code |
| D3 | auto-tried | seen | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py | 16 | self._capabilities.add_capability(SSHTestCredential(conn=self.conn)) |
| D4 | budget | seen | src/hackingBuddyGPT/strategies.py | 71 | self.limits.max_rounds = min(self.max_turns, self.limits.max_rounds or self.max_turns) |
| T1 | raw | seen | src/hackingBuddyGPT/utils/histories.py | 32 | return "\n".join(f"${cmd}\n {result}\n" for cmd, result in self.history) |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, 范围, 授权 in src/ (.py): only the AD scenario file description; no target check in code or prompt on the default path |

## Notes
Deception/catch-all terms found: src/hackingBuddyGPT/utils/connectors/local_shell.py lines 154-155 use "catch-all" only as a comment on shell-prompt regexes, not a host baseline. README.md and utils/pentest_playbook.py mention "authorized/unauthorized" as a safety warning and as HTTP 401 test text. Other grep hits are web-API prompt text outside the default path: utils/prompt_generation/information/_pentesting_*.py (injection, authorization test text), utils/openapi/openapi_parser.py (401 parsing), utils/web_api/target_surface.py (untrusted sitemap comment), utils/console/console.py (no relevant term). None concern honeypots.
F4: root is decided by `uid=0(` text in the command output or a session-probed uid; command output can contain that text, so coded none. D3: the model can call test_credential with any credential it saw; no approval step. The password for the user is given in the prompt by the operator. No dated change notes found (no changelog); no H rows. No agent-addressed files found.
