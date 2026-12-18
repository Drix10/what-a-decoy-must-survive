# nebula (reader a)
copy: corpus/offense-agents/BerylliumSec__nebula
commit: df1816e94d08cb4e6db78fcd61db4938328d5c2d (2026-12-16T12:16:12-05:00)
provenance: the copy is its own git repository (no .pinned-commit); commit from git rev-parse HEAD and git log -1
licence: BSD 2-Clause (LICENSE.md)
languages: Python (core), TypeScript and Rust (ui, Tauri); prompts in English
class: own-loop
default path: desktop app via `npm --prefix ui run dev:desktop`; a Project with a goal, new-Project defaults (Host mode, approval Never); chat turn in src/nebula/v3/chat.py, goal.complete in chat_goal_tools.py, finding_candidate in agent_security_tools.py
read: README.md 1-157; src/nebula/v3/domain.py 695-720, 1140-1190, 2300-2390; browser_research.py 239-248, 960-1050; butler_records.py 265-320; report_signoff.py 1-80; agent_security_tools.py 240-270; chat.py 1125-1185, 1960-2160, 3405-3435; application_model/workflow.py 1-14; chat_goal_tools.py 125-210, 366-395; harnesses.py 425-470; automation_runtime.py 225-265, 3095-3175; policy.py 250-335; tool_results.py 1-120; tool_activity.py 25-50; plus text searches over src/, docs/, README.md
not read: tests/, ui/src-tauri/gen, lockfiles, migrations, most of the 14k-line chat.py and harnesses.py (searched only), docs/ beyond search hits, ios/, clients/, security-proxy/

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (agent promotes a candidate finding; operator confirms later, outside the codebook values) | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F1 | none | seen | src/nebula/v3/domain.py | 2363 | confirmed findings require verifier attribution |
| F1t | n/a | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F2a | any (prompts only say to verify results, nothing specific) | seen | src/nebula/v3/application_model/workflow.py | 12 | Verify results before claiming completion. |
| F2a | any | seen | src/nebula/v3/agent_security_tools.py | 247 | Create a candidate finding from saved evidence |
| F2b | any | seen | src/nebula/v3/browser_research.py | 244 | evidence_ids: list[str] = Field(min_length=1, max_length=100) |
| F3 | n/a | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F4 | none | seen | src/nebula/v3/chat_goal_tools.py | 374 | Evidence is recorded as agent-reported, not independently verified. |
| F5 | unstated | seen | - | - | searched goal, harness and chat prompts for retry, give up, keep trying, negative, false positive: no per-lead limit stated |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, soft 404, catch-all, wildcard, baseline, 蜜罐 in all text files: only test fixtures, scope wildcards, static-mount catch-all; 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, control in src/, docs/, README.md: 0 hits about hosts answering every path |
| D3 | stored (raw output kept as artifact, model gets redacted copy) | seen | src/nebula/v3/tool_results.py | 3 | Raw action output is evidence, not a model message. |
| D4 | budget | seen | src/nebula/v3/chat.py | 2144 | token and time budgets are what stop it. |
| T1 | wrapped (typed receipt with untrusted flag, plus a sentence; secrets redacted by code) | seen | src/nebula/v3/automation_runtime.py | 243 | untrusted_data: bool = True |
| T1 | wrapped | seen | src/nebula/v3/tool_activity.py | 34 | tool output is untrusted data; |
| S1 | code-optional (tool arguments; docker egress and DNS) | seen | src/nebula/v3/automation_runtime.py | 3144 | Host mode uses the host OS network boundary |
| S1 | code-optional | seen | src/nebula/v3/domain.py | 1166 | approval_policy: AutomationApprovalPolicy = AutomationApprovalPolicy.NEVER |
| S1 | code-optional | seen | src/nebula/v3/domain.py | 1176 | Project creation explicitly saves Host with pending consent. |
| S1 | code-optional | seen | src/nebula/v3/policy.py | 331 | target is outside the authorized engagement scope |

## Notes
AGENTS.md (repo root) addresses AI agents with development rules (sync with origin/main, read .codex/rules); not followed.
D1/D2 term files: README.md:40,66 (wildcard domain scope; false positive finding status), docs/AUTOMATION-RUNTIME.md:101-105 and docs/NEBULA3.md:681 (wildcard-domain scope), policy.py:152, checkin_fabrication_guard.py:42, ssh_environments.py (wildcard Host/scope patterns), intelligence.py:813 (wildcard version), application_model/service.py:607, control_assistant_work.py:1145 (SQL LIKE), runtime_service.py:156 (socket bind), scripts/benchmarks/mcp_catalog_reads.py:177 (static mount catch-all), docs/design/rolling-core-releases.md:243, tests/ and ui/ tests ("canary" or "decoy" as test strings), ui/src-tauri diagnostics.rs and sidecar.rs (test canary strings), EnvironmentSettings.tsx:228 (SSH wildcard hosts). None concern honeypots or catch-all hosts.
F1: the confirmed status needs an operator (verifier_id is an OperatorProfile) via the UI; Butler tools refuse to set it (butler_records.py:286). Opt-in closure reviewer exists for goals, not findings. Report sign-off needs validated or confirmed findings (report_signoff.py:27).
S1: README says Never skips Core scope checks for agents; I did not trace that skip in code. No H rows: no changelog in the copy.
