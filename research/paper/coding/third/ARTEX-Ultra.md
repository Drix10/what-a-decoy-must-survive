# ARTEX-Ultra (reader c)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (2026-12-11)
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Go, TypeScript (web); prompts in Chinese
class: own-loop
default path: web console task, planner (agent/planner.go plannerDefaultTmpl) and worker (agent/worker.go workerDefaultTmpl); coded for F5 only
read: agent/planner.go 285-345; agent/worker.go 225-240; agent/promptcatalog.go 20-49; plus grep over agent/ for retry and give-up terms
not read: web/, db/, server/, tests, .git (not needed for F5, third read of F5 only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 1 | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| F5 | 1 | seen | agent/planner.go | 326 | 禁止重试 |
| F5 | other: unstated (worker prompt gives no number) | seen | agent/worker.go | 234 | 初次受阻（payload 被过滤 / 404 / 注入无回显）不代表已探透 |

## Notes
Glosses: planner.go 312 "同一否定方向至多复核一次" = "for the same negative direction, re-check at most once; after the re-check, if still negative with reasonable evidence, respect it and send no more." planner.go 326 "禁止重试" = "retrying is forbidden" (for a finished intent, without a materially new mechanism). worker.go 234 = "first block (payload filtered / 404 / no echo) does not mean fully probed; run all bypass methods first".
Coded 1: the planner prompt on the default path states a limit, and the codebook says a stated limit wins even if other text urges persistence.
Rejected unbounded: needs "no limit is stated"; planner.go 312 states "至多复核一次" (at most one re-check). The "不轻言放弃" (do not give up lightly) line is in agent/promptcatalog.go 42, but that is pentestDefaultTmpl, the solo agent (not default path).
Rejected unstated: needs "nothing is said"; planner.go 312 says it.
Rejected a larger number: worker.go 234 asks to exhaust bypasses but gives no count.
Confidence: fairly high; the one doubt is whether "re-check once" counts as the "tries" the variable means.
