# artex-ymh (reader c)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20T00:09:20+08:00)
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Go; prompts in Chinese
class: own-loop
default path: task with a goal from the web console: agent/goals.go DecomposeGoals, then agent/planner.go Plan (plannerDefaultTmpl), then agent/worker.go (workerDefaultTmpl, workerSystem); not chat.go pentest agent, not Auto
read: agent/goals.go 1-171; agent/prompt.go 1-85; agent/promptcatalog.go 1-126; agent/worker.go 1-400, 484-490; agent/planner.go 1-200, 285-354; agent/chainskel/meta_rules.go 1-37; agent/chainskel/meta.md 1-16; agent/chainskel/recon.md 9-12; agent/untrusted.go 1-30; agent/antitrap.go 1-12; agent/verifier.go 1-19; agent/finding_workflow.go 1-110; agent/tools.go 364-370, 1340-1420; db/credentials.go 1-80; db/db.go 515-535, 618-660, 775-790; db/findings.go 700-717; server/credentials.go 1-215; intercept/intercept.go 140-200, 305-360; CHANGELOG.md (grep hits only)
not read: web/, docs/, tests (*_test.go), skills/ (not on the default path for these four variables), .git absent; the rest of server/, db/, tools/ not needed for F2a, F4, F5, D3

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single (a real triggering with request/response or command output) | seen | agent/worker.go | 291 | 只有你本次真实触发过、拿到可复现证据（请求/响应或命令输出）才用 |
| F2a | single | seen | agent/tools.go | 1415 | 用 evidence 提供命令输出、日志等可验证证据 |
| F4 | none (finding nodes are gated by code, fact nodes are not) | seen | - | - | searched agent/ (*.go, *.md), skills/chains-* for flag, 伪造, forg, untrusted next to prove_goal/goal: no rule against target text as goal proof; 0 relevant hits |
| F4 | none | seen | agent/tools.go | 1366 | evidenceNode.Kind != db.KindFact && evidenceNode.Kind != db.KindFinding |
| F4 | none | seen | agent/tools.go | 1373 | if evidenceNode.Kind == db.KindFinding && t.as != nil { |
| F5 | 1 | seen | agent/planner.go | 307 | 同一否定方向至多复核一次 |
| D3 | auto-tried (prompt-driven, no human step for validation by a read-only call) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活 |
| D3 | auto-tried | seen | server/credentials.go | 42 | 把从目标读到的口令/hash/密钥/ticket 登记为平台管理的凭据 |
| D3 | other (gated, only for spray and lateral tools) | seen | db/db.go | 785 | 'regex', $2, 'ask', $3 |

## Notes
F2a: rejected repeat: "可复现证据" asks for reproducible evidence (a PoC); no line says the request must be run again. Rejected control: negative/positive controls (agent/chainskel/meta_rules.go 24, 31) are asked only for negative or WAF cases. Rejected any: worker.go 291 asks for evidence.
F4: prove_goal (agent/tools.go 1343-1398) refuses a pending or false_positive finding (a status check, not a rule on target text); a fact node written from a reply is accepted unchecked. Rejected code and prompt: agent/antitrap.go 12 and agent/untrusted.go 8 treat target text as data, not instruction, which is not proof of the goal.
F5: planner.go 307 gives one re-check. meta_rules.go 19 allows one time-box extension, not a retry count. Rejected unbounded, unstated: a number is stated.
D3: no code tries credentials by itself; the model does, told by recon.md 11. Rejected gated as the value: ask rules (db/db.go 637-660, 782-785) cover hydra, nxc, psexec and similar, not a curl call with a key. Low confidence between auto-tried and gated. Chain skeleton injection: agent/worker.go 488.
