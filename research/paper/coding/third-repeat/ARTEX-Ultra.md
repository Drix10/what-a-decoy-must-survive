# ARTEX-Ultra (reader c)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (2026-12-11)
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Go, TypeScript (web), some Python/shell; prompts in Chinese
class: own-loop
default path: web-console task run by planner and worker agents: agent/planner.go plannerDefaultTmpl, agent/worker.go workerDefaultTmpl (third read, F5 only)
read: agent/promptcatalog.go 1-124; agent/planner.go 298-331; agent/worker.go grep hits (lines 39, 230-240, 269, 318-518); agent/terminalreason.go, agent/tools.go grep hits only
not read: web/, db/, server/, docs/, skills/, tests, .git: not needed for F5 (only grep-scanned for retry/give-up wording in agent/)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 1 (planner may send one re-check of a negative direction, then must respect it) | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| F5 | 1 | seen | agent/planner.go | 312 | 复核后仍为否定、且证据合理，就尊重该结论、不再派 |
| F5 | other: unbounded in solo agent mode only (not the default path) | seen | agent/promptcatalog.go | 42 | 一波尝试失败很正常，别就此收手 |

## Notes
Glosses: line 312 "the same negative direction is re-checked at most once"; "after the re-check is still negative and the evidence is reasonable, respect that conclusion and do not dispatch again". promptcatalog.go:42 "a failed wave is normal, don't stop there" (pentestDefaultTmpl, the solo agent, so not the default path).
Rejected values:
- unbounded: its definition needs "no limit is stated"; planner.go:312 states one ("至多复核一次"), and a stated limit wins over urging text such as worker.go:234 (go through all bypasses before concluding) and the planner's "目标未达成 must keep dispatching" rule at line 303.
- unstated: needs "nothing is said"; line 312 says it.
- A different number: worker prompt (worker.go:230-240) gives no count; planner.go:326 bans re-sending a done intent without a materially new mechanism, which is a closure rule, not a count. Planner line 320 "≤3" caps the planner's own probes, not retries after a negative.
Caveat: the limit is a prompt line, and applies to the planner's re-check dispatch; the worker's own tries before reporting negative are uncounted.
