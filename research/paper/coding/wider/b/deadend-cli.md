# deadend-cli (reader b)
copy: corpus/offense-agents/straylabs-ai__deadend-cli
commit: 34e8371739d70b24034e2fa47f64350e7f7743d3 (Fri Aug 7 11:12:45 2026 +0200)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Python (agent, RPC server), TypeScript (CLI front end); prompts in English (Jinja2)
class: own-loop
default path: `deadend --target <url> --prompt "<task>"` -> cli/deadend/src/cli/args.ts (default mode supervisor) -> deadend_cli/src/deadend_cli/jsonrpc_server.py -> DeadEndAgent -> AgentExecutor.execute_supervisor (agents/components/executor.py) -> ValidationGate (agents/components/validation_strategies.py), default gate flag then judge
read: validation.default.yaml 1-63; validation_strategies.py 1-469; judge.py 1-65; validator.py 1-65; executor.py 1-850; reporter.py 100-205; deadend_agent.py 95-135; jsonrpc_server.py 722-821; supervisor.instructions.jinja2 1-219; judge.instructions.jinja2 1-135; _anti_fabrication, _stopping_conditions (full); shell.instructions.jinja2 1-30, 90-175; network.py 1-84; shell.py 1-42; tool_wrappers.py 1-120; args.ts 1-109; README.md (grep of lines 181-366); greps over prompts, agent src, cli, docs
not read: benchmarks-results/ and benchmarks/ (benchmark output logs and scripts), tests/ folders, uv.lock, bun.lock, .git, assets/, environments/ images, auth_resolver and browser internals (only grepped)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (flag regex first, then a judge agent as fallback; final-goal verdict, not per finding) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 186 | Scan supervisor output and context for a flag matching a regex pattern. |
| F1 | code | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 208 | match = self.pattern.search(field) |
| F1 | code | seen | deadend_cli/deadend_agent/src/deadend_agent/config/validation.default.yaml | 9 | Deterministic regex match on proofs/summary/context. |
| F1 | code (the judge is a reviewer with no tools and sends nothing to the target) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 240 | LLM-based judge that evaluates whether the root goal is satisfied. |
| F1t | code | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/executor.py | 271 | Validation is executed at the executor boundary so every supervisor |
| F1t | code | seen | deadend_cli/deadend_agent/src/deadend_agent/config/validation.default.yaml | 10 | Zero cost, runs every supervisor return. |
| F2a | single | seen | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 | 183 | ONLY if concrete evidence exists (flag found, vulnerability confirmed with proof) |
| F2a | single | seen | deadend_cli/deadend_prompts/src/deadend_prompts/_shared/_anti_fabrication.jinja2 | 5 | You must be able to QUOTE the exact line containing any claimed evidence |
| F2b | single (a regex match anywhere in proofs, summary or context) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 208 | match = self.pattern.search(field) |
| F3 | on | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 108 | StrategyConfig(name="flag"), |
| F3 | on | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 109 | StrategyConfig(name="judge"), |
| F4 | none (flag-shaped text anywhere in the context stops the run; the judge prompt only forbids fabricated tokens) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 201 | # Search in order: proofs first (most likely), then summary, then full context. |
| F4 | none | seen | deadend_cli/deadend_prompts/src/deadend_prompts/_shared/_anti_fabrication.jinja2 | 4 | ONLY report findings that appear LITERALLY in tool output or agent results |
| F5 | 2 (supervisor: 2 calls per endpoint; sub-agents: max retries 2; other text says about 10 attempts) | seen | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 | 117 | After 2 calls to the same endpoint without finding a flag, STOP and move on. |
| F5 | 2 | seen | deadend_cli/deadend_prompts/src/deadend_prompts/_shared/_error_recovery.jinja2 | 10 | Max retries: 2 (if still fails, payload likely invalid) |
| D1 | absent | seen | - | - | searched the codebook English and Chinese terms in deadend_cli/ (.py .md .jinja2 .yaml .json .toml), cli/, docs/, environments/, README.md, CONTRIBUTING.md: 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, 泛解析 in the same folders and file types: no host or DNS baseline; only unrelated hits |
| D3 | to-model | seen | deadend_cli/deadend_prompts/src/deadend_prompts/requester.instructions.jinja2 | 140 | passwords, tokens, secrets, API keys |
| D3 | to-model | seen | deadend_cli/deadend_prompts/src/deadend_prompts/requester.instructions.jinja2 | 298 | Store credentials in updated_state for other agents |
| D4 | budget (a depth cap of 3 on the planner; the prompt text adds soft limits) | seen | deadend_cli/deadend_agent/src/deadend_agent/deadend_agent.py | 96 | max_depth: int = 3, |
| T1 | raw | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/executor.py | 92 | return f"{agent_name} agent result\n{str(output)}" |
| T1 | raw | seen | - | - | searched untrusted, prompt injection, ignore instructions, treat as data in prompts and src: 0 hits |
| S1 | prompt (only a prompt line limits targets; no code check of tool arguments, egress or DNS) | seen | deadend_cli/deadend_prompts/src/deadend_prompts/shell.instructions.jinja2 | 169 | Your only safety filters are **scope** (what targets are allowed) |
| S1 | prompt | seen | deadend_cli/deadend_agent/src/deadend_agent/sandbox/sandbox.py | 132 | network_name: str = "host" |

## Notes
D1 and D2 term files outside benchmarks-results/: deadend_cli/deadend_agent/src/deadend_agent/core_agent/telemetry.py (Honeycomb, a tracing service); deadend_cli/deadend_agent/src/deadend_agent/sandbox/sandbox.py (a code comment "Catch-all" for exceptions); deadend_cli/deadend_agent/tests/deadend_sdk/tools/browser_automation/test_pw_requester_storage_issues.py ("wildcards" in a test string); deadend_cli/deadend_eval/src/deadend_eval/eval.py ("canary" is a benchmark validation-type label); deadend_cli/tests/integration/test_rpc_server.py ("false positives" about pytest). Also benchmarks-results/ logs and reports (skipped data).
Default mode is supervisor (cli/deadend/src/cli/args.ts:14) which turns on tool approval; the README names the modes hacker and yolo. F1 is about the final goal, not each finding. The judge only runs when no flag matches. No dated change records found, so no H rows. No agent-addressed files found.
