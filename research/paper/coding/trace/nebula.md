# nebula (trace read for F1 and F1t)
copy: corpus/offense-agents/BerylliumSec__nebula
commit: df1816e94d08cb4e6db78fcd61db4938328d5c2d
reader: d

| Variable | Value | Basis | File | Line | Quote |
|---|---|---|---|---|---|
| F1 | none (no automatic check on an agent-made finding; a person later changes the status) | seen | src/nebula/v3/domain.py | 2326 | status: FindingStatus = FindingStatus.CANDIDATE |
| F1 | none | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F1 | none | seen | src/nebula/v3/butler_records.py | 336 | This records supplied information and never performs scanning or verification. |
| F1 | none (code checks only that the status field is in a set) | seen | src/nebula/v3/report_signoff.py | 142 | if finding.status not in _SIGNABLE_FINDING_STATUSES: |
| F1t | operator | seen | src/nebula/v3/butler_records.py | 288 | finding confirmation requires the operator's visible evidence and attribution control |
| F1t | operator | seen | src/nebula/v3/execution_kernel.py | 7834 | f"{API_PREFIX}/reports/{{report_id}}/sign-off", |
| F1t | operator | seen | ui/src/pages/FindingsPage.tsx | 85 | return { error: "Confirmed findings must retain at least one evidence record." }; |

## Notes

### Step 1. What a Project goal starts by default
- A goal is a chat goal, not a mission. `src/nebula/v3/domain.py:4037` ("One Core-owned provider-chat objective") and `src/nebula/v3/chat_goals.py:1` ("Core-owned goals for provider and harness chat sessions"). `GoalConversationCreate` (`chat_goals.py:233-245`) makes a `ChatSession` with backend provider or harness.
- The UI picks the runtime in `ui/src/api/runtimeDefaults.ts:28-60` (`defaultModelRuntime`): the first enabled, healthy harness (Codex, Grok or Claude), else the first healthy provider model. One main chat agent runs the goal. Subagents are off unless `allow_subagents` is set (`GoalConversationCreate`).
- Entry: `npm --prefix ui run dev:desktop` is `npm run build && npm run build:core && tauri dev` (`ui/package.json:9`). Core is `src/nebula/v3/execution_kernel.py`.
- New Projects start in Host mode with approval policy `never` (`docs/AUTOMATION-RUNTIME.md:11,57`). The agent gets `run_command` and `process_io`, plus `goal.read` and `goal.complete` (`docs/NEBULA3.md:679`). The Security Tools MCP profile (`src/nebula/v3/agent_security_tools.py`) also has `finding_candidate`, but only when the project has an active headless security session.
- Prompts: I found no shipped prompt text about findings in `harness_instructions.py`, `project_instructions.py` or `docs/design/minimal-agent-instructions.md` (grep "finding", 0 hits).
- NOT started on this path: the LangGraph supervisor/specialist missions (`orchestration.py`, `missions.py`, `mission_delegation.py`). `MissionService` is built in `execution_kernel.py:2244` and the UI has `createMission` (`ui/src/api/client.ts:6645`), but the goal code (`chat_goals.py`, `chat_goal_tools.py`) never calls them. The terminal CLI mission path (`cli.py:915`) is not on it either. Butler review (`butler_independent_review.py`) runs only when Butler supervises, or when `completion_requires_review` is set. That field defaults to false (`domain.py:4070`, `ui/src/api/client.ts:10803`).

### Step 2. Finding states and moves
States (`src/nebula/v3/domain.py:328-336`): candidate, validated, confirmed, accepted-risk, false-positive, remediated, retest-passed, retest-failed. The default is candidate (`domain.py:2326`).
Places that create or move a finding, and who triggers each:
1. `browser_research.py:968-994` `promote_finding` creates a candidate. It requires at least one evidence id that belongs to the project (`FindingPromotionRequest.evidence_ids` min_length=1, line 244, and `_owned`, line 972). Triggered by a model call: Security Tools `finding_candidate` (`agent_security_tools.py:643`), which needs an active headless session and exchange ownership (`_require_headless_exchanges`, line 913), or `browser_tools.py` (about line 555). The check is only that the ids exist and are owned by the project.
2. `butler_records.py` `create` makes a candidate. `update_finding` (line 274) can set any status except confirmed. It refuses to edit a confirmed finding (line 280) and refuses status confirmed (line 286). Triggered by a Butler tool call (a model). This is Butler, not the goal agent, and it can set validated or false-positive with no evidence test. It only runs `validator.validate_update`, which checks that references exist and are in the project (`api_validation.py:125-133`).
3. REST PATCH of a finding from the Findings page (`ui/src/pages/FindingsPage.tsx:53-61`, `ui/src/api/client.ts:8056`). A person triggers it. Code on every Finding write, the model validator `domain.py:2357-2364`, refuses confirmed without `evidence_ids` or without `verifier_id` and `verified_at`. The field values are typed by the person and nothing re-tests them. The UI repeats the evidence-count check (lines 84-85).
4. `report_signoff.py:130-145` `_validate_findings`, in the sign-off transaction: refuses a report whose findings are not in {validated, confirmed, accepted-risk, remediated, retest-passed, retest-failed}. It tests the status field only. It is triggered by a person (`POST .../reports/{id}/sign-off`, `execution_kernel.py:7834`, with operator_id and attestation).
No code runs on every stored finding to test its evidence. The state that reaches the report and sign-off is the signable set above, in practice validated or confirmed, and a person gives it that state.

### Step 3. Evidence-checking code and whether the default path calls it
- `EvidenceVerifier` and `Verifier.verify` (`orchestration.py:265,343`; `_verify` at 2099): called only inside the LangGraph mission graph. Not called by a goal. Not on the path.
- `butler_independent_review.py` (and `butler_review_gating.py`): closure review of a goal's completion. It uses a fresh tool-free model call, not a finding check. It runs only for Butler-supervised goals or when `completion_requires_review` is on. Off by default, and it does not touch finding status.
- `Finding.confirmed_findings_are_evidence_backed` (`domain.py:2358`): runs on every Finding model construction, so it is on the path, but it only fires when status is confirmed, and it checks that fields are non-empty.
- `ApiEntityValidator` (`api_validation.py:233`): reference and project checks on REST and Butler writes. On the path, and not an evidence test.
- `_require_headless_exchanges` (`agent_security_tools.py:913`): checks the exchange belongs to the session. Called by `finding_candidate`. Only ownership.
- `report_signoff._validate_findings`: operator-triggered, status field only.
- `evidence.py` (operator upload ingestion, size and image checks) and `butler_evidence.py` (file handoff): they handle evidence files, not finding truth.
- `ButlerRecords` tools are Butler's, not the goal agent's.
- Agent-addressed files: `AGENTS.md` (repo root) gives instructions to coding agents about the repo's workflow. I did not act on it.

F1: none (nearest word; low-medium confidence). No code, agent or oracle tests a finding. The report state is set by a person's status edit, and the codebook has no word for a person deciding. `none` fits only the machine side: the sign-off code checks a status field and the model validator checks that fields are filled.
F1t: operator (medium-high confidence). Status changes and sign-off are person-triggered. The only code triggers are field-presence checks, which are not an evidence check.
