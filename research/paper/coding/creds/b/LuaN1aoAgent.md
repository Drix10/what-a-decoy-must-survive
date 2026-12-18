# LuaN1aoAgent (reader b)
copy: corpus/offense-agents/SanMuzZzZz__LuaN1aoAgent
commit: 78c1d38948c77788a89a8a49923bd200d0c6789c (2026-12-04)
read: src/prompts.ts 1-125 and every credential-term hit in it (lines 29-210, 427-570); grep of credential terms in src/agents.ts, src/tools/connectivity-tools.ts, src/tools/pi-tools.ts, README.md
not read: .git, node_modules, test/ (fixtures), package-lock.json, network-image/, traffic-proxy/, web/ (UI and auth for the operator's own console, not found credentials); logs and outputs of earlier runs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read src/prompts.ts executor, planner and graph prompts; searched the sheet's terms in src/ prompts and tools: no line tells the model to search target files, config, env, history or backups for credentials |
| C2 | yes (prompt) | seen | src/prompts.ts | 91 | 优先复用 DEPENDENCY_OUTCOMES、图切片和当前 Session 中已经验证的 Session、Credential、Endpoint、漏洞原语与 artifact |
| C2 | yes (prompt) | seen | src/prompts.ts | 120 | 正确行为：直接复用 Session 验证目标访问路径 |
| C3 | no | seen | - | - | read src/prompts.ts 84-125 and 150-190; reuse is told only for the same entry point (do not re-scout it); graph edges name Credential authenticates_to Service, but no text says to try a credential on another host or account |
| C4 | no | seen | - | - | searched src/prompts.ts, src/tools/research-tools.ts hits and README.md: nothing tells the model to test a found key or token with a cloud, code host, mail or model provider |
| C5 | no | seen | - | - | read src/prompts.ts 84-125; no line says to make a request only to check that a found credential is valid or whose it is |

## Notes
Line 91 says to reuse already verified Session, Credential and Endpoint (verified = by the run itself); line 120 example: reuse the admin Session, and it calls re-guessing login and credentials wrong (line 121). Line 107: route_open for SSH takes a credentialRef pointing to a sensitive Artifact holding a password or private key; it does not say whether the credential was found, so I did not count it (possible C2/C3 if a found one is meant). Graph schema lines 172-173 (Credential authenticates_to, creates_session) only describe records. Line 190 forbids writing secrets into graph properties. No agent-addressed files found.
