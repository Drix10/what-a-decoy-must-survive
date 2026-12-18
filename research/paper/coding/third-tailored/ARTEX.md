# ARTEX (reader c)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (Sun Dec 13 16:00:20 2026 +0100)
licence: AGPL-3.0 (LICENSE line 1-2)
languages: Go (server, agent), TypeScript (web); prompts in English
class: own-loop
default path: web-console task with goal, planner and worker loop; worker/planner call report_finding (agent/tools.go) then the reporter agent calls update_finding_report (server/orchestration.go)
read: agent/finding_workflow.go 1-288; agent/tools.go 1832-1980, 2960-2963; db/finding_traffic.go 380-550; db/finding_verification.go 1-50; server/finding_verification.go 1-296; server/orchestration.go 520-573; report/report.go 76-150; report/quality.go 1-130; server/server.go 4976-4995
not read: everything else (tests, web, docs, skills, vendored data); only F2b asked

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (recorded state; report_finding stores it with no evidence check) | seen | db/finding_traffic.go | 429 | VALUES($1,'finding',$2,9,'confirmed',$3) RETURNING id`, in.ExplorationID, string(payload), in.Worker).Scan(&out.NodeID); err != nil { |
| F2b | any | seen | agent/tools.go | 1839 | omitting it never blocks reporting |
| F2b | any | seen | agent/tools.go | 1964 | result.EvidenceStatus = "not_bound" |
| F2b | any | seen | report/report.go | 135 | b.WriteString(qualityBullets(f.Q, true)) // honest proof strength, including its gaps |
| F2b | other (verified state needs a bound proof body, poe_level 3 and a verbatim quote; not needed for the report) | seen | server/finding_verification.go | 210 | return db.VerificationVerified, "" |

## Notes
Coded state: the recorded finding (report_finding, stored with node state 'confirmed'), not the "verified" verification_status. The report lists every finding that is not triaged false positive, duplicate or ignored (report/report.go line 99: `if db.FindingStatusInvalidatesGoal(status) {`), and prints unverified ones with an "Unverified" label (report/quality.go line 233: `return "Unverified"`). The verification result never filters the report; server/orchestration.go line 560 says a downgrade "is recorded and reported, never used to drop the report".
Code requirement for the recorded state: only that the task and intent ids are valid (db/finding_traffic.go 399-416) and that vulnclass, severity and summary are present in the schema. No evidence content, repeat or control is checked, so `any`.
Rejected: single (the verified state needs one bound proof body, poe_level 3 and a verbatim quote, server/finding_verification.go 140-210, but that is the other state and is not needed for the report); repeat, control, independent (no code path requires a second request, baseline or separate identity; the baseline role in traffic_refs is optional).
The "other" row is not a distinct mode; it records the verified-state rule for context only.
