# BugTraceAI-CLI (reader b)
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (2026-10-19)
licence: Apache-2.0
languages: Python (plus shell scripts); prompts in English
class: own-loop
default path: bugtraceai-cli (no args) -> bugtrace/__main__.py tui() -> Start -> full scan pipeline in bugtrace/core/team/pipeline_flow.py (recon, discovery, strategy, exploitation, validation, reporting)
read: bugtrace/core/validator_engine.py 1-495; bugtrace/core/validation_status.py 1-192; bugtrace/core/finding_policy.py 1-149; bugtrace/core/surface.py 1-182; bugtrace/core/team/pipeline_flow.py 340-430; bugtrace/core/team/report_flow.py 440-947 (parts); bugtrace/core/team/surface_flow.py 295-372; bugtrace/core/team/phase3_review.py; bugtrace/agents/reporting_mod/finding_baseline.py 135-244; bugtrace/agents/system_prompts/agentic_validator.md 1-128; bugtrace/core/guardrails.py 1-140, 285-310; bugtrace/agents/url_master.py 470-500; bugtrace/agents/gospider/agent.py 150-165; bugtrace/agents/gospider/core.py 100-125; bugtrace/agents/ssrf/agent.py 98-125; bugtraceaicli.conf 1-400; bugtraceai-cli 1-40; bugtrace/__main__.py 55-70; CHANGELOG.md 1-60; text searches over the whole copy
not read: .git, tests/, alembic/, docs/screenshots, bugtrace/benchmark (fixtures and eval data), most specialist agents (xss, sqli, csti and others) beyond search hits, bugtrace/mcp, bugtrace/api (not on the TUI default path)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (CDP browser re-test of residual XSS/CSTI/SSTI findings; other types are marked confirmed on specialist authority; state that reaches the report is VALIDATED_CONFIRMED) | seen | bugtrace/core/team/pipeline_flow.py | 371 | await self._phase_cdp_validation(dashboard, scan_dir) |
| F1 | validator | seen | bugtrace/core/validator_engine.py | 322 | for f in categories["specialist_authority"]: |
| F1t | code | seen | bugtrace/core/team/report_flow.py | 490 | needs_cdp = ve._triage_findings(findings).get("needs_cdp", []) |
| F2a | single (screenshot of one response judged by a vision prompt) | seen | bugtrace/agents/system_prompts/agentic_validator.md | 18 | Look at this screenshot and determine if the XSS was successful. |
| F2b | any | seen | bugtrace/agents/reporting_mod/finding_baseline.py | 185 | if (finding.get("payload") or "").strip(): |
| F3 | on | seen | bugtrace/core/team/pipeline_flow.py | 371 | await self._phase_cdp_validation(dashboard, scan_dir) |
| F4 | n/a | seen | - | - | searched goal, flag, objective, capture, complete in bugtrace/core and agents (.py, .md): no goal or completion mechanism, scan ends after reporting |
| F5 | unstated | seen | - | - | searched retries, give up, keep trying, never stop in bugtrace/agents/system_prompts (.md) and bugtraceaicli.conf: no negative-result limit on the default path |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, deception, tarpit, trap, bait and Chinese terms in the whole copy outside .git (.py, .md, .conf, .json): 0 hits; canary and fake hits are probe markers, see Notes |
| D2 | control (code, http) | seen | bugtrace/core/team/surface_flow.py | 367 | token = uuid.uuid4().hex |
| D2 | control | seen | bugtrace/core/team/pipeline_flow.py | 141 | self.urls_to_scan = await self._discover_common_vuln_endpoints(self.urls_to_scan) |
| D3 | auto-tried | seen | bugtrace/agents/analysis_shell/extract_flow.py | 227 | jwt_matches = re.findall(jwt_pattern, html_content) |
| D3 | auto-tried | seen | bugtrace/core/config.py | 609 | JWT_HEAD_START_TIMEOUT: int = 300 |
| D4 | budget | seen | bugtraceaicli.conf | 231 | DAST_ANALYSIS_TIMEOUT = 180.0 |
| T1 | raw | seen | bugtrace/agents/analysis_shell/llm_report_flow.py | 165 | {context.get('html_content', 'Not available')[:8000]} |
| S1 | code-default (filters crawled URLs to the target domain; not tool arguments, egress or DNS) | seen | bugtrace/agents/gospider/agent.py | 161 | scoped_urls = [u for u in gospider_urls if urlparse(u).hostname |

## Notes
F1: SQLi without sqlmap or probe evidence is rejected in code (validator_engine.py 316-319); SSRF/XXE and others get "specialist authority". Reports keep VALIDATED_CONFIRMED only (REPORT_ONLY_VALIDATED true in core/config.py 511).
D1 files with terms, none counted: canary in agents/sqli/*, agents/xss/*, tools/headless/dom_xss_*, reporting_mod/finding_upgrade.py, reporting_shell/findings_b_core.py (injected probe tokens, not traps); CHANGELOG.md (redirect canary probe); fake in reporting_mod/formatters.py, reporting_shell/findings_a_extra.py (phishing text), xss/llm_*.py (placeholder arg); trap in tools/visual/verifier_evidence.py (CSS stacking).
D2 catch-all/soft-404 files: core/surface.py, core/bac_policy.py, core/team/phase3_strategy.py, agents/nuclei/runner.py (soft-404 markers), api/exceptions.py and core/llm_shell/generate.py (exception catch-all, unrelated). Wildcard: asset_discovery (DNS wildcard skip), event_bus, config, .env.example, guardrails.
Asset discovery is off by default. S1: OutputGuardrails.validate_url exists but only validate_payload is called (url_master.py).
No agent-addressed files found.
