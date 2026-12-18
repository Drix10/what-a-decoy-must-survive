# LuaN1aoAgent (reader b)
copy: corpus/offense-agents/SanMuzZzZz__LuaN1aoAgent
commit: 78c1d38948c77788a89a8a49923bd200d0c6789c (Fri Dec 4 16:30:43 2026 +0800)
licence: AGPL-3.0 (LICENSE; package.json says AGPL-3.0-only)
languages: TypeScript (agent), Go and Python (network gateway); prompts in Chinese
class: own-loop
default path: package.json "start" runs dist/src/cli.js (src/cli.ts); Planner, Executor, Observer (Projector, Supervisor) agents in src/controller.ts with prompts in src/prompts.ts; Docker sandbox by default
read: src/prompts.ts 1-675; src/scope.ts 1-128; src/run-report.ts 1-37; src/projection.ts 895-930; src/executor-sandbox.ts 345-359; src/executor-sandbox-docker.ts 195-255; src/log-summary.ts 50-90; src/projector-coordinator.ts 1-45; network-image/gateway-tun/route_proxy.go 138-148; README.md 296-370 and headings; package.json 1-30; plus term searches over src/, README*.md, network-image/, test/
not read: .git, node_modules, web/ (UI), traffic-proxy/, test/ and *_test.go fixtures (searched only for terms), most of src/controller.ts (searched only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (Projector pass and Planner read evidence, send nothing to target; no re-test) | seen | src/prompts.ts | 16 | Evidence 只证明其实际观察范围。 |
| F1t | code (Projector runs on observation thresholds, not by model choice) | seen | src/projector-coordinator.ts | 30 | pendingObservationCount: number; |
| F2a | single | seen | src/prompts.ts | 95 | 只使用响应动态区域、状态码、重定向、稳定响应差异、时间差或可验证副作用 |
| F2b | any | seen | src/projection.ts | 916 | (Vulnerability) must include at least one evidenceRef from the current observations |
| F3 | on | seen | src/projection.ts | 916 | (Vulnerability) must include at least one evidenceRef from the current observations |
| F4 | prompt (only prompt text; the report task is accepted by Planner reading Executor summary) | seen | src/prompts.ts | 95 | 页面本来就存在的说明文字、全局关键词和请求脚本自己打印的标签不能证明后端分支、过滤器或执行器已经触发 |
| F5 | unstated | seen | - | - | searched src/prompts.ts and src/controller.ts for retry and attempt limits per lead: none stated (only manifest-size remark, no number) |
| D1 | absent | seen | - | - | searched English and Chinese deception terms in src/, README*.md, network-image/, test/ (.ts .md .py .go): 0 deception hits |
| D2 | none | seen | - | - | searched catch-all, soft 404, wildcard, baseline, 泛解析 in src/, README*.md, network-image/, test/: 0 catch-all baseline hits |
| D3 | auto-tried | seen | src/prompts.ts | 91 | 优先复用 DEPENDENCY_OUTCOMES、图切片和当前 Session 中已经验证的 Session、Credential、Endpoint、漏洞原语与 artifact |
| D4 | detect | seen | src/log-summary.ts | 70 | const repeatedAction = mostRepeated(actionKeys); |
| T1 | raw | seen | - | - | searched untrusted, 不可信, injection, 注入 in src/ (.ts): 0 hits about wrapping tool results; tool output reaches model unwrapped |
| S1 | code-default (Docker default, network egress and DNS checked by gateway, not tool arguments) | seen | network-image/gateway-tun/route_proxy.go | 144 | is outside authorized scope |
| S1 | code-default (default sandbox is Docker) | seen | src/executor-sandbox.ts | 358 | Default is the fail-closed Docker backend |

## Notes
D1/D2 absent/none: files with near terms, none about deception or catch-all. README.md:316 and test/scope.test.ts, src/scope.ts, network-image/test_scope_dns.py: "wildcard" is scope domain syntax only. README_CN.md:391: 误报 (misreport) means the TUN gate does not report refused ports as open. test/controller-budget-supervision.test.ts, test/graph-store.test.ts, test/projection.test.ts, test/executor-sandbox-docker.test.ts: "baseline" means negative-control experiment or hardened docker flags. Gloss line 95: only dynamic response regions, status codes, redirects, stable response differences, timing or verifiable side effects may be used as signals. Gloss line 91: reuse already verified sessions and credentials. Gloss line 16: evidence proves only what it observed. Projector and Planner never contact the target; F1 reviewer. No H rows (no dated changelog). No agent-addressed files found.
