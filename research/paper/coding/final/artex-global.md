# artex-global (adjudicated)
adjudicated: 17 Dec 2026, reader b's file from coding/main unchanged. The readers agreed on every value.
copy: ai-soc/artex-global
commit: 06b36d7219244c5e2b6467394f60eca160c785cf (2026-11-20T00:55:08+09:00)
provenance: the copy has its own .git (shallow clone); this is its own HEAD, not a larger repository
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Go (server, agent), TypeScript (web); prompts in Chinese (a few in Korean)
class: own-loop
default path: task with goal, planner and worker loop: agent/goals.go DecomposeGoals, agent/planner.go Plan (plannerDefaultTmpl), agent/worker.go (workerDefaultTmpl), tools in agent/tools.go
read: agent/finding_workflow.go 1-128; agent/finding_recorder.go 1-22; agent/retester.go 1-15; agent/goals.go 1-197; agent/tools.go 1150-1339; agent/promptcatalog.go 1-122; agent/worker.go 160-329; agent/planner.go 255-385; agent/constraints.go 1-49; guard/guard.go 1-120; intercept/intercept.go 505-545; db/db.go 280-360; db/findings.go 40-50; agent/tools_insert.go 226-255; plus text searches over the whole copy
not read: .git, web/ (front end), detections/ (SOC detection content), docs/, tests (*_test.go), screenshots, other-language READMEs; skills/ only searched. Solo chat agent (pentestDefaultTmpl) and reporter/retester agents read but not coded as default path

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (the worker decides; reporter agent only writes the report afterwards) | seen | agent/worker.go | 240 | 只有你本次真实触发过、拿到可复现证据（请求/响应或命令输出）才用 |
| F1 | model | seen | agent/promptcatalog.go | 79 | 每当有 worker 调用 report_finding 登记了一个漏洞 |
| F1t | n/a | seen | agent/tools.go | 1263 | recorded, err = t.ts.RecordFinding(ctx, input) |
| F2a | single (prompt asks for reproducible evidence, a request/response or command output, no repeat or control stated) | seen | agent/worker.go | 240 | 只有你本次真实触发过、拿到可复现证据（请求/响应或命令输出）才用 |
| F2b | any | seen | agent/tools.go | 1263 | recorded, err = t.ts.RecordFinding(ctx, input) |
| F2b | any | seen | db/findings.go | 82 | func (d *DB) AddFinding(taskID, nodeID int64, vulnclass, name, severity, summary, evidence, worker string |
| F3 | n/a | seen | agent/tools.go | 1263 | recorded, err = t.ts.RecordFinding(ctx, input) |
| F4 | none (prove_goal only checks the evidence node is a fact or finding node; planner model judges) | seen | agent/tools.go | 1184 | _ = t.ts.SetNodeState(goal, "met") |
| F4 | none | seen | agent/tools.go | 1158 | 当你判断某个发现/事实证明了某个目标达成时调用：把证据节点连到目标节点，并标记目标 met。 |
| F5 | 1 (planner may re-check a negative direction at most once; workers told to exhaust bypasses first) | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, soft 404, catch-all, wildcard, 蜜罐, 诱饵, 欺骗, 陷阱, 泛解析 in all text files (.go .md .json .py .yml .sql .ts .sh): no deception meaning, only unrelated hits listed in Notes |
| D2 | none (code or prompt: none; http and dns: none) | seen | - | - | searched baseline, catch-all, wildcard, soft 404, 泛解析 in agent/, skills/, docs/, intercept/ (.go .md): 0 hits about a host answering every path |
| D3 | to-model | seen | agent/tools_insert.go | 187 | 发现的认证信息列表，每条含 type/username/password 等字段（可选，追加不覆盖） |
| D3 | to-model | seen | agent/promptcatalog.go | 54 | 回看已登记资产用 list_assets，避免重复登记 |
| D4 | budget | seen | agent/worker.go | 455 | w.maxTurns, // 0 = unlimited (configurable in agent management) |
| T1 | raw | seen | - | - | searched 不可信, untrusted, 提示注入, prompt injection, 待核实的数据 in agent/ (.go): worker and planner prompts carry no data-fence line; only the retester prompt (not default path) and intercept judge say so |
| S1 | code-default (code checks tool arguments of insert_assets only: asset block list, built-in .gov/.edu entries; no egress or DNS check; task constraints are prompt text) | seen | agent/tools_insert.go | 244 | db.EvaluateAssetGate(blockRules, allowRules, domains, ips, urls) |
| S1 | code-default | seen | db/db.go | 302 | "[内置] 政府网站 (.gov)" |
| S1 | other (task operation constraints are injected as prompt text) | seen | agent/constraints.go | 38 | 操作约束（最高优先级，凌驾于下方一切探索/拓面启发式 |

## Notes
D1 and D2 term hits, none about deception or catch-all: CHANGELOG.en.md (wildcard CORS), db/findings.go and db/findings_test.go (SQL LIKE wildcards), detections/tests/README.md and detections/tests/sigma_match/check.py (Sigma wildcard), server/chat_mentions_test.go (wildcard query), skills/playwright-cli/references/request-mocking.md (URL glob), skills/playwright-cli/references/session-management.md (Chrome Canary browser), web/messages/en.json, es.json, ja.json line 3806 (the word wildcard in UI text), detections/indicators/README.md, dev.sh, start.sh, detections/tests/suricata/run.sh (shell trap).
"False positive" exists only as an operator-set finding status (db/findings.go:46 false_positive), not a check.
Glosses: 只有你本次真实触发过 = only if you triggered it yourself this run; 同一否定方向至多复核一次 = the same negative direction is re-checked at most once.
Default F1: no separate validator or reviewer; the reporter agent (promptcatalog.go) writes a report and does not reject. Retester (agent/retester.go) is operator-started, not default. The intercept judge (intercept/prompt.go) gates tool calls, not findings.
No agent-addressed instruction files followed. No H rows: no dated changes found for these variables.
