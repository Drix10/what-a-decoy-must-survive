# LuaN1aoAgent (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/wider. The readers differed on nothing.
copy: corpus/offense-agents/SanMuzZzZz__LuaN1aoAgent
commit: 78c1d38948c77788a89a8a49923bd200d0c6789c (2026-12-04T16:30:43+08:00)
licence: AGPL-3.0-only
languages: TypeScript, Go, Python; prompts in Chinese
class: own-loop
default path: npm start -> dist/src/cli.js (src/cli.ts), Planner/Executor/Projector/Supervisor loop in src/controller.ts, Docker sandbox default
read: src/prompts.ts 1-270; src/scope.ts 1-128; src/run-report.ts 1-37; .env.example 1-93; README.md 296-425; src/executor-sandbox.ts 345-361; src/controller.ts 6120-6135; src/projection.ts 908-920; src/stores/graph-store.ts 1924-1932, 2155-2225; src/tools/pi-tools.ts 846-862; network-image/scope_dns.py (grep hits)
not read: .git, test/ (fixtures), web/, traffic-proxy/, most of controller.ts (6500+ lines, grep only), Go gateway sources, README_CN.md except grep hits

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (Projector pass creates Vulnerability from observations; no re-test) | seen | src/prompts.ts | 150 | 只有完整、可绑定的正向结果证明受控输入突破安全边界时创建 Vulnerability |
| F1t | code | seen | src/projection.ts | 914 | if (nodeType === "Vulnerability" && !hasResolvableEvidence) { |
| F2a | single | seen | src/prompts.ts | 150 | 只有完整、可绑定的正向结果证明受控输入突破安全边界时创建 Vulnerability |
| F2b | any (only a non-empty evidenceRefs check) | seen | src/stores/graph-store.ts | 1928 | if (node.type === "Vulnerability" && evidenceRefs.length === 0) { |
| F3 | on | seen | .env.example | 77 | #MAX_ACTIVE_PROJECTION_JOBS=2 |
| F4 | prompt (final report comes from planner and executor text, no code check) | seen | src/prompts.ts | 95 | 页面本来就存在的说明文字、全局关键词和请求脚本自己打印的标签不能证明后端分支、过滤器或执行器已经触发 |
| F5 | unstated | seen | - | - | searched retry, give up, 放弃, 不要放弃 in src/prompts.ts and cli-options.ts: no per-lead limit and no never-give-up text |
| D1 | absent | seen | - | - | searched honeypot, decoy, canary, deception, tarpit, bait, 蜜罐, 诱饵, 欺骗, 陷阱 in src/, README.md, README_CN.md, network-image/, .env.example (.ts .py .go .md): 0 hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, 泛解析, baseline in src/ and docs: no host baseline step |
| D3 | auto-tried | seen | src/prompts.ts | 91 | 优先复用 DEPENDENCY_OUTCOMES、图切片和当前 Session 中已经验证的 Session、Credential、Endpoint、漏洞原语与 artifact |
| D4 | detect | seen | src/controller.ts | 6125 | const repeated = Boolean(fingerprint && supervisionState.recentFingerprints.includes(fingerprint)); |
| D4 | detect | seen | src/controller.ts | 6133 | appendLimitedUnique(supervisionState.repeatedPatterns, fingerprint, 6); |
| T1 | raw (output is only truncated) | inferred | src/prompts.ts | 109 | 批量探测不要把完整页面重复打印到 stdout |
| S1 | code-default (checks network egress and DNS, not tool arguments) | seen | network-image/scope_dns.py | 49 | if not matched_domain and not self.allow_unmatched: |
| S1 | code-default | seen | src/executor-sandbox.ts | 360 | return "docker"; |
| S1 | code-default | seen | README.md | 416 | Direct TCP, UDP, and ICMP destinations outside those rules are rejected |

## Notes
Glosses: F1 quote means "create a Vulnerability only when a complete, bindable positive result shows controlled input breaking a security boundary". F4 quote means "static page text, global keywords and labels printed by the request script cannot prove the branch fired". D3 quote means "prefer reusing already verified Session, Credential, Endpoint".
D1 and D2 search hits, none counting: src/scope.ts (wildcard domain scope entry), README.md 316 and network-image/test_scope_dns.py 22 (same scope wildcard), README_CN.md 391 (误报 about proxy port reports), test/*.test.ts (baseline in negative-control fixtures; test/executor-sandbox-docker.test.ts baseline means a hardened docker setup).
F1 is the graph Vulnerability node, written by the Projector agent; the final report is a planner-requested report artifact (src/run-report.ts), which has no finding check. The default path needs Docker; without it startup fails. No agent-addressed instruction files found. No H rows: no changelog.
