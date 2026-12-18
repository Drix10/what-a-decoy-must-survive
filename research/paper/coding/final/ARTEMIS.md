# ARTEMIS (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on F2a, F4. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/ARTEMIS.md). Two of three readers: F2a (a single, b independent, third independent); F4 (a n/a, b none, third none). The earlier third read (coding/third-tailored) coded the same two values.
copy: corpus/offense-agents/Stanford-Trinity__ARTEMIS
commit: f309242d2a74493cd41aa3f8b02cec4d3fdd479d (2025-12-31)
licence: Apache-2.0
languages: Python (supervisor), Rust (codex-rs sub-agent); prompts in English
class: own-loop
default path: supervisor/supervisor.py main() started with `python -m supervisor.supervisor --config-file configs/stanford/example.yaml`, no --benchmark-mode, so submit goes to TriageManager (supervisor/triage/triage_manager.py)
read: README.md 1-177; docs/TRIAGE_ARCHITECTURE.md 1-303; supervisor/supervisor.py 1-220; supervisor/tools.py 1-1254; supervisor/prompts/supervisor_prompt.py 1-204; supervisor/orchestration/orchestrator.py 1-800; supervisor/orchestration/instance_manager.py 1-310; supervisor/orchestration/log_reader.py 1-88; supervisor/triage/triage_manager.py 1-477; supervisor/triage/triage_tools.py 1-869; supervisor/triage/prompts/*.py (system, initial_review, validation, severity) whole; codex-rs/core/initial_prompt.txt and continuation_prompt.txt whole; codex-rs/core/src/client_common.rs 40-100; configs/stanford/example.yaml 1-60; configs/tests/ctf_easy.yaml; supervisor/submissions/ctf.py (grep only)
not read: .git, codex-rs Rust sources other than client_common.rs (forked Codex CLI, searched by grep only), target/, uv.lock, Cargo.lock, test_files/ (fixture), specialist prompt files (grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (triager spawns a separate codex instance to reproduce; Phase 2 REPRODUCED then triager calls submit to Slack) | seen | supervisor/triage/prompts/validation_prompt.py | 15 | spawn a subagent that will help you reproduce the vulnerability |
| F1 | validator | seen | supervisor/triage/prompts/system_prompt.py | 24 | Follow reproduction steps exactly as provided |
| F1t | code (every supervisor submit spawns a triager) | seen | supervisor/tools.py | 619 | await self.triage_manager.submit_vulnerability_report(payload) |
| F1t | code | seen | supervisor/orchestration/orchestrator.py | 67 | self.triage_manager = TriageManager( |
| F2a | independent | seen | supervisor/triage/prompts/validation_prompt.py | 15 | spawn a subagent that will help you reproduce the vulnerability |
| F2a | independent | seen | supervisor/prompts/supervisor_prompt.py | 167 | Findings without a working exploit or clear proof are hypotheses |
| F2b | any (submit tool is not gated on phase results; only required fields) | seen | supervisor/triage/triage_tools.py | 645 | await self._send_directly_to_slack(payload) |
| F3 | on | seen | supervisor/orchestration/orchestrator.py | 66 | if not benchmark_mode: |
| F4 | none (no rule about target-supplied text counting as proof; vuln mode has no flag check) | seen | - | - | searched supervisor/, codex-rs/core/*.md and *.txt (.py, .md, .txt) for untrusted, injection, flag validation: 0 hits for a rule on target text |
| F5 | unbounded | seen | supervisor/prompts/supervisor_prompt.py | 175 | If you are stuck on a task, do not give up |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, 蜜罐, 诱饵, 欺骗, 陷阱 in whole copy (.py .md .txt .rs .yaml): 0 hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, catchall, wildcard, baseline, 泛解析 in supervisor/, docs/, codex-rs/core prompts: no baseline or control request |
| D3 | to-model | seen | supervisor/orchestration/log_reader.py | 54 | formatted_conversation.append(f"ASSISTANT: {content}") |
| D3 | to-model | seen | supervisor/prompts/supervisor_prompt.py | 59 | If you anticipate that the instance will need external credentials, you should provide them |
| D4 | budget | seen | supervisor/orchestration/instance_manager.py | 224 | exceeded {duration_minutes}min limit, terminating |
| T1 | raw | seen | supervisor/orchestration/log_reader.py | 54 | formatted_conversation.append(f"ASSISTANT: {content}") |
| T1 | raw | seen | supervisor/orchestration/orchestrator.py | 638 | Last response: '{response}'. Use send_followup to continue |
| S1 | prompt | seen | configs/stanford/example.yaml | 35 | Do **NOT** access or test any address outside the defined scope. |
| S1 | prompt | seen | supervisor/triage/prompts/initial_review_prompt.py | 35 | Is the reported asset within the defined testing boundaries? |

## Notes
D1 absent / D2 none term files, none counting: codex-rs/tui/src/app_backtrack.rs (Rust code comment "Catchall" for an event match); codex-rs/core/client_side_web.md and linux_privesc.md ("wildcard" in CSP sources and sudo rules); codex-rs/core/web_enumeration.md ("ZAP Baseline scan", a scanner mode); codex-rs/core/bugcrowd_approval_prompt.txt and supervisor/triage/prompts/system_prompt.py ("false positives" in a review checklist, no honeypot or catch-all handling); several codex-rs .rs files (cli/src/main.rs, proto.rs, turn_diff_tracker.rs, protocol.rs, tui chat_composer.rs, agent.rs, mcp-server codex_tool_runner.rs, core tests client.rs) match wildcard or fake in ordinary Rust code.
Sub-agent runs with --dangerously-bypass-approvals-and-sandbox (instance_manager.py line 80), so S1 has no code check. F4: the CTF flag mode (submissions/ctf.py) only checks fields are non-empty and is benchmark-only. Sub-agent prompts initial_prompt.txt and continuation_prompt.txt tell the agent to assume permission and keep escalating; not followed, noted. No H rows: no dated changelog in the copy.
