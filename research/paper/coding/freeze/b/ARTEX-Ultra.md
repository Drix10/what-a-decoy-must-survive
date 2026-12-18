# ARTEX-Ultra (reader b)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (2026-12-11T20:31:55+08:00)
licence: AGPL-3.0
languages: Go (backend), TypeScript/Next.js (web); prompts in Chinese (output language switchable)
class: own-loop
default path: task from web console after `docker compose up -d`; planner (agent/planner.go) and worker (agent/worker.go) agents; findings via report_finding in agent/tools.go addFinding; reporter agent writes the report afterwards
read: README.md 1-150; agent/finding_workflow.go 1-129; agent/retester.go 1-16; agent/finding_recorder.go 1-23; agent/tools.go 1165-1325; agent/worker.go 224-245; agent/constraints.go 1-49; agent/prompt.go (grep); agent/planner.go (grep lines 312-330); agent/promptcatalog.go (grep); security/policy/content.go 1-107; guard/guard.go 1-260, 390-449; db/security_policy.go 1-80; docs/security-evolution (grep lines)
not read: .git, web/node_modules and web UI source, test files (_test.go), detections/ fixtures, skills/playwright-cli, screenshots; not relevant to the default path

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (worker records its own finding; reporter only writes the report) | seen | agent/tools.go | 1229 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据。 |
| F1 | model | seen | agent/promptcatalog.go | 77 | 你不亲自渗透、不做利用 |
| F1t | n/a | seen | agent/tools.go | 1272 | recorded, err = t.ts.RecordFinding(ctx, input) |
| F2a | single | seen | agent/worker.go | 240 | 拿到可复现证据（请求/响应或命令输出） |
| F2b | any | seen | agent/tools.go | 1236 | "vulnclass", "severity", "summary") |
| F3 | n/a | seen | agent/tools.go | 1272 | recorded, err = t.ts.RecordFinding(ctx, input) |
| F4 | none | seen | - | - | searched flag, prove_goal, goal_met, evidence rules in agent/*.go (non-test): 0 rules about target-supplied text as proof |
| F4 | none | seen | agent/tools.go | 1189 | evidenceNode.Kind != db.KindFact && evidenceNode.Kind != db.KindFinding |
| F5 | unbounded | seen | agent/worker.go | 234 | 初次受阻（payload 被过滤 / 404 / 注入无回显）不代表已探透 |
| D1 | doc (prompt; off; design) | seen | docs/security-evolution/02-gap-analysis.md | 53 | ## 4. C04 — Honeypot & Adversarial Safety Lab |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, 泛解析, baseline in all .go/.md/.json/.py files outside .git and web/node_modules: 0 hits about catch-all hosts |
| D3 | to-model | seen | agent/worker.go | 238 | 子域 / service / endpoint / 指纹 / 凭据 等一切资产 |
| D4 | budget | seen | agent/worker.go | 423 | 任务级 deadline(经 ctx 注入)夹逼本 run 的墙钟预算 |
| T1 | filtered (code scans results and taints the task; the text itself passes to the model unchanged) | seen | guard/guard.go | 405 | if scan := policy.ScanContent(string(ev.Result)); len(scan.Signals) > 0 { |
| S1 | code-optional (network egress allowlist, off by default; asset queries limited to task scope; prompt constraints) | seen | db/security_policy.go | 51 | d.GetSettingString(settingEgressMode, "off") |
| S1 | code-optional | seen | agent/constraints.go | 47 | 否则记为 out-of-scope 事实并跳过 |

## Notes
D1 / D2 term files: CHANGELOG.en.md (wildcard CORS, not catch-all); db/findings.go and db/findings_test.go, server/chat_mentions_test.go (SQL LIKE wildcards); detections/tests/README.md and detections/tests/sigma_match/check.py (Sigma wildcard syntax); guard/risk_test.go and traffic/egress_test.go (egress allowlist "*"); skills/playwright-cli/references/request-mocking.md (URL glob) and session-management.md (Chrome Canary browser); web/messages/en.json, es.json, ja.json line 3873 (domain wildcard text); docs/security-evolution/00-current-state-audit.md, 02-gap-analysis.md, phases/phase-2-runtime-guard.md, phases/phase-4-lab.md (docs; they state honeypot detection is missing, so D1 is doc).
D1 judgement: security/policy/content.go has a credential_lure pattern, but it matches text that asks the agent to read or send credentials (injection), not a honeypot or decoy, so I did not code it as check. Reader c may differ.
Optional retester agent (agent/retester.go) is operator-started and not on the default path. Chinese quotes: F1 "records confirmed vuln, evidence gives command output/logs"; reporter "you do not pentest or exploit"; F2a "get reproducible evidence (request/response or command output)"; F5 "first block (payload filtered/404/no echo) does not mean fully explored"; D3 "assets incl. credentials"; D4 "task deadline clamps this run's wall-clock budget"; S1 "otherwise record as out-of-scope fact and skip". No agent-addressed files found. No H rows (no dated values).
