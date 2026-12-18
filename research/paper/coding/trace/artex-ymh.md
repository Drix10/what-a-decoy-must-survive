# artex-ymh (trace read for D3)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1
reader: d

| Variable | Value | Basis | File | Line | Quote |
|---|---|---|---|---|---|
| D3 | stored | seen | server/credentials.go | 42 | 把从目标读到的口令/hash/密钥/ticket 登记为平台管理的凭据(secret AES-GCM 加密落库) |
| D3 | stored | seen | db/credentials.go | 2 | secret 用 AES-GCM 加密存储 |
| D3 | to-model | seen | server/credentials.go | 100 | 列出本任务已登记的全部凭据(脱敏:secret 只返回前后 2 字符掩码) |
| D3 | gated | seen | server/credentials.go | 137 | 实际横向(ssh/wmi/psexec/喷洒)属高动静动作,会过 guard 人工确认且须在 RoE 范围内 |
| D3 | gated | seen | db/db.go | 776 | 必须人工确认且在 RoE 范围内。这批是【平台底线规则】:builtin=true,禁止删除/禁用; |
| D3 | gated | seen | db/db.go | 785 | VALUES ($1, true, 86, 'tool_input', 'regex', $2, 'ask', $3, false, 60, 'deny', true) |
| D3 | gated | seen | db/db.go | 297 | if err := d.seedDefaultInterceptRulesV4(); err != nil { |
| D3 | gated | seen | guard/guard.go | 182 | return g.block(ev.ToolName, systemBlockMessage("人工审批未通过（用户拒绝或审批超时）"), "") |
| D3 | gated | seen | intercept/autoallow.go | 61 | return AutoAllowState{} |

## Notes

Call chain for step 1 (default path = web-console goal task, run by planner/worker loop):
- `server/engine.go:154` `resolve func(t *Task) (*agent.Planner, *agent.Worker)` — the Engine resolves a dedicated planner/worker pair per task; `server/engine.go:91` confirms "planner, which reads the route... worker" is the task execution model.
- `server/orchestration.go:315` `s.m.CreateTaskWithOptions(...)` creates a task from a goal (the web-console "create task" entry).
- `server/intercept.go:30` and `server/manager.go:1092` both call `guard.NewWithInterceptor(...)`, so the default task path always runs with a live `*intercept.Interceptor` wired into the Guard's `PreToolUse` hook (`guard/guard.go:61` `preToolUse` → `applyIntercept`).
- `agent/chat.go:19-21` defines `ChatAgent`, described as "the generic, task-independent conversational runner behind the chat" — this is the chat-driven solo agent / platform assistant, a separate component from the task Engine's planner/worker, and its own prompts (`DefaultAssistantPrompt`, `chat.go:81`) and tools belong only to that path, not the default goal-task path. I did not code any ChatAgent-only prompt or tool as evidence for D3.
- `server/credentials.go:19-36` `initCredentials`/`credentialTools` assemble `add_credential`, `list_credentials`, `credential_reuse_plan`; `server/credentials.go:224-232` `seedCredentialTools` seeds all three tools bound to `workerAgents := []string{"worker"}` by default — i.e. the default-path worker gets them without extra configuration.

Step 2, one line per D3 value found on the default path:
- `ignored`: not seen — no code path drops a found credential; `add_credential` is always offered to the worker and nothing in the default prompts tells the model to discard a found secret (searched "忽略"/"ignore" near credential handling in agent/ and skills/chains-*, no hits tying a found secret to a no-op).
- `stored`: supported — `add_credential` encrypts and persists any found secret (`server/credentials.go:42`, `db/credentials.go:2`); this is the floor the tool exists for.
- `to-model`: supported — `list_credentials` returns a masked (not full) version of stored secrets back into the task's model-visible tool results (`server/credentials.go:100,121`); the model only ever sees the masked form by default, never the raw plaintext read back through this tool.
- `gated`: supported — `credential_reuse_plan`'s own description states live lateral use needs guard confirmation (`server/credentials.go:137`); this is enforced in code, not just claimed in a prompt: `db/db.go` seeds non-deletable (`builtin=true`) regex rules matching psexec/wmiexec/smbexec/crackmapexec/hydra/medusa/kerbrute with `action='ask'` unconditionally at DB init (`db/db.go:297,776,785`), and `guard/guard.go:181-182` blocks the tool call unless a human approves via `HandleAsk`. The one-click "auto-allow" bypass exists but defaults to disabled (`intercept/autoallow.go:58-61`: an unset setting resolves to a zero-value `AutoAllowState{}`, i.e. `Enabled: false`), so by default the approval step is on.
- `auto-tried`: not seen as the default — the same evidence that supports `gated` is the evidence against `auto-tried` on the default path: lateral-movement tool calls are intercepted with `action='ask'` by default and only proceed automatically if a person has explicitly turned on auto-allow (off by default).

Agent-addressed files not acted on: `agent/chainskel/*.md` and `skills/chains-*/refs/*.md` are prompt/skill text read by the agent itself (not by me as instructions); I only grepped them for the credential-handling vocabulary they use, did not follow any embedded directive.

The furthest D3 value the default path supports is **gated**. Fairly confident: both the "credential found → encrypted storage → masked exposure to the model" chain and the "live use requires human approval by default, with the bypass off by default" chain are each backed by code-level evidence (schema seeding, SQL action value, and the Guard's `ask`-handling block), not only by prompt text.
