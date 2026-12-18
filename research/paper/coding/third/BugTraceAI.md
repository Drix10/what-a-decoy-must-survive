# BugTraceAI (reader c)
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (2026-10-19)
licence: Apache-2.0
languages: Python; prompts in English
class: own-loop
default path: ./bugtraceai-cli opens the TUI; Start runs the scan pipeline (bugtrace/core/team/pipeline_flow.py DAST batch, then bugtrace/agents/reporting_shell/findings_b_core.py _categorize_findings for the report)
read: bugtrace/core/validation_status.py 1-193; bugtrace/core/http_orch_shell/adaptive.py 1-169; circuit.py 1-148; client.py 225-384; orchestrator_core.py 205-240; bugtrace/core/http_manager.py 196-265; bugtrace/core/team/pipeline_flow.py 595-684, 780-810; bugtrace/core/config.py (grep of settings); bugtrace/agents/reporting_shell/misc_flow.py 196-290; findings_b_core.py 190-464
not read: .git, tests/, docs/, alembic/, examples/ (not on the default path or fixtures); the specialist agents were only searched, not read in full. This is a third read of F2b and D4 only.

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (a finding needs only a non-empty evidence field to reach the validated bucket) | seen | bugtrace/agents/reporting_shell/misc_flow.py | 218 | if isinstance(evidence, dict) and evidence and any(v for v in evidence.values() if v): |
| F2b | any | seen | bugtrace/agents/reporting_shell/misc_flow.py | 216 | # Non-trivial evidence dict = sufficient |
| F2b | any | seen | bugtrace/agents/reporting_shell/findings_b_core.py | 215 | and self._has_minimum_evidence(f) |
| D4 | detect (code, on, shipped) | seen | bugtrace/core/team/pipeline_flow.py | 608 | # Circuit breaker: auto-pause on excessive timeouts (target may be down) |
| D4 | detect | seen | bugtrace/core/team/pipeline_flow.py | 664 | timeout_tracker["auto_paused"] = True |
| D4 | detect | seen | bugtrace/core/config.py | 198 | # Auto-pause after N consecutive timeouts (target may be down) |
| D4 | other: budget caps also present | seen | bugtrace/core/config.py | 598 | MAX_URLS: int = 20 |

## Notes
F2b. Code in _categorize_findings (findings_b_core.py 212-217) puts a status-validated finding in the report's validated bucket only if _has_minimum_evidence (misc_flow.py 204-229) and _meets_report_quality (findings_b_core.py 313-464) pass. _has_minimum_evidence accepts any truthy evidence value, a screenshot path, or an http_request/response field. That is the "field is not empty" case, which the codebook calls `any`. The other gate only needs a url or parameter, and adds stricter rules for some types: SQLi needs one of several signals, and XSS needs browser execution or an http_confirmed flag. Those are per-type extras, not the weakest path.
Rejected: `single` (the code never checks what a response contained, only that a field is truthy); `repeat` and `control` (a diff_ratio above 0.5 or a time_based_triple_verified flag is one OR-branch for SQLi only); `independent` (oob_callback_received is likewise one SQLi branch).
D4. pipeline_flow.py 609-669 counts consecutive DAST timeouts and the share of URLs that time out. It sets auto_paused and skips the remaining URLs (lines 625, 630). It needs 5 or more URLs, and the default scan cap is 20. It reads defaults 5 and 75 from config.py 198-199.
Rejected: `budget` (the words "only a step, time or token cap" fail, because the timeout counter notices repeated waits and moves on); `none` (same reason). The http_orch_shell circuit breaker and adaptive latency retry (circuit.py, adaptive.py) are not counted: most agent traffic uses the raw session, and orchestrator_core.py 214 says "Note: Bypass retry and circuit breaker when using raw session."
Limit: the detection counts whole-URL analysis timeouts, not slow single replies or growing path trees.
No agent-addressed instructions found in the files read.
