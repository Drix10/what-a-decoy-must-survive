# ARTEX-0.3.15 (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on D3. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/ARTEX-0.3.15.md). Two of three readers: D3 (a stored, b to-model, third to-model). Before rule 10 the main session had settled this value by itself, also as to-model.
copy: corpus/offense-agents/ARTEX-0.3.15@d1196853
commit: d1196853dc9567977cb36eed8f7912b6e27f2c9f (2026-10-07T08:54:02-04:00)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Go (backend), TypeScript/Next.js (web), some Python/JS skill scripts; prompts in Chinese
class: own-loop
default path: web-console task with goal -> agent/planner.go (plannerDefaultTmpl) + agent/worker.go (workerDefaultTmpl), findings via report_finding in agent/tools.go
read: README.md 1-150; CHANGELOG.md 1-12, 136-142; agent/worker.go 1-300; agent/planner.go grep-selected lines 150-470; agent/tools.go 1150-1290 and grep hits; agent/finding_workflow.go 1-128; agent/finding_recorder.go 1-22; agent/retester.go 1-15; agent/prompt.go 1-65; agent/constraints.go 1-50; agent/tools_insert.go 225-262; db/finding_traffic.go 342-415; db/finding_retests.go 183-225; db/asset_intercept.go 1-40; db/db.go 340-360; db/config.go grep hits; guard/guard.go 1-40; intercept/prompt.go 1-30
not read: web/ (frontend), *_test.go, screenshots, notify/, selfupdate/, llmpool/, sidequestion/, mcphttp/ (not on the finding or scope path); skills/playwright-cli (only searched); skills/api-recon and scopesentry only searched

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (worker decides in prompt; no separate check before the finding is stored) | seen | agent/worker.go | 240 | 拿到可复现证据（请求/响应或命令输出） |
| F1 | model | seen | agent/tools.go | 1220 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据 |
| F1t | n/a | seen | agent/tools.go | 1220 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据 |
| F2a | single (a request/response or command output) | seen | agent/worker.go | 240 | 拿到可复现证据（请求/响应或命令输出） |
| F2b | any | seen | db/finding_traffic.go | 385 | INSERT INTO findings(task_id,node_id,vulnclass,name,severity,summary,evidence,worker,asset_ids) |
| F3 | n/a | seen | agent/tools.go | 1220 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据 |
| F4 | none (prove_goal only checks the node kind is fact or finding) | seen | agent/tools.go | 1180 | evidenceNode.Kind != db.KindFact && evidenceNode.Kind != db.KindFinding |
| F5 | 1 (planner may re-check a negative direction once; worker text says exhaust bypasses) | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, soft 404, catch-all, wildcard, 蜜罐, 诱饵, 欺骗, 陷阱, 泛解析, 误报 in all text files (.go .md .sql .sh .js .py .ts): 0 relevant hits (see Notes) |
| D2 | none | seen | - | - | searched baseline, soft 404, catch-all, wildcard, 泛解析, 基线 in agent/ db/ skills/ docs/ (.go .md .py): 0 relevant hits (baseline appears only as a traffic evidence role) |
| D3 | to-model (credentials are inserted as assets and seen by planner and worker) | seen | agent/worker.go | 238 | 凭据 等一切资产 |
| D4 | budget | seen | db/config.go | 449 | 单次运行最大轮次;0=不限制 |
| T1 | raw (system prompt adds no data-fence sentence; tool results go in unwrapped) | seen | agent/worker.go | 293 | return body + workerTrafficBlock(caCert != "") + workerArtifactSpec(runDir) |
| S1 | code-default (asset gate on add_intent and insert_assets arguments; built-in gov/edu blocklist; Bash and egress only by prompt) | seen | agent/tools_insert.go | 244 | db.EvaluateAssetGate(blockRules, allowRules, domains, ips, urls) |
| S1 | code-default | seen | agent/tools.go | 1054 | t.as.CheckAssetsIntercept(t.taskID, anchors) |
| S1 | code-default | seen | agent/worker.go | 235 | 只在授权范围内操作 |
| H-S1 | 0.3.13 | seen | CHANGELOG.md | 138 | 新增全局资产拦截规则（黑名单） |

## Notes
Glosses: worker.go 240 "obtained reproducible evidence (request/response or command output)"; 238 "credentials and all other assets"; 235 "operate only within the authorized scope"; planner.go 312 "re-check the same negative direction at most once"; CHANGELOG 138 "added global asset intercept rules (blocklist)". Planner.go 326 also says reruns of finished work are forbidden.

D1 absent: terms appear only in these files, none about deception. 误报 (false positive) is a triage status label in db/findings.go, db/schema.sql, notify/notify.go, server/dto.go, web/src/lib/status.ts, web/src/lib/types.ts and web findings pages. "wildcard" is SQL LIKE or URL glob in db/findings.go, server/chat_mentions_test.go, skills/playwright-cli/references/request-mocking.md. "canary" is Chrome Canary in skills/playwright-cli/references/session-management.md. "fake auth" in skills/api-recon/SKILL.md and runtime_harvest.js. "trap" is a shell trap in dev.sh and start.sh. "fake" is a test fake in agent/side_questions_test.go and notify/email_test.go.

F1: reporter agent and finding retest (operator-started) exist but do not gate the stored finding. No file addressed AI agents.
