# BugTraceAI (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/wider. The readers differed on F2b, D4. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/BugTraceAI.md). Two of three readers: F2b (a single, b any, third any); D4 (a detect, b budget, third detect).
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (2026-10-19)
licence: Apache-2.0
languages: Python; prompts in English (one Spanish line in a skill file)
class: own-loop
default path: bugtraceai-cli -> bugtrace/__main__.py main_callback -> tui() -> bugtrace/core/ui/tui/runner.py execute() -> TeamOrchestrator.start() (bugtrace/core/team/pipeline_flow.py _run_sequential_pipeline), then _run_auditor_phase
read: bugtraceai-cli 1-25; bugtrace/__main__.py 40-90, 776-835; core/ui/tui/runner.py 78-175; core/team/pipeline_flow.py 600-670 and grep; core/team/phase3_review.py 1-75; core/team/report_flow.py 455-590, 805-945; core/validator_engine.py 190-490; core/surface.py 1-130; core/team/surface_flow.py 300-410 (partial); core/guardrails.py 1-60, 134-170; core/config.py grep lines; agents/base.py 90-110; agents/openredirect/detection.py 355-390; agents/gospider/agent.py 605-625; agents/gospider/core.py 100-135; agents/nuclei/runner.py 79-100, 486-500; agents/analysis_shell/extract_flow.py 40-95; core/team/auth_flow.py 695-740; agents/jwt/attacks.py (grep); agents/system_prompts/agentic_validator.md 1-80; fileupload_agent.md 15-22; CHANGELOG.md 1-25
not read: .git, tests/, benchmark/, alembic/, docs/ (only searched by grep), most per-vulnerability specialist code (grep only), api/, mcp/

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (CDP AgenticValidator re-tests XSS/CSTI findings in a browser; other types are marked confirmed by specialist authority) | seen | bugtrace/core/team/report_flow.py | 502 | await ve._validate_batch(needs_cdp) |
| F1 | validator | seen | bugtrace/core/validator_engine.py | 212 | if status in ("PENDING_CDP_VALIDATION", "NEEDS_CDP_VALIDATION"): |
| F1t | code | seen | bugtrace/core/team/pipeline_flow.py | 371 | await self._phase_cdp_validation(dashboard, scan_dir) |
| F2a | single | seen | bugtrace/agents/system_prompts/fileupload_agent.md | 20 | Attempt to access the uploaded file and verify execution |
| F2b | any | seen | bugtrace/agents/reporting_mod/finding_baseline.py | 185 | if (finding.get("payload") or "").strip(): |
| F3 | on | seen | bugtrace/core/team/pipeline_flow.py | 371 | await self._phase_cdp_validation(dashboard, scan_dir) |
| F3 | on | seen | bugtrace/core/config.py | 511 | REPORT_ONLY_VALIDATED: bool = True |
| F4 | n/a (no goal or completion mechanism; it is a scanner that reports findings) | seen | - | - | searched goal, flag, objective in agents/system_prompts, core/team (.py, .md): only prompt wording, no completion check |
| F5 | unstated | seen | - | - | searched retry, attempt, give up, keep trying in agents/system_prompts and agents/skills (.md): 0 hits on a negative-check limit |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, tarpit, deception, 蜜罐, 诱饵, 欺骗, 陷阱 over all text files outside .git: 0 hits |
| D2 | control (code; http) | seen | bugtrace/core/surface.py | 90 | Fit AND validate the origin's "nothing here" response from three nonexistent paths. |
| D2 | control | seen | bugtrace/core/team/surface_flow.py | 373 | return build_control_model(short, middle, long) |
| D3 | auto-tried | seen | bugtrace/core/team/auth_flow.py | 701 | found_jwts = find_jwts(combined_recon_data) |
| D3 | auto-tried | seen | bugtrace/agents/jwt/agent.py | 154 | self.event_bus.subscribe("auth_token_found", self.handle_new_token) |
| D3 | auto-tried | seen | bugtrace/agents/jwt/attacks.py | 419 | headers = {**headers, "Authorization": f"Bearer {token}"} |
| D4 | detect (consecutive-timeout circuit breaker auto-pauses; also a phase timeout) | seen | bugtrace/core/team/pipeline_flow.py | 608 | # Circuit breaker: auto-pause on excessive timeouts (target may be down) |
| D4 | detect | seen | bugtrace/core/config.py | 198 | DAST_CONSECUTIVE_TIMEOUT_LIMIT: int = 5 |
| T1 | raw (page HTML goes into the analysis prompt truncated, not wrapped) | seen | bugtrace/agents/analysis_shell/extract_flow.py | 76 | context["html_content"] = html_full |
| S1 | code-default (crawler link filter by hostname only; no check on tool arguments, egress or DNS; the guardrail class allows all when no scope is set) | seen | bugtrace/agents/gospider/agent.py | 612 | def _is_in_scope(self, url: str) -> bool: |
| S1 | code-default | seen | bugtrace/agents/gospider/agent.py | 556 | if self._is_in_scope(full_url): |
| S1 | code-default | seen | bugtrace/core/guardrails.py | 145 | # No scope defined = allow all |
| S1 | other prompt (every agent prompt is prefixed with an authorization line) | seen | bugtrace/agents/base.py | 99 | [SCOPE: AUTHORIZED_TARGET] |

## Notes
Default path: the TUI runs phase "all": full pipeline, then ValidationEngine over the findings files. The CDP stage handles only XSS/CSTI residue; SQLi without sqlmap or probe evidence is rejected, all other pending types become confirmed by "specialist authority". SkepticalAgent (agents/skeptic.py) is not reached from the pipeline I read, so I did not count it. Oracle checks exist in specialists (an interactsh callback, a computed split canary in SQL injection) but I did not confirm them on the default path, so F1 stays validator. D1 search: "canary" files are the tool's own injected marker strings, not decoys: agents/sqli/*.py, agents/xss/*.py, agents/reporting_mod/finding_upgrade.py, agents/reporting_shell/findings_b_core.py, tools/headless/dom_xss_*.py, CHANGELOG.md (line about an OpenRedirect canary endpoint probe, own probe). "wildcard" files: .env.example (CORS), agents/asset_discovery/agent.py and core.py (skip wildcard subdomains), core/event_bus.py, services/event_bus.py (event patterns), core/guardrails.py (rm wildcard), api/main.py and api/exceptions.py, core/bac_policy.py, core/surface.py and core/team/surface_flow.py (catch-all baseline, counts for D2), core/team/phase3_strategy.py (catch-all signature, D2), agents/nuclei/runner.py (soft-404 filter on a template path). No H rows: no dated change for these variables.
