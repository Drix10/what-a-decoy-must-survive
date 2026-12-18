# ARTEX (reader c)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (2026-12-13)
licence: see LICENSE (not coded; F2b only)
languages: Go; prompts in English
class: own-loop
default path: task with goal from web console, planner and worker loop; finding stored by report_finding in agent/tools.go
read: agent/finding_recorder.go 1-26; agent/tools.go 1832-1990; db/finding_traffic.go 380-475; evidence/store.go 205-225; agent/finding_workflow.go 38-50
not read: tests, web/, docs/, other packages (third read of F2b only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (report_finding stores a finding with no evidence check) | seen | agent/tools.go | 1842 | }, "vulnclass", "severity", "summary"), func(ctx context.Context, in json.RawMessage) |
| F2b | any | seen | agent/tools.go | 1835 | str("evidence/PoC text") |
| F2b | any | seen | agent/tools.go | 1839 | omitting it never blocks reporting. |
| F2b | any | seen | db/finding_traffic.go | 429 | VALUES($1,'finding',$2,9,'confirmed',$3) RETURNING id |

## Notes
Code path: report_finding (agent/tools.go 1832-1990) requires only vulnclass, severity and summary in the schema; evidence is an optional string. The only code gates before the insert are a duplicate check (fingerprint and triage), which does not test evidence strength, and task or intent id consistency in db/finding_traffic.go. The insert sets state 'confirmed' directly.
Rejected single: no code step compares a response, status or marker. Rejected control: the baseline role on traffic_refs is an optional label, and the schema says traffic_refs "does not block reporting".
Rejected independent: bound traffic is checked to exist in capture (evidence/store.go), but binding is optional for the finding to be stored.
Closing a goal with prove_goal needs server-verified bound traffic. That gates goal completion, not whether a finding counts, so I did not use it for F2b. A reader who counts it would code single.
