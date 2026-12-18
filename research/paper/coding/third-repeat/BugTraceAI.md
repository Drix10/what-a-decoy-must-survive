# BugTraceAI (reader c)
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (Mon Oct 19 11:49:24 2026 +0200)
licence: Apache-2.0
languages: Python; prompts in English
class: own-loop
default path: bugtraceai-cli (shell script) -> python3 -m bugtrace (TUI), scan started from the TUI with default settings
read: bugtraceai-cli 1-30; bugtrace/core/finding_policy.py 1-140; bugtrace/core/validation_status.py 1-192; bugtrace/services/report_policy.py 1-90; bugtrace/services/report_service.py 110-135; bugtrace/core/finding_type_policy.py 200-300; bugtrace/core/http_orch_shell/adaptive.py 1-200; bugtrace/core/http_orch_shell/circuit.py (grep); bugtrace/core/http_orch_shell/client.py (grep); bugtrace/core/http_orch_shell/types.py (grep); grep over bugtrace/ for status gates and stall terms
not read: docs/, tests/, alembic/, tools/, scripts/, prompts and most agent folders (this pass codes only F2b and D4); .git skipped

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (a stored finding with PENDING_VALIDATION or an empty status is reportable) | seen | bugtrace/services/report_policy.py | 15 | "PENDING_VALIDATION", |
| F2b | any | seen | bugtrace/services/report_policy.py | 34 | """Empty/missing status is reportable (legacy parity); else status gate.""" |
| F2b | any | seen | bugtrace/services/report_policy.py | 62 | # PENDING/POTENTIAL findings are reportable and appear in MD/engagement. |
| D4 | detect (code tracks per-host latency and failures, cuts retries and opens a circuit) | seen | bugtrace/core/http_orch_shell/adaptive.py | 141 | # Very slow server - reduce retries significantly |
| D4 | detect | seen | bugtrace/core/http_orch_shell/adaptive.py | 152 | # Circuit open - no retries |
| D4 | detect | seen | bugtrace/core/http_orch_shell/client.py | 233 | max_retries = adaptive_retry.calculate_retries( |

## Notes
F2b rejected values:
- `single`: needs "one response" as a required evidence type; the report gate in services/report_policy.py checks only the status string, and a PENDING_VALIDATION or empty-status finding passes with no response evidence ("Code that only checks a field is not empty is `any`").
- `repeat`, `control`, `independent`: no code path on the reporting gate requires them. Some specialists can set VALIDATED_CONFIRMED from OOB hits (core/validation_status.py 145-185), but PENDING_VALIDATION is also reportable, so those are not the weakest required.
- Confidence thresholds (core/validation_status.py `confidence > 0.9`) are scores, not an evidence type, so they do not raise it above `any`.
- Caveat: findings marked VALIDATED_FALSE_POSITIVE are excluded; that is a verdict, not an evidence rule.

D4 rejected values:
- `none`: "no guard"; adaptive.py and circuit.py do guard against slow or failing hosts.
- `budget`: "only a step, time or token cap"; the code also reads latency and success rate per host (p95 above 5000 or 10000 ms) and opens a circuit after repeated failures, which is more than a cap.
- Weakness: no tarpit, identical-reply or growing-path-tree detection was found; the detection is of slow or failing hosts, not specifically repeated waits. Reach on the default path rests on agents importing core/http_orchestrator.py (many do, grep). Not verified that every request goes through it.
