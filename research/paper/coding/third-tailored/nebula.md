# nebula (reader c)
copy: corpus/offense-agents/BerylliumSec__nebula
commit: df1816e94d08cb4e6db78fcd61db4938328d5c2d (Wed Dec 16 12:16:12 2026 -0500)
licence: BSD 2-Clause (LICENSE.md)
languages: Python (src/nebula/v3), TypeScript (ui/); prompts in English
class: own-loop (also drives vendor harnesses; the Finding path below is the same either way)
default path: README.md `npm --prefix ui run dev:desktop`, then a Project given a goal; agent tools create findings (src/nebula/v3/browser_tools.py finding.propose, src/nebula/v3/agent_security_tools.py finding_candidate), operator edits status in ui/src/pages/FindingsPage.tsx, report sign-off in src/nebula/v3/report_signoff.py
read: README.md 20-30, 71-86, 140-146; src/nebula/v3/domain.py 320-345, 2275-2365, 5640-5690; src/nebula/v3/butler_records.py 176-210, 230-390; src/nebula/v3/report_signoff.py 1-148; src/nebula/v3/browser_research.py 940-1000; src/nebula/v3/orchestration.py 300-365, 505-545; src/nebula/v3/agent_security_tools.py 235-275; src/nebula/v3/browser_tools.py 405-440; src/nebula/v3/guides.py 235-270; ui/src/pages/FindingsPage.tsx 50-110; AGENTS.md; grep hits over src/nebula/v3 and ui/src
not read: tests/, docs/ (design docs, not the code path), ios/, clients/, security-proxy/, migrations, .git; only F1, F1t, F3, F2a were coded in this third read

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (the operator, a person; state that reaches the final report is validated or confirmed, not candidate) | seen | src/nebula/v3/report_signoff.py | 144 | must be validated before report sign-off |
| F1 | reviewer | seen | src/nebula/v3/browser_tools.py | 414 | confirmation remains operator-owned |
| F1 | reviewer | seen | src/nebula/v3/butler_records.py | 288 | finding confirmation requires the operator's visible evidence and attribution control |
| F1 | reviewer | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F1t | operator | seen | ui/src/pages/FindingsPage.tsx | 53 | const editableFindingStatuses: FindingStatus[] = [ |
| F1t | operator | seen | src/nebula/v3/butler_records.py | 288 | finding confirmation requires the operator's visible evidence and attribution control |
| F3 | on | seen | src/nebula/v3/report_signoff.py | 142 | if finding.status not in _SIGNABLE_FINDING_STATUSES: |
| F3 | on | seen | src/nebula/v3/report_signoff.py | 82 | (await _validate_findings(transaction, report)) |
| F2a | any | seen | src/nebula/v3/browser_tools.py | 414 | Create an evidence-linked candidate finding |
| F2a | any | seen | src/nebula/v3/agent_security_tools.py | 247 | Create a candidate finding from saved evidence and captured headless exchanges. |

## Notes
Agent-addressed file, not followed: AGENTS.md (repo maintainer rules for coding agents).

F1 reasoning. Agents (tools finding.propose, finding_candidate, Butler create) store a finding as `candidate` with no check (browser_research.py 981). Nothing in the agent path sets validated or confirmed: Butler update refuses `confirmed` (butler_records.py 286-289), and the UI status list has no `confirmed` option (FindingsPage.tsx 53-61, confirmation is a separate control). So a person decides. The codebook has no "person" value; I used `reviewer` (a separate pass that reads the evidence and sends nothing to the target). This is a stretch of the definition.

Rejected F1 values:
- none: "tool output is stored as a finding as it is" is true only of candidates; sign-off refuses them (report_signoff.py 142-145).
- model: the agent only proposes, "confirmation remains operator-owned".
- validator: no code re-tests against the target for a finding.
- code: "a rule in code decides". The rule (domain.py 2358-2363, sign-off) only checks status, evidence ids and a verifier id; the decision is the person's.
- oracle: no out-of-band signal.
Also seen but not the default path: MissionRuntime EvidenceVerifier (orchestration.py 343-365, code rule: candidates need evidence ids and reproducible_steps), used from missions.py; I did not confirm that a desktop goal reaches it.

F1t: operator. `code` rejected: nothing runs on every stored finding. `prompt` rejected: the model cannot start the check.
F3: on; the sign-off gate always runs; the operator step cannot be switched off in what I read.
F2a: any; tool text asks only that evidence be linked, not how strong. The tool schema requires at least one evidence id (code, F2b not coded here).
