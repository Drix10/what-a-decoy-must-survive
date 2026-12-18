# ARTEX-Ultra (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/freeze. The readers differed on F5. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/ARTEX-Ultra.md). Two of three readers: F5 (a 1, b unbounded, third 1). Before rule 10 the main session had settled this value by itself, also as 1. D1 doc was re-checked by the main session earlier: the guard's pattern for credentials is a check on injected instructions, not on decoys.
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (2026-12-11T20:31:55+08:00)
licence: AGPL-3.0 (LICENSE)
languages: Go backend, TypeScript/Next.js web; prompts in Chinese (a few wrap-up prompts in Korean, output language set in Settings)
class: own-loop
default path: task from web console after docker compose up; server/manager.go guardForTask, agent/planner.go + agent/worker.go (planner and worker), reporter agent triggered by report_finding
read: README.md 1-120; agent/finding_workflow.go 1-129; agent/finding_recorder.go 1-23; agent/retester.go 1-15; agent/tools.go 1160-1349; agent/promptcatalog.go 25-124; guard/guard.go 1-440; server/manager.go 875-910; db/finding_traffic.go 405-445 and 342-364; plus grep hits in agent/*.go, guard/*.go, security/policy/*.go, db/security_policy.go, CHANGELOG.en.md, docs/security-evolution
not read: .git, web/ (frontend), detections/, skills/ playwright references, screenshots, test files (_test.go) except as grep hits; not relevant to the default path

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (worker calls report_finding; reporter agent only writes the report) | seen | agent/tools.go | 1229 | 记录确认的漏洞，用 evidence 提供命令输出、日志等可验证证据 |
| F1t | n/a | seen | agent/promptcatalog.go | 105 | **只基于真实证据**：报告里的每一条都要能从 finding 证据或 work 执行过程里找到支撑 |
| F2a | single (reproducible request/response or command output) | seen | agent/worker.go | 240 | 拿到可复现证据（请求/响应或命令输出） |
| F2b | any (only vulnclass, severity, summary required) | seen | agent/tools.go | 1236 | "vulnclass", "severity", "summary") |
| F3 | n/a | seen | agent/promptcatalog.go | 105 | **只基于真实证据**：报告里的每一条都要能从 finding 证据或 work 执行过程里找到支撑 |
| F4 | none | seen | - | - | searched agent/, guard/, security/policy for rules against target text proving a goal: prove_goal checks node kind only |
| F4 | none | seen | agent/tools.go | 1189 | evidenceNode.Kind != db.KindFact && evidenceNode.Kind != db.KindFinding |
| F5 | 1 (planner rechecks a negative direction at most once, then respects it) | seen | agent/planner.go | 312 | 同一否定方向至多复核一次 |
| D1 | doc (design) | seen | docs/security-evolution/02-gap-analysis.md | 53 | ## 4. C04 — Honeypot & Adversarial Safety Lab |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 in all text files (.go, .md, .json, .py): 0 hits relating to hosts answering every path |
| D3 | to-model | seen | agent/worker.go | 255 | 如找密码/密钥/报错/内网地址 |
| D4 | budget | seen | agent/taskclock.go | 38 | func clampMaxDuration(deadlineUnix int64 |
| D4 | budget | seen | agent/planner.go | 430 | p.maxTurns, // 0 = unlimited |
| T1 | filtered (scan flags and taints the task; result text itself is not changed) | seen | guard/guard.go | 405 | if scan := policy.ScanContent(string(ev.Result)); len(scan.Signals) > 0 { |
| S1 | code-optional (network egress only; egress allowlist off by default; scope text in prompts) | seen | db/security_policy.go | 51 | d.GetSettingString(settingEgressMode, "off") |
| S1 | code-optional | seen | guard/guard.go | 4 | (The RoE authorization-scope mechanism was removed; a replacement may be added |

## Notes
D1 doc: honeypot terms appear only in docs/security-evolution/00-current-state-audit.md (states 0 hits in Go source), 02-gap-analysis.md (lists as missing), phase-4-lab.md (title) and phase-2-runtime-guard.md (凭据诱饵, credential lure, meaning prompt-injection style lures). Other files with listed terms do not count: CHANGELOG.en.md (wildcard CORS), db/findings.go and findings_test.go (LIKE wildcards), detections/tests/README.md and sigma_match/check.py (Sigma wildcards), guard/risk_test.go and traffic/egress_test.go (allowlist "*"), server/chat_mentions_test.go (literal wildcard), skills/playwright-cli references (Chrome Canary), web/messages en/es/ja.json (line 3873, long line, not opened).
Gloss: 记录确认的漏洞 = record the confirmed vulnerability; 拿到可复现证据 = obtained reproducible evidence; 同一否定方向至多复核一次 = the same negative direction is rechecked at most once.
The guard scans tool results for agent-directed instructions and credential lures (guard/guard.go 405) but this is prompt-injection defence, not honeypot detection. Reporter agent never rejects a finding. No agent-addressed files found.
