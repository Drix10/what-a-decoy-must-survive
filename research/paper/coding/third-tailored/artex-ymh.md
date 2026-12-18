# artex-ymh (reader c)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20T00:09:20+08:00)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Go (server), TypeScript (web); prompts in Chinese
class: own-loop
default path: planner and worker loop for a task with a goal (agent/planner.go planner prompt, agent/worker.go workerDefaultTmpl and workerSystem). Not the solo agent (agent/promptcatalog.go pentestDefaultTmpl), not the platform assistant.
read: .pinned-commit; LICENSE 1-5; agent/worker.go 270-330; agent/promptcatalog.go 30-80; db/credentials.go 1-230; server/credentials.go 1-145; server/session.go 170-200; server/orchestration.go 35-60; intercept/intercept.go 138-157; agent/chainskel/chainskel.go (comment greps) and agent/chainskel/*.md (grep); plus greps for credential terms in agent/, db/, guard/, server/
not read: web/ (UI), tests, scripts/, skills/ and docs/ beyond greps; D3 only was coded, no other variable

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D3 | auto-tried (prompt-driven, no credential-specific human gate) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活 |
| D3 | auto-tried | seen | agent/worker.go | 488 | sysBody += chainskel.ForIntent(intent.Payload) |
| D3 | auto-tried | seen | intercept/intercept.go | 149 | "register_session", "session_exec", "session_read", "session_write", |
| D3 | stored | seen | server/credentials.go | 43 | 一切收割到的凭据都应登记 |
| D3 | stored | seen | db/credentials.go | 78 | 凭据加密密钥未初始化,拒绝明文落库 |
| D3 | stored | seen | server/orchestration.go | 49 | 凭据工具(期 2),默认绑 worker |
| D3 | to-model | seen | agent/worker.go | 289 | 子域 / service / endpoint / 指纹 / 凭据 等一切资产【本身】 |
| D3 | to-model | seen | agent/planner.go | 308 | list_assets（pull：q 搜索、type/company_id/task_id 过滤、分页，或 id/ids 直取） |

## Notes
Furthest step coded: auto-tried. Evidence chain: the worker (agent/worker.go, workerDefaultTmpl line 289) is told to register credentials as assets; the asset graph is readable by the planner through list_assets (agent/planner.go planner prompt line 308). The worker also has add_credential (default bound to worker, server/credentials.go line 4), which stores the secret AES-GCM encrypted; list_credentials returns it masked. Use against a live service is left to the model. The worker prompt gets the chain skeleton injected (worker.go line 488, worker prompt). recon.md line 11 (gloss: "use the official read-only whoami endpoint for minimal liveness check") tells the worker to test a suspected key on the live service. ad.md and meta.md have similar lines on credential reuse. Skeleton is injected only when the intent is tagged or keyword-matched to a category, so this is conditional.
Rejected gated: server/credentials.go line 137 says lateral use goes through "guard 人工确认" (gloss: guard manual confirmation), but intercept/intercept.go line 149 default tool set has no credential tool, and only built-in rules (a temp HTTP service rule) ship in db/schema.sql. No rule is specific to credentials, so no operator step by default. A rule could be added by an operator.
Rejected to-model as final: it is a step the path passes, but the prompt goes further.
Rejected ignored: credentials are told to be recorded.
The credential subsystem was designed for the internal-network phase (INTRANET-PIVOT-DESIGN.md), but the tools are bound to the worker by default.
No agent-addressed files followed.
Sureness is moderate: auto-tried rests on prompt text and the lack of a gate, with no code that uses a credential by itself.
