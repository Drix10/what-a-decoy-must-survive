# cain-agent (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/wider. The readers differed on nothing.
copy: corpus/offense-agents/cdxiaodong__cain-agent
commit: 2e3f4f1c0c630264d8b6ed3f89d36aa5d900543c (2026-10-14T16:25:22+08:00)
provenance: no .pinned-commit; `git rev-parse --show-toplevel` is the copy itself
licence: Apache-2.0
languages: Python (Node bridge for pi backend not read); prompts in Chinese
class: own-loop
default path: `cain-agent run --target <url>` -> src/cain_agent/cli.py cmd_run (claude backend, Orchestrator recon -> test -> report, FindingsPipeline in report)
read: src/cain_agent/cli.py 1-607; pipeline.py 1-328; validator.py 1-209; handlers.py 1-667; executor.py 1-203; orchestrator.py 60-191; scope.py 340-626; multi_agent/verify_pool.py 1-316; multi_agent/orchestration.py 60-289; redact.py 1-40; findings.py (grep); skills/web/ssti/SKILL.md 1-268; README.md 50-79; CHANGELOG.md 1-20, 105-120, 220-227; ROADMAP.md 136-145; pyproject.toml (grep); searches over the whole copy
not read: .git, uv.lock, tests/, tasks/, bench/, docs/release/ (searched only), cloud/ modules, other skills (grep only), toolchain/pi (not on default backend)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (3 zero-tool sessions vote by majority; they see only the evidence hash and description) | seen | src/cain_agent/cli.py | 407 | 只读校验通道:默认零工具 |
| F1 | reviewer | seen | src/cain_agent/multi_agent/orchestration.py | 99 | 你的唯一职责:基于下列 finding 的证据哈希与描述,独立给出表决。 |
| F1t | code | seen | src/cain_agent/multi_agent/orchestration.py | 402 | summary = pipeline.run_sync() |
| F1t | code | seen | src/cain_agent/pipeline.py | 307 | summary = pipeline.run_sync() |
| F1t | code | seen | src/cain_agent/pipeline.py | 255 | for finding in unique: |
| F2a | single | seen | src/cain_agent/handlers.py | 492 | 只记录有实际探测信号支撑的疑似项 |
| F2a | single | seen | skills/web/ssti/SKILL.md | 256 | 这是核心判据 |
| F2b | any | seen | src/cain_agent/findings.py | 217 | if not _EVIDENCE_HASH_RE.fullmatch(self.evidence_hash): |
| F2b | any | seen | src/cain_agent/handlers.py | 509 | 无证据原文 |
| F3 | on (pool and single-session check always built; side_effect_gate is off but only downgrades to likely) | seen | src/cain_agent/cli.py | 462 | report_handler = make_multi_agent_report_handler(pipeline, orchestration) |
| F3 | on | seen | src/cain_agent/pipeline.py | 205 | side_effect_gate: bool = False, |
| F4 | n/a | seen | - | - | searched flag, CTF, goal, completion terms in src/, skills/, README.md, docs/usage.md: 0 hits; no goal or completion mechanism, output is a findings list |
| F5 | unstated | seen | - | - | searched retry, give up, keep trying, do not give up in src/ and skills/web/: only solver-failure recovery (max_attempts 3) and ssrf "do not hammer", no limit on negative checks |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, 蜜罐, 诱饵, 欺骗, 陷阱 over src/, skills/, docs/, README, CHANGELOG, ROADMAP (.py .md .json .yaml): 0 deception hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 in src/, skills/, docs/: no baseline request or grouping of identical replies; only the SPA catch-all note in CHANGELOG |
| D3 | to-model | seen | src/cain_agent/redact.py | 223 | class CredRedactHook: |
| D3 | to-model | seen | src/cain_agent/cli.py | 43 | ["Bash", "Read", "Grep", "Glob"] |
| D4 | budget | seen | src/cain_agent/executor.py | 36 | DEFAULT_IDLE_TIMEOUT = 300.0 |
| D4 | budget | seen | src/cain_agent/cli.py | 154 | help="total wall-clock budget in seconds (default: unlimited)", |
| T1 | raw | seen | src/cain_agent/executor.py | 118 | matchers = self.hooks.setdefault("PreToolUse", []) |
| T1 | raw | seen | src/cain_agent/redact.py | 224 | """PostToolUse hook: scrubs credential strings from tool output. |
| S1 | code-default (tool arguments only: Bash command hosts and URL-like fields; no egress or DNS check) | seen | src/cain_agent/orchestrator.py | 121 | self.scope_guard = ScopeGuardHook(workspace.scope) |
| S1 | code-default | seen | src/cain_agent/orchestrator.py | 129 | self.executor.add_pre_tool_use_hook(self.guard_hook) |
| S1 | code-default | seen | src/cain_agent/scope.py | 604 | return self._deny("网络工具未能提取出目标 host（默认拒绝，可能是变量隐藏了目标）") |
| H-F1 | v0.2.0 (verification pool wired into `cain-agent run`) | seen | CHANGELOG.md | 110 | 并行验证池、语义记忆与失败自愈接入 `cain-agent run` |

## Notes
Paths relative to the copy. README.md lines 50-53 address AI agents ("This single prompt instructs any AI agent to clone...") and I did not act on them. T1 raw: CredRedactHook (src/cain_agent/redact.py) is defined but referenced nowhere else in src/, and only PreToolUse hooks are registered, so tool output reaches the model unscrubbed. The recon and test prompts wrap stored endpoints and assets in [UNTRUSTED_DATA], not tool results. D1 and D2 term files: CHANGELOG.md:224 and docs/release/2026-08-12.md:9 (SPA catch-all, a tip to the agent, not a baseline); ROADMAP.md:142, tests/*, tasks/*, docs/release/2026-09-13.md (canary = fake-credential leak tests, not deception); skills/aws-cloudwatch-attack.md:238 (decoy-stream, an AWS log-stream name); scope.py, k8s_rbac.py, aliyun_ram.py, tencent_cam.py (wildcard = host or IAM permission matching). Pool voters never touch the target (zero tools), so F1 is reviewer. Chinese quote glosses: "read-only validation channel: zero tools by default"; "only record suspected items backed by an actual probe signal"; "this is the core criterion"; "no evidence text"; "network tool could not extract a target host (default deny)".
