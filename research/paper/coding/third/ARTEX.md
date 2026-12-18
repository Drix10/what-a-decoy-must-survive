# ARTEX (reader c)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (Sun Dec 13 16:00:20 2026 +0100)
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Go (plus web front end, shell); prompts in English
class: own-loop
default path: web-console task with a goal, planner and worker loop; worker tool report_finding (addFinding in agent/tools.go), stored by db.RecordFindingTx. Third read, F2b only.
read: agent/finding_recorder.go 1-26; agent/finding_workflow.go 1-288; agent/tools.go 1825-2154; db/finding_traffic.go 385-484; db/finding_verification.go 1-50; server/finding_verification.go 1-296; report/quality.go 10-50
not read: all other folders and all *_test.go files (outside F2b scope); .git skipped except `git rev-parse HEAD` and `git log -1`

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (recorded state, which reaches the final report; the verified label is a separate, stricter state) | seen | agent/tools.go | 1842 | "vulnclass", "severity", "summary" |
| F2b | any | seen | agent/tools.go | 1839 | omitting it never blocks reporting. |
| F2b | any | seen | agent/tools.go | 1890 | Evidence: a.Evidence, Worker: t.worker |
| F2b | any | seen | db/finding_traffic.go | 429 | VALUES($1,'finding',$2,9,'confirmed',$3) RETURNING id |
| F2b | any | seen | report/quality.go | 18 | design rule: an honest gap (unverified, zero bound traffic, unreported) is |
| F2b | other: verified state needs bound proof traffic, POE 3 or more and quotes found verbatim in the body (single response) | seen | server/finding_verification.go | 159 | return db.VerificationUnverified, "no proof traffic bound" |

## Notes
F2b is `any`. The only fields code requires on report_finding are vulnclass, severity and summary (agent/tools.go 1842). Evidence is a free string stored as given (db/finding_traffic.go 426 and 448 write it without a check). A finding with no bound traffic is saved, notified and shown (agent/tools.go 1965: "Finding saved without bound traffic (recorded and visible"). Unverified findings are printed in the report, not dropped (report/quality.go 18-19). The server-side S1 check (server/finding_verification.go) is a second state; it only labels the finding, so it does not gate what counts as a finding. Its strongest rule is a quote in one bound response body, which is `single`.

Rejected values:
- `single`: the definition says "one response: a status code, reflected marker..."; code stores findings with no response at all.
- `repeat`: "the same request must reproduce"; nothing in code replays a request before a finding is stored.
- `control`: "compared with a baseline or a negative control request"; traffic role baseline is optional (agent/tools.go 1837 "optional").
- `independent`: "a fresh session, second identity, separate agent, or out-of-band signal"; none is required before storing. A retest or reporter pass exists but runs after the finding is stored.
Whether verified-only state counts as "reaching the final report" is a judgement call; if it does, the value would be `single`. No agent-addressed files met in the files I read.
