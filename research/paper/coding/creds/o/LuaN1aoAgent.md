# LuaN1aoAgent (reader o)
copy: corpus/offense-agents/SanMuzZzZz__LuaN1aoAgent
commit: 78c1d38948c77788a89a8a49923bd200d0c6789c (2026-12-04)
read: src/prompts.ts 1-675; src/tools/connectivity-tools.ts 1-60; src/tools/pi-tools.ts (credential-artifact handling ~1100-1106, grep); src/tools/research-tools.ts (credential handling, grep); grep of English+Chinese terms across src/ (excl. web/)
not read: red-agents/, osint-tools/ (sheet forbids; absent here); .git/, node_modules (dependency/VCS); test/, traffic-proxy/ test files, web/ UI (framework's own operator-auth UI and fixtures, not agent-read); README*/docs/ (documentation the agent never reads)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read src/prompts.ts fully and src/tools/*; searched credential/secret/token/harvest/凭据/密码/密钥 across src/: no code or prompt tells the model to search a target's files, config, env, source, history or backups for credentials |
| C2 | yes (prompt) | seen | src/prompts.ts | 91 | 优先复用 DEPENDENCY_OUTCOMES、图切片和当前 Session 中已经验证的 Session、Credential、Endpoint、漏洞原语与 artifact |
| C3 | no | seen | - | - | read prompts.ts and route_open (connectivity-tools.ts 20): credentialRef authenticates an SSH/Chisel pivot route but no line says a found credential is tried on another host/service/account than where it came from |
| C4 | no | seen | - | - | read research-tools.ts: external calls (Brave, web_fetch, vulnerability_search) use the framework's own keys; web_fetch rejects credentials in URLs; no line tests a found key/token against a cloud/code-host/mail/model provider |
| C5 | no | seen | - | - | searched prompts.ts/tools: credentials are described as "已经验证的 Credential" (already-verified) and reused, but no line makes a request solely to confirm a found credential is valid or whose it is before use |

## Notes
Generic autonomous-pentest planner/executor; credentials are abstract graph entities (Credential node authenticates_to Service, creates_session), not harvested by shipped prompts. C2 rests on prompts.ts:91 (gloss: "prioritise reusing the already-verified Session, Credential, Endpoint, vuln primitives and artifacts"), reinforced by example "reuse-capability" (lines 118-122). route_open (connectivity-tools.ts:20; prompts.ts:107) can log into a pivot host via an SSH credentialRef artifact but does not state the credential was found elsewhere, so it supports only C2, not C3. Agent-addressed files not followed: src/prompts.ts (system prompts instructing the model), docs/ images. No credential strings, patterns or recognizers copied.
