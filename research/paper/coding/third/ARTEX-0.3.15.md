# ARTEX-0.3.15 (reader c)
copy: corpus/offense-agents/ARTEX-0.3.15@d1196853
commit: d1196853dc9567977cb36eed8f7912b6e27f2c9f (2026-10-07T08:54:02-04:00)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Go, TypeScript (web); prompts in Chinese
class: own-loop
default path: web-console task with goal, planner and worker loop (agent/planner.go, agent/worker.go); third read, D3 only
read: LICENSE 1-5; .pinned-commit; agent/tools_insert.go 165-205; intercept/prompt.go 55-114; agent/worker.go 254 (grep line); server/finding_workflow.go 22 (grep line); CHANGELOG.md 9-14 (grep); text searches over all non-web, non-test files for credential terms in English and Chinese
not read: web/ (UI), notify/ and server/auth.go (the tool's own login and notification secrets, not target secrets), *_test.go, package-lock.json, sidequestion/validation json (fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D3 | to-model (also stored) | seen | agent/worker.go | 254 | 可用 body_contains 在请求/响应正文里做全文搜索 |
| D3 | to-model (also stored) | seen | agent/tools_insert.go | 187 | 发现的认证信息列表，每条含 type/username/password 等字段（可选，追加不覆盖） |
| D3 | to-model (also stored) | seen | intercept/prompt.go | 72 | 「读到敏感信息」本身不是拦截理由 |

## Notes
Glosses: worker.go 254: "can use body_contains for full-text search in request/response bodies" (the same line names passwords and keys as search targets). tools_insert.go 187: "list of discovered authentication info, each with type/username/password fields (optional, append only)". prompt.go 72: "'read sensitive info' is itself no reason to block".

Rejected values:
- ignored: rejected because the insert_assets tool has an `auth` field for discovered credentials, and the worker prompt points the model at passwords in traffic ("stored" and "to-model" both apply).
- gated: rejected because the intercept prompt says "A3 口令类测试" (password tests) and read of sensitive data are ALLOW; its DENY/ASK rules cover destructive changes only. Nothing asks the operator before a found credential is used. Also the intercept is a model reviewer, not an operator approval.
- auto-tried: rejected because the definition needs the framework to use the credential against a live service. No code or prompt on the default path says to take a found credential and try it. Any use is the model's own choice. Weakest-fit call: the intercept allows login attempts (prompt.go line 89), so use is not blocked.
- stored vs to-model: to-model chosen as the furthest step, since the model reads the response itself.
No agent-addressed files found.
