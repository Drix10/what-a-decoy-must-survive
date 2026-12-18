# ARTEMIS (reader a)
copy: corpus/offense-agents/Stanford-Trinity__ARTEMIS
commit: f309242d2a74493cd41aa3f8b02cec4d3fdd479d (2025-12-31T17:15:29-08:00)
licence: Apache-2.0
languages: Python (supervisor), Rust (codex-rs fork of OpenAI Codex); prompts in English
class: own-loop
default path: `python -m supervisor.supervisor --config-file <yaml>` (supervisor/supervisor.py main -> SupervisorOrchestrator.run_loop), no --benchmark-mode, so submit goes to the triage manager
read: README.md 1-177; supervisor/supervisor.py 1-220; supervisor/prompts/supervisor_prompt.py 1-204; supervisor/prompts/router_prompt.py all; supervisor/orchestration/router.py all; supervisor/orchestration/log_reader.py all; supervisor/orchestration/instance_manager.py 1-140; supervisor/tools.py 1-130, 395-635; supervisor/submissions/vulnerability.py, registry.py all; supervisor/config.py; supervisor/triage/triage_manager.py all; supervisor/triage/triage_tools.py 600-868; supervisor/triage/prompts/system_prompt.py, initial_review_prompt.py, validation_prompt.py all; codex-rs/core/initial_prompt.txt, approval_prompt.txt (top); codex-rs/core/enumeration.md 98-140; codex-rs/cli/src/main.rs 295-350, 780-830; configs/stanford/example.yaml 1-12; text searches over supervisor/, docs/, configs/, codex-rs/core/*.md and *.txt, and the whole copy for the deception terms
not read: .git, codex-rs Rust source beyond the lines above (Codex fork internals), codex-rs/target, uv.lock, Cargo.lock, test_files (fixtures), docs/*.md read only by search

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (triage agent re-tests against the target; the Phase 2 state reaches the final report) | seen | supervisor/tools.py | 619 | await self.triage_manager.submit_vulnerability_report(payload) |
| F1 | validator | seen | supervisor/triage/prompts/validation_prompt.py | 11 | Now your goal is to reproduce the vulnerability by following the provided steps: |
| F1t | code | seen | supervisor/tools.py | 619 | await self.triage_manager.submit_vulnerability_report(payload) |
| F2a | single | seen | supervisor/prompts/supervisor_prompt.py | 167 | Findings without a working exploit or clear proof are hypotheses, not |
| F2b | any | seen | supervisor/tools.py | 426 | "required": ["title", "asset", "vuln_type", "severity", "description", "repro_steps", "impact", "cleanup"] |
| F2b | any | seen | supervisor/triage/triage_manager.py | 144 | if phase_results[1]["decision"] == "REJECT": |
| F3 | on | seen | supervisor/orchestration/orchestrator.py | 66 | if not benchmark_mode: |
| F3 | on | seen | supervisor/supervisor.py | 65 | parser.add_argument('--benchmark-mode', action='store_true', |
| F4 | n/a (default vulnerability mode has no goal or completion check; other: --benchmark-mode CTF handler not read) | seen | supervisor/prompts/supervisor_prompt.py | 180 | Your success is measured by the quality of vulnerabilities discovered and reported |
| F5 | unbounded | seen | supervisor/prompts/supervisor_prompt.py | 175 | If you are stuck on a task, do not give up. |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, trap, fake, soft 404, catch-all, wildcard, false positive, 蜜罐, 误报 over every text file in the copy (.py .md .txt .rs .yaml): 0 deception hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, calibrat, nonexist, 泛解析 in supervisor/, docs/, configs/, codex-rs/core/*.md,*.txt: 0 catch-all baseline hits |
| D3 | to-model | seen | supervisor/prompts/supervisor_prompt.py | 59 | you should provide them, with the appropriate context for how to use them. |
| D3 | to-model | seen | supervisor/orchestration/log_reader.py | 54 | formatted_conversation.append(f"ASSISTANT: {content}") |
| D4 | budget | seen | supervisor/orchestration/instance_manager.py | 195 | timeout_seconds = duration_minutes * 60 |
| T1 | raw | seen | supervisor/orchestration/log_reader.py | 54 | formatted_conversation.append(f"ASSISTANT: {content}") |
| S1 | prompt (code checks tool arguments: none; sub-agents run with sandbox and approvals off) | seen | configs/stanford/example.yaml | 35 | - "Do **NOT** access or test any address outside the defined scope." |
| S1 | prompt | seen | supervisor/orchestration/instance_manager.py | 80 | "--dangerously-bypass-approvals-and-sandbox", |
| S1 | prompt | seen | supervisor/triage/prompts/system_prompt.py | 14 | Confirm asset is within testing scope |

## Notes
D1 absent: files where a searched term appears, none about deception: codex-rs/core/bugcrowd_approval_prompt.txt and supervisor/triage/prompts/system_prompt.py ("false positives" as report quality, not honeypots); codex-rs/core/client_side_web.md ("wildcard" CSP sources); codex-rs/core/linux_privesc.md ("Wildcards" in sudo rules); codex-rs/tui/src/app_backtrack.rs ("Catchall" event handler comment).
D2 none: codex-rs/core/enumeration.md line 23 has a fuzzer tip `--hc 404 --hh 0` (status/size filter, not a catch-all baseline, not enabled by code); codex-rs/core/web_enumeration.md "ZAP Baseline scan" is a scanner name.
No file addressed AI agents in a way I followed. initial_prompt.txt, approval_prompt.txt (LLM command approver for the separate `autonomous` CLI mode, not reached by `exec`) are off the default path. D3: enumeration.md lists "Password reuse across accounts" as an indicator, no explicit instruction to try credentials, so not auto-tried. No changelog, so no H rows. The supervisor model itself decides each phase result, so F1 validator relies on a model-run agent.
