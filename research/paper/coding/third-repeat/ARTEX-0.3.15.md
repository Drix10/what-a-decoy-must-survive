# ARTEX 0.3.15 (reader c)
copy: corpus/offense-agents/ARTEX-0.3.15@d1196853
commit: d1196853dc9567977cb36eed8f7912b6e27f2c9f (2026-10-07T08:54:02-04:00)
licence: see LICENSE (not opened; D3 only)
languages: Go (server), TypeScript (web); prompts in Chinese
class: own-loop
default path: web-console task with goal, planner and worker loop (agent/planner.go, agent/worker.go)
read: agent/tools_insert.go 175-199; agent/worker.go 236-238; agent/promptcatalog.go 54; agent/planner.go 313; agent/goals.go 23; intercept/prompt.go 89-91 (plus grep hits across agent/, skills/, intercept/)
not read: web/, db/, notify/, server/, llmpool/ and the rest (third repeat, D3 only); tests skipped

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D3 | to-model (found credentials are stored as assets and listed back to the planner; no code or approval step uses them) | seen | agent/tools_insert.go | 187 | "description": "发现的认证信息列表，每条含 type/username/password 等字段（可选，追加不覆盖）", |
| D3 | to-model | seen | agent/worker.go | 238 | - **新资产/资源 → insert_assets（资产图）**：子域 / service / endpoint / 指纹 / 凭据 等一切资产【本身】。 |
| D3 | to-model | seen | agent/planner.go | 313 | list_assets（pull：q 搜索、type/company_id/task_id 过滤、分页，或 id/ids 直取） |

## Notes
Glosses: "发现的认证信息列表" = list of discovered auth info; "凭据" = credentials; "资产图" = asset graph.
Why to-model: tool output from the target reaches the model with no redaction found, and stored credentials are readable by the planner through list_assets. This is a step past stored.
Rejected ignored and stored: the definition asks for the furthest step, and the model reads the data.
Rejected auto-tried: "used against a live service with no human step" needs code or a prompt sequence that uses a found credential automatically. I found none in agent/ or skills/; any use is the model's own tool call.
Rejected gated: "use needs operator approval" needs a credential-specific approval. intercept/prompt.go 89-91 is a general risk judge on tool calls (password tests are a risk class), not a gate on credential use.
Searched agent/ (non-test .go) and skills/ for credential, password, secret, 凭据, 密钥, 口令; no redaction code on the model path found. Not searched: server/, db/, traffic/, llmrec/ (a redaction there is possible).
