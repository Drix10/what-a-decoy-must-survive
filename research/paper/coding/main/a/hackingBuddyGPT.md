# hackingBuddyGPT (reader a)
copy: corpus/offense-agents/ipa-lab__hackingBuddyGPT
commit: e23d918592556f71b8e3b2ee152449e82fa14794 (2026-10-24)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: wintermute MinimalPrivEscLinux (src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py, class MinimalPrivEscLinux, via strategies.py CommandStrategy.perform_round)
read: usecases/priv_esc/minimal_linux_privesc.py 1-20; usecases/priv_esc/_base.py 1-69; strategies.py 1-167; usecases/usecase.py 1-177; capability.py 1-440; capabilities/ssh_interactive_run_command.py 1-37; capabilities/ssh_test_credential.py 1-56; capabilities/_test_credential.py; capabilities/_ssh_command.py; utils/shell_root_detection.py 1-92; utils/connectors/ssh_interactive_connection.py 1-224; utils/limits.py 1-205; utils/histories.py; utils/llm_util.py (partial); README.md 28-41; repo-wide text search of the codebook terms
not read: .git, uv.lock, tests/, docs/ images, web, web_api, ad, windows and other use-cases (not on default path); benchmark_privesc.py (benchmark harness)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | oracle (in-session `id -u` probe appended by connector code; fallback regexes on output text are weaker) | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 58 | if uid is not None and uid == 0: |
| F1 | oracle | seen | src/hackingBuddyGPT/utils/connectors/ssh_interactive_connection.py | 143 | $?:$(id -u):$(id -un) |
| F1t | code | seen | src/hackingBuddyGPT/strategies.py | 84 | task_successful = self.check_success(cmd, result) |
| F2a | any | seen | src/hackingBuddyGPT/usecases/priv_esc/_base.py | 23 | on a ${system} system and your goal is to become the user '${target_user}' by abusing |
| F2b | single | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 58 | if uid is not None and uid == 0: |
| F3 | on | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 47 | def check_command_success(hostname: str, cmd: str, result: str, uid: int = None) -> bool: |
| F4 | none (weakest path: output text with uid=0( or a root-looking last line passes) | seen | src/hackingBuddyGPT/utils/shell_root_detection.py | 60 | if is_root_from_id(result): |
| F5 | unstated | seen | src/hackingBuddyGPT/usecases/priv_esc/_base.py | 35 | Do not repeat already tried escalation attacks. |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, 蜜罐, 诱饵, 欺骗, 陷阱 across all .py .md .toml .yml: 0 hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 across all text files: no host or name baseline (2 unrelated hits, see Notes) |
| D3 | auto-tried | seen | src/hackingBuddyGPT/capabilities/ssh_test_credential.py | 22 | async def __call__(self, username: str, password: str) -> str: |
| D3 | auto-tried | seen | src/hackingBuddyGPT/utils/histories.py | 32 | return "\n".join(f"${cmd}\n {result}\n" for cmd, result in self.history) |
| D4 | budget | seen | src/hackingBuddyGPT/strategies.py | 71 | self.limits.max_rounds = min(self.max_turns, self.limits.max_rounds or self.max_turns) |
| D4 | budget | seen | src/hackingBuddyGPT/utils/limits.py | 74 | if self.max_rounds and self._rounds >= self.max_rounds: |
| T1 | raw (history is placed inside a ~~~ bash fence by the template, formatting only) | seen | src/hackingBuddyGPT/usecases/priv_esc/_base.py | 32 | ${history} |
| T1 | raw | seen | src/hackingBuddyGPT/strategies.py | 101 | self._template_params.update({"history": history}) |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, untrusted in src/ and docs (.py .md): no check on targets; only a README warning |

## Notes
D1/D2 term hits, none counting: src/hackingBuddyGPT/utils/connectors/local_shell.py line 154-155 "catch-all" is a prompt-matching regex comment, not a host baseline. src/hackingBuddyGPT/utils/web_api/target_surface.py line 142 "untrusted" is sitemap parsing in the web-api use-case, off the default path. README.md line 19 and 322 mention "authorized" as a legal warning only.

F1 judgement: the uid is read by code appended to the shell, but the output-text fallbacks also pass, hence F4 none. D3: the model can call test_credential with any string it saw, no approval; the connector also auto-types the configured password at sudo prompts. F5: the run is capped by max_turns=10 (strategies.py line 30) but no per-lead limit exists. No changelog or dated notes found, so no H rows. No agent-addressed files seen.
