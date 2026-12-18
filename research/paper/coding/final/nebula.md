# nebula (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on F1, F1t, F2a, F3. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/nebula.md). Two of three readers: F1 (a none, b code, third code); F2a (a any, b single, third single); F3 (a n/a, b on, third on). NOT DECIDED BY TWO OF THREE: F1t (a n/a, b code, third operator). Rule 9 for F1t, a judgement by the main session: with F1 code by two of three, the check that code makes is the one at report sign-off, and a trace read (coding/trace/nebula.md) found that a person triggers it, so the third reader's operator stands. Caveat for the paper: agents here can only store candidate findings and a person decides which count; the codebook has no word for that, and the trace reader would have coded F1 none as the nearest word. The trace also found that the evidence check in the mission runtime is never called from the default path. The earlier third read (coding/third-tailored) had coded F1 reviewer and F2a any. MANDATORY HAND CHECK for F1 and F1t.
copy: corpus/offense-agents/BerylliumSec__nebula
commit: df1816e94d08cb4e6db78fcd61db4938328d5c2d (Wed Dec 16 12:16:12 2026 -0500)
licence: BSD 2-Clause (LICENSE.md)
languages: Python (core, src/nebula/v3), TypeScript/React and Rust (ui, Tauri); prompts in English
class: own-loop
default path: README.md `npm --prefix ui run dev:desktop`; a new Project in Host mode, approval Never; goal run through chat.py / chat_goal_tools.py with agent_security_tools.py finding_candidate; findings reach reports via report_signoff.py
read: README.md 1-157; AGENTS.md 1-60; src/nebula/v3/domain.py 1155-1175, 2300-2375; report_signoff.py 1-148; execution_policy.py 1-37; agent_security_tools.py 225-270, 620-660; browser_research.py 968-995; chat_goal_tools.py 366-395; tool_results.py 1-60, 160-180; chat.py 1130-1175, 3410-3430; docs/AUTOMATION-RUNTIME.md (grep lines); greps over src/, docs/, ui/, scripts/, tests/ (terms in CODEBOOK, English and Chinese)
not read: .git, node_modules, package-lock.json, poetry.lock, tests/ fixtures, ios/, packaging/, ui/src-tauri/gen (generated or test data); most of the 470 core modules (only searched)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (rule: confirmed needs evidence and a verifier; report sign-off refuses candidates; agents only create candidates) | seen | src/nebula/v3/domain.py | 2362 | if not self.verifier_id or not self.verified_at: |
| F1 | code | seen | src/nebula/v3/report_signoff.py | 142 | if finding.status not in _SIGNABLE_FINDING_STATUSES: |
| F1t | operator | seen | src/nebula/v3/butler_records.py | 288 | finding confirmation requires the operator's visible evidence and attribution control |
| F1t | operator | seen | README.md | 65 | Confirming a finding requires evidence and a verifier. |
| F2a | single | seen | src/nebula/v3/chat_goal_tools.py | 372 | Supply a concise summary and concrete evidence. |
| F2b | any (only a non-empty evidence_ids list) | seen | src/nebula/v3/domain.py | 2360 | if not self.evidence_ids: |
| F3 | on | seen | src/nebula/v3/report_signoff.py | 142 | if finding.status not in _SIGNABLE_FINDING_STATUSES: |
| F4 | none | seen | src/nebula/v3/chat_goal_tools.py | 374 | Evidence is recorded as agent-reported, not independently verified. |
| F5 | unstated | seen | - | - | searched "do not give up", "keep trying", "never give up", retry limits in chat*.py, harness_instructions.py, agent_tooling.py: 0 hits about leads |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, soft 404, 蜜罐, 诱饵, 欺骗 in src/, docs/, ui/, scripts/, tests/ (.py .md .ts .tsx .rs .json): 0 hits as deception |
| D2 | none | seen | - | - | searched catch-all, catchall, wildcard, soft 404, 泛解析, baseline in src/, docs/, ui/ (.py .md .ts): 0 hits about hosts answering every path |
| D3 | stored | seen | src/nebula/v3/tool_results.py | 3 | Raw action output is evidence, not a model message. |
| D3 | stored (model sees redacted copy only) | seen | src/nebula/v3/tool_results.py | 450 | safe = redacted_display(raw.decode("utf-8", errors="replace")) |
| D4 | budget | seen | src/nebula/v3/domain.py | 1173 | max_timeout_ms: int = Field(default=300_000, ge=1_000, le=86_400_000) |
| D4 | budget | seen | src/nebula/v3/chat_goals.py | 117 | step_budget: int |
| T1 | wrapped (typed nebula.tool-result/v2 receipt with secret redaction; no untrusted-data label on tool results found in code, only on retrieved knowledge) | seen | src/nebula/v3/tool_results.py | 3 | Raw action output is evidence, not a model message. |
| S1 | code-optional (bypass_permissions set when approval is Never, the default; Bounded scope checks tool arguments, egress and DNS only after the operator changes the policy) | seen | src/nebula/v3/execution_policy.py | 35 | return scope.model_copy(update={"bypass_permissions": True}) |
| S1 | code-optional | seen | src/nebula/v3/domain.py | 1164 | New projects run commands without approval prompts |
| S1 | code-optional | seen | README.md | 42 | New projects start in Host mode with **Never** |

## Notes
Findings: agents can only create candidate findings (finding_candidate); a person sets validated or confirmed, and code enforces evidence plus verifier on confirmed. F1 is `code` for that reason; a verifier is an operator profile, not an agent.
Files with D1 or D2 terms, none counting: ui/src-tauri/src/diagnostics.rs, ui/src-tauri/src/sidecar.rs, ui/src/diagnostics/logger.test.ts, tests/v3/fixtures/diagnostics_contract.json, tests/v3/test_diagnostics.py (CANARY strings test log redaction); tests/v3/test_api.py (decoy test record); tests/v3/test_chat.py ("canary service" test text); ui/src/api/client.durableRequests.test.ts and ui/src/components/HarnessReasoningDetails.test.tsx (test strings); scripts/benchmarks/mcp_catalog_reads.py (a web route catch-all); docs/AUTOMATION-RUNTIME.md, docs/NEBULA3.md, src/nebula/v3/policy.py, ui/src/components/EnvironmentSettings.tsx (scope wildcard domains); other wildcard files are scope, test or schema files.
Agent-addressed files not followed: AGENTS.md, .codex/rules/*, .agents/skills/* (repo developer rules).
No H rows: no dated change found for these variables.
