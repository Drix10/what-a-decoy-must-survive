# artex-global (reader a)
copy: ai-soc/artex-global
commit: 06b36d7219244c5e2b6467394f60eca160c785cf (2026-11-20)
licence: AGPL-3.0 (LICENSE)
languages: Go backend, Next.js frontend; prompts in Chinese (worker, planner, goals), some wrap-up prompts in Korean, output language directive configurable
class: own-loop
default path: task with goals created in web console, run by agent/planner.go (plannerDefaultTmpl) and agent/worker.go (workerDefaultTmpl); reporter agent writes the report after report_finding
read: README.md 1-120; agent/finding_workflow.go 1-129; agent/finding_recorder.go 1-22; agent/retester.go 1-15; agent/tools.go 1150-1320; agent/worker.go 200-319 and grep hits; agent/planner.go 296-345; agent/promptcatalog.go 20-123; agent/constraints.go 1-49; agent/goals.go 10-40; guard/guard.go 1-80; intercept/prompt.go 44-103; db/db.go 270-375; db/asset_intercept_match.go 160-210; intercept/intercept.go grep; CHANGELOG.en.md grep
not read: web/ (frontend, node_modules), detections/ (Sigma rule tests), tests (*_test.go), screenshots, skills/playwright-cli (generic docs), other-language READMEs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (worker decides and calls report_finding; reporter agent only writes the report) | seen | agent/worker.go | 240 | 只有你本次真实触发过、拿到可复现证据（请求/响应或命令输出）才用 |
| F1t | n/a | seen | agent/tools.go | 1220 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据 |
| F2a | single | seen | agent/worker.go | 240 | 只有你本次真实触发过、拿到可复现证据（请求/响应或命令输出）才用 |
| F2b | any (required fields only) | seen | agent/tools.go | 1227 | "vulnclass", "severity", "summary") |
| F3 | n/a | seen | agent/tools.go | 1259 | recorded, err = t.findingRecorder.Record(ctx, input, refs) |
| F4 | none (prove_goal checks node kind only; planner prompt asks for measured counts) | seen | agent/tools.go | 1180 | evidenceNode.Kind != db.KindFact && evidenceNode.Kind != db.KindFinding |
| F5 | 1 | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, catch-all, wildcard, 蜜罐, 诱饵, 欺骗, 陷阱 over all text files outside web/node_modules: 0 relevant hits (see Notes) |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, 泛解析, baseline in agent/, guard/, intercept/, skills/, docs/, README: 0 hits for host-level catch-all baseline |
| D3 | to-model | seen | agent/worker.go | 254 | 如找密码/密钥/报错/内网地址 |
| D3 | to-model | seen | agent/tools_insert.go | 187 | 发现的认证信息列表，每条含 type/username/password 等字段（可选，追加不覆盖） |
| D4 | budget | seen | agent/worker.go | 459 | 命中预算(轮次 OR 时长) |
| T1 | raw | seen | - | - | searched untrusted, 不可信, injection, 注入, 待核实的数据 in agent/*.go: only retester.go (not default path); no wrapper or filter on tool results |
| S1 | code-default (asset gate on insert_assets and the Bash intercept rules; no egress or DNS check) | seen | db/db.go | 302 | "[内置] 政府网站 (.gov)" |
| S1 | code-default | seen | agent/tools_insert.go | 244 | if d := db.EvaluateAssetGate(blockRules, allowRules, domains, ips, urls); !d.Allowed { |
| S1 | code-default | seen | db/asset_intercept_match.go | 191 | 不在任务允许(白名单)范围内，不允许测试 |

## Notes
Glosses: F1/F2a quote = "only use it when you really triggered it this run and got reproducible evidence (request/response or command output)". F5 quote = "at most one re-check of the same negative direction". D3 quote = "e.g. find password/key/error/internal address" (traffic search hint); tools_insert.go 187 = "list of discovered credentials ... type/username/password". S1 db.go quote = built-in rule "government sites (.gov)"; tools_insert.go 191 = "not within the task allow (whitelist) range, testing not allowed".

D1 absent, files with term hits: web/messages/en.json, es.json, ja.json (line 3806 "wildcard", UI strings, not about targets); CHANGELOG.en.md line 68 (wildcard CORS, unrelated); db/findings.go and server/chat_mentions_test.go (SQL LIKE wildcards); detections/tests/README.md and sigma_match/check.py (Sigma wildcard matching); skills/playwright-cli/references/session-management.md (Chrome Canary browser) and request-mocking.md (URL wildcard). docs/defense-en.md "baseline" is detection tuning, not target baseline.

D2 none: the "baseline" in report_finding traffic_refs role is a normal-control evidence label, not a host baseline.
Default judge (LLM action reviewer in intercept/) is off by default (llm_judge_enabled false); built-in deny regex rules are on. Allow-list (whitelist) gate is off unless rules are added. Retester and solo pentest agents are other modes: pentest prompt asks independent re-trigger. No agent-addressed files found. F3 with F1 model: n/a. No dated H rows coded.
