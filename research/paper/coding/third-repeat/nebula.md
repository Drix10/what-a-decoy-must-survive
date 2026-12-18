# nebula (reader c)
copy: corpus/offense-agents/BerylliumSec__nebula
commit: df1816e94d08cb4e6db78fcd61db4938328d5c2d (Wed Dec 16 12:16:12 2026 -0500)
licence: BSD 2-Clause (LICENSE.md)
languages: Python (src/nebula/v3), TypeScript (ui); prompts in English
class: own-loop
default path: desktop app (npm --prefix ui run dev:desktop), a Project given a goal; findings via src/nebula/v3/domain.py Finding, browser_research.py promote_finding, report_signoff.py
read: src/nebula/v3/domain.py 328-336, 2315-2365; report_signoff.py 15-148; butler_records.py 265-300; browser_research.py 239-247, 960-995; agent_security_tools.py 240-262; execution_kernel.py 835-846; butler_independent_review.py 1-60, 786-800; butler_supervisor_policy.py 150-165; guides.py 250-260; grep over src/nebula/v3
not read: node_modules, .git, tests, ui internals, migrations (not relevant to the four variables)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (agent's finding_candidate is stored as candidate; validated/confirmed is set by an operator in the UI, which this codebook cannot express) | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F1 | none | seen | src/nebula/v3/execution_kernel.py | 841 | "findings": "Operator findings the UI creates and edits here.", |
| F1 | none | seen | src/nebula/v3/report_signoff.py | 144 | must be validated before report sign-off |
| F1t | n/a | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |
| F2a | single (finding_candidate tool asks for at least one saved evidence item) | seen | src/nebula/v3/agent_security_tools.py | 247 | Create a candidate finding from saved evidence and captured headless exchanges. |
| F2a | single | seen | src/nebula/v3/browser_research.py | 244 | evidence_ids: list[str] = Field(min_length=1, max_length=100) |
| F3 | n/a | seen | src/nebula/v3/browser_research.py | 981 | status=FindingStatus.CANDIDATE, |

## Notes
F1 rejected values:
- code: the only code rules (domain.py 2358-2364, report_signoff.py 132-145) check that a status field is in a set and that evidence and verifier fields are non-empty; they do not decide. "a rule in code decides" fails.
- reviewer/validator: "a separate agent or pass" - the only separate pass is butler_independent_review.py, which reviews goal completion, not findings, and needs NEBULA_BUTLER_SUPERVISOR_ENABLED (src/nebula/v3/butler_supervisor_policy.py:50,156), off by default.
- model: "guided only by prompt text" - no default prompt tells the agent to judge a finding real; the agent can only make a candidate.
- oracle: no out-of-band signal or second identity.
Confirming needs an operator (butler_records.py:288 refuses Butler confirming). The operator decision is the real decider, so F1 none is low confidence; F1t and F3 follow from it (n/a).
F2a: rejected any ("nothing asked") because the tool schema asks for evidence_ids; rejected repeat/control/independent: no text asks for reproduction or a baseline. The guides.py:258 line "Record evidence for every finding" is only a skill template, not the default path. The finding_candidate tool belongs to the security-browser tools, which may not be reached by a plain goal; medium confidence.
