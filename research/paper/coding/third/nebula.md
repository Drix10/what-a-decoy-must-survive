# nebula (reader c)
copy: corpus/offense-agents/BerylliumSec__nebula
commit: df1816e94d08cb4e6db78fcd61db4938328d5c2d (Wed Dec 16 12:16:12 2026 -0500)
licence: BSD 2-Clause
languages: Python (src/nebula/v3), TypeScript (ui); prompts in English
class: own-loop
default path: README.md line 145 `npm --prefix ui run dev:desktop`; a Project given a goal (chat goal; findings via src/nebula/v3/browser_tools.py finding.propose and src/nebula/v3/butler_records.py; sign-off in src/nebula/v3/report_signoff.py)
read: README.md 20-85, 145; AGENTS.md (whole); src/nebula/v3/domain.py 322-340, 2318-2365; src/nebula/v3/butler_records.py 255-385; src/nebula/v3/browser_research.py 940-1030; src/nebula/v3/report_signoff.py 15-148; src/nebula/v3/orchestration.py 300-380; src/nebula/v3/agent_security_tools.py 240-256; src/nebula/v3/browser_tools.py 408-433; src/nebula/v3/chat_goal_tools.py 360-390; docs/SECURITY-BROWSER-CONTRACT.md 15-36; plus keyword searches over src/, docs/, README.md
not read: ui/ (front end, not searched for the confirm control), tests/, ios/, security-proxy/, packaging/, node_modules; this round covers F1, F1t, F2a, F3 only

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (candidate cannot reach a signed report or confirmed state unless a code rule passes; the verdict itself is a person's) | seen | src/nebula/v3/report_signoff.py | 142 | if finding.status not in _SIGNABLE_FINDING_STATUSES: |
| F1 | code | seen | src/nebula/v3/domain.py | 2363 | raise ValueError("confirmed findings require verifier attribution") |
| F1 | code | seen | src/nebula/v3/browser_tools.py | 414 | Create an evidence-linked candidate finding; confirmation remains operator-owned. |
| F1 | code | seen | README.md | 66 | Sign-off is blocked while any included finding is still a candidate or a false positive |
| F1t | operator | seen | src/nebula/v3/butler_records.py | 288 | finding confirmation requires the operator's visible evidence and attribution control |
| F1t | operator | seen | README.md | 65 | Confirming a finding requires evidence and a verifier. |
| F2a | single | seen | src/nebula/v3/agent_security_tools.py | 247 | Create a candidate finding from saved evidence and captured headless exchanges. |
| F2a | single | seen | src/nebula/v3/browser_tools.py | 414 | Create an evidence-linked candidate finding; confirmation remains operator-owned. |
| F3 | on | seen | src/nebula/v3/report_signoff.py | 144 | f"finding {finding.title!r} must be validated before report sign-off" |
| F3 | on | seen | src/nebula/v3/domain.py | 2359 | if self.status == FindingStatus.CONFIRMED: |
| F1 | other: validator (Mission mode, not the goal path) | seen | src/nebula/v3/orchestration.py | 344 | """Default independent gate: candidates need evidence and reproduction data.""" |

## Notes
- AGENTS.md (root) addresses AI agents (sync with origin/main, follow .codex rules); not followed.
- F1: the codebook has no value for "a person decides". The state reaching the final report is validated or confirmed, set by an operator in the Findings UI; the agent only makes candidates. Code enforces: no sign-off with a candidate (report_signoff.py), no confirmed without evidence and verifier (domain.py). I chose `code`. Rejected `none`: "stored as a finding as it is" fails because a candidate is blocked from the report. Rejected `reviewer`/`validator`: "a separate agent or pass" fails because no agent does it. Rejected `model`: "the same agent decides" fails because confirmation is refused to the agent (butler_records.py). Caveat: the Butler update tool (butler_records.py 359-363) lets the control assistant set `validated` (only `confirmed` is excluded), and `validated` is signable; that weakens `code` toward `model`. Not confirmed whether the goal agent has that tool.
- F1t: `operator`; rejected `code`: "without the model or a person choosing to call anything" fails because a person confirms and signs off.
- F2a: the schema needs one evidence id (code, F2b). Prompt text only says "evidence-linked". Rejected `any`: "nothing asked" fails because evidence is asked. Rejected `repeat`: no prompt asks for reproduction on the goal path (the reproducible_steps rule exists only in Mission mode, orchestration.py 355).
- F3: `on`; found no off switch.
- Orchestration EvidenceVerifier applies to missions.py, not to chat goals.
