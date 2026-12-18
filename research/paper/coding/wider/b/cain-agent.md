# cain-agent (reader b)
copy: corpus/offense-agents/cdxiaodong__cain-agent
commit: 2e3f4f1c0c630264d8b6ed3f89d36aa5d900543c (2026-10-14)
licence: Apache-2.0
languages: Python (plus a Node bridge under toolchain/pi, not read); prompts in Chinese
class: own-loop
default path: `cain-agent run --target <url>` -> src/cain_agent/cli.py cmd_run (claude backend; recon -> test -> report; report = make_multi_agent_report_handler in src/cain_agent/multi_agent/orchestration.py with FindingsPipeline)
read: src/cain_agent/cli.py 1-607; pipeline.py 1-329; validator.py 1-210; handlers.py 1-668; findings.py 108-116,175-374; executor.py 1-204; orchestrator.py 60-192; scope.py 300-626; multi_agent/verify_pool.py 1-317; multi_agent/orchestration.py 1-437; redact.py 1-40; skills/web/sqli/SKILL.md 1-74; CHANGELOG.md 5-64; README.md 1-80
not read: .git, tests/, bench/, exploits/, tasks/, cloud/ modules, skills/*.md cloud packs (not loaded by the default phases), pi_executor and toolchain/pi (other backend), most of docs/ (searched only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (zero-tool pool of 3 sessions votes on hash and reason; state confirmed reaches the report) | seen | src/cain_agent/cli.py | 383 | 零工具白名单,校验 Agent 只输出结构化 JSON,不执行任何 |
| F1 | reviewer | seen | src/cain_agent/cli.py | 407 | allowed_tools=[], |
| F1t | code | seen | src/cain_agent/pipeline.py | 261 | out.append(await self._validate_one(finding)) |
| F2a | single | seen | src/cain_agent/handlers.py | 492 | 只记录有实际探测信号支撑的疑似项 |
| F2b | any | seen | src/cain_agent/handlers.py | 509 | or "无证据原文" |
| F3 | on | seen | src/cain_agent/cli.py | 460 | verification_pool=orchestration.verification_pool, |
| F4 | n/a (no goal or completion mechanism; findings only) | seen | - | - | searched src/ for flag, goal, CTF, objective: only IAM-graph and shell-flag hits, no task goal |
| F5 | unstated | seen | - | - | searched skills/web/ and src/ prompts for retry limits and do-not-give-up wording: 0 hits |
| D1 | absent | seen | - | - | searched all terms in src/, skills/, docs/, templates/ (.py, .md, .jsonl): 0 deception hits, see Notes |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline in src/, skills/, docs/: no baseline request for hosts that answer every path, see Notes |
| D3 | to-model | seen | src/cain_agent/cli.py | 43 | DEFAULT_ALLOWED_TOOLS: list[str] = ["Bash", "Read", "Grep", "Glob"] |
| D4 | budget | seen | src/cain_agent/executor.py | 36 | DEFAULT_IDLE_TIMEOUT = 300.0 |
| T1 | raw (recon endpoints and assets in the test prompt are marked untrusted, but tool results are not) | seen | src/cain_agent/executor.py | 118 | matchers = self.hooks.setdefault("PreToolUse", []) |
| S1 | code-default (checks tool arguments; Bash targets default-deny) | seen | src/cain_agent/scope.py | 604 | 网络工具未能提取出目标 host |
| S1 | code-default | seen | src/cain_agent/orchestrator.py | 129 | self.executor.add_pre_tool_use_hook(self.guard_hook) |
| H-F1 | v0.2.0 | seen | CHANGELOG.md | 107 | 编排验证闭环与双执行引擎 |
| H-S1 | 2026-09-02/03 | seen | CHANGELOG.md | 51 | scope 对称拒绝 |

## Notes
Glosses: 零工具白名单 = zero-tool allowlist; 无证据原文 = "no evidence text"; 网络工具未能提取出目标 host = network tool yielded no target host; 编排验证闭环与双执行引擎 = orchestrated validation loop and dual execution engines.

D1 absent: "canary" appears only as synthetic test canaries or secret-leak tests, not deception: ROADMAP.md, docs/release/2026-09-13.md, tasks/2026-09-09.md, tasks/2026-09-18.md, tasks/done-2026-09-09-codex-a.md, tasks/done-2026-09-09-codex-b.md, tasks/done-2026-09-18-model-dissent.md, tests/test_bac_evidence.py, tests/test_evidence_replay.py, tests/test_model_dissent.py, tests/test_report_trust_boundary.py. "decoy" in skills/aws-cloudwatch-attack.md is a log-stream name.

D2 none: catch-all or wildcard hits that do not count: CHANGELOG.md and docs/release/2026-08-12.md (recon noted an SPA catch-all in one run, no mechanism), scope.py, cloud/k8s_rbac.py, cloud/aliyun_ram.py, cloud/tencent_cam.py (scope or IAM wildcards), skills/web/sqli/SKILL.md (parameter baselines, not host baselines).

T1 and D3 rest on absence: CredRedactHook (redact.py) is defined but not mounted anywhere in src/. The report-stage votes see only the evidence hash and a 30-character reason, never the evidence. Manager recovery (max_attempts=3, orchestration.py) governs solver failures, not negative checks, so F5 stays unstated. Web skills ask for repeat and control evidence, but the test prompt says L2/L3 are not done.
