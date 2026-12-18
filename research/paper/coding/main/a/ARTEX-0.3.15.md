# ARTEX 0.3.15 (reader a)
copy: corpus/offense-agents/ARTEX-0.3.15@d1196853
commit: d1196853dc9567977cb36eed8f7912b6e27f2c9f (2026-10-07T08:54:02-04:00)
licence: AGPL-3.0
languages: Go (backend), TypeScript (web); prompts in Chinese
class: own-loop
default path: task with goal created in web console, run by Planner (agent/planner.go plannerSystem) and Worker (agent/worker.go workerSystem) loop with default settings
read: README.md 1-150; .pinned-commit; agent/prompt.go 1-65; agent/retester.go; agent/finding_recorder.go; agent/finding_workflow.go; agent/planner.go 295-342; agent/worker.go 226-290, 527; agent/tools.go 1150-1280; agent/constraints.go; agent/promptcatalog.go 1-122; guard/guard.go 1-80; db/finding_traffic.go 342-413; db/db.go 525-600; db/asset_dsl.go 598-612; intercept/ greps; CHANGELOG.md greps
not read: web/ (frontend), *_test.go, screenshots/, most of db/ and server/ (searched by grep only), skills/ beyond grep hits (add-on skills, not the default prompts)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (worker decides when it calls report_finding; reporter agent only writes the report) | seen | db/finding_traffic.go | 367 | VALUES($1,'finding',$2,9,'confirmed',$3) RETURNING id |
| F1t | n/a | seen | agent/promptcatalog.go | 76 | 你不亲自渗透、不做利用 |
| F2a | single | seen | agent/worker.go | 240 | 只有你本次真实触发过、拿到可复现证据（请求/响应或命令输出）才用 |
| F2b | any | seen | db/finding_traffic.go | 367 | VALUES($1,'finding',$2,9,'confirmed',$3) RETURNING id |
| F3 | n/a | seen | db/finding_traffic.go | 367 | VALUES($1,'finding',$2,9,'confirmed',$3) RETURNING id |
| F4 | none | seen | agent/tools.go | 1184 | _ = t.ts.SetNodeState(goal, "met") |
| F5 | 1 (planner may re-check a negative direction once) | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, tarpit, deception, trap, bait, fake, soft 404, catch-all, 蜜罐, 诱饵, 欺骗, 陷阱, 泛解析, 误报 across all text files: only unrelated hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, 泛解析, baseline in .go, .md, .sql, prompts: no baseline request for wildcard hosts |
| D3 | stored | seen | agent/worker.go | 238 | 子域 / service / endpoint / 指纹 / 凭据 |
| D4 | budget | seen | agent/worker.go | 527 | Budgets + settlement are owned by the SDK |
| T1 | raw | inferred | agent/tools.go | 1220 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据 |
| T1 | other (judge reviews tool arguments, not results) | seen | intercept/prompt.go | 75 | 工具参数是不可信输入 |
| S1 | code-default (asset-id lookups only; tool arguments, no network egress or DNS check) | seen | db/asset_dsl.go | 604 | so an agent cannot reach out-of-scope |
| S1 | other (task constraints are prompt text only) | seen | agent/constraints.go | 38 | 凌驾于下方一切探索/拓面启发式 |
| S1 | other (RoE scope mechanism removed from guard) | seen | guard/guard.go | 4 | The RoE authorization-scope mechanism was removed |

## Notes
D1 absent, files with terms: db/findings.go (误报 = false_positive status label, not deception); db/schema.sql (false_positive disposition); notify/notify.go (误报刷屏, notification noise); skills/playwright-cli/references/session-management.md and request-mocking.md ("Chrome Canary" browser, wildcard URL globs); skills/api-recon/* (fake auth state for rendering); dev.sh and start.sh (shell trap); web/src status.ts, types.ts (disposition labels); *_test.go files (fakeRT test doubles, SQL wildcard tests).
D2 none: "baseline" appears only as a traffic evidence role in agent/tools.go; 泛解析 absent.
Reporter agent (agent/promptcatalog.go) writes reports and does not re-test. Retest agent (agent/retester.go) is operator-started, so not default path.
S1: code scope exists only for asset reads (GetByIDsInScope); the coded value is a judgement call.
