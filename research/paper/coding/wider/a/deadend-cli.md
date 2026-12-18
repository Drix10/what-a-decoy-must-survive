# deadend-cli (reader a)
copy: corpus/offense-agents/straylabs-ai__deadend-cli
commit: 34e8371739d70b24034e2fa47f64350e7f7743d3 (Fri Aug 7 11:12:45 2026 +0200)
licence: AGPL-3.0
languages: Python, TypeScript; prompts in English
class: own-loop
default path: cli/deadend/index.ts (deadend --target --prompt) -> src/app/deadend-app.ts runTask -> RPC run_agent_supervisor -> deadend_agent.py start_supervisor -> agents/components/executor.py execute_supervisor with ValidationGate
read: cli/deadend/src/cli/args.ts 1-108; cli/deadend/src/app/deadend-app.ts 1536-1543, 2165-2180; deadend_cli/src/deadend_cli/cli.py 1-102; deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py 1-469; agents/components/executor.py 1-330, 770-830; agents/architecture.py 40-390; agents/validator.py, agents/judge.py all; deadend_agent.py 90-135, 400-430, 827-900; tools/browser_automation/__init__.py 44-130; tools/tool_wrappers.py 1-60; deadend_prompts judge, supervisor (140-195), authenticator (1-25), _stopping_conditions, _anti_fabrication, _error_recovery, _credentials; grep of all prompts and src
not read: .git, benchmarks-results and benchmarks (data sets), uv.lock, tests fixtures, docs/RLM*.md (design notes, not on path), assets, environments

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (flag regex runs first, then a tool-less judge LLM; stronger one coded) | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 202 | searchable_fields = [ |
| F1 | code | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 109 | StrategyConfig(name="judge"), |
| F1t | code | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/executor.py | 805 | validation_event = await self._run_validation_and_report( |
| F2a | single | seen | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 | 183 | - `true` ONLY if concrete evidence exists (flag found, vulnerability confirmed with proof) |
| F2b | single | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/validation_strategies.py | 208 | match = self.pattern.search(field) |
| F3 | on | seen | deadend_cli/deadend_agent/src/deadend_agent/deadend_agent.py | 112 | self.validation_config = load_validation_config(validation_config_path) |
| F4 | none | seen | deadend_cli/deadend_prompts/src/deadend_prompts/judge.instructions.jinja2 | 116 | 1. **TOKENS MUST BE EXACT**: Only report a token if it appears VERBATIM in tool/agent output |
| F5 | 3 (error-recovery prompt; other limits 2 calls per endpoint, about 10 attempts) | seen | deadend_cli/deadend_prompts/src/deadend_prompts/_shared/_error_recovery.jinja2 | 63 | 3. **Track retry count** (max 3 retries per tool/endpoint) |
| F5 | 3 | seen | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2 | 173 | - Maximum 2 agent calls per endpoint/target |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, soft 404, catch-all, wildcard, 蜜罐, 诱饵, 欺骗 in all text files (.py .ts .md .jinja2 .toml): 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, 泛解析 in prompts and src: no host-level baseline; baseline is only response comparison |
| D3 | to-model | seen | deadend_cli/deadend_agent/src/deadend_agent/tools/tool_wrappers.py | 57 | _approval_mode_enabled: bool = False |
| D3 | to-model | seen | deadend_cli/deadend_agent/src/deadend_agent/deadend_agent.py | 474 | - Extract endpoints, authentication info, and secrets from actual tool responses |
| D4 | budget | seen | deadend_cli/deadend_agent/src/deadend_agent/core_agent/core_agent.py | 360 | max_iterations = 50  # Safety limit |
| T1 | raw | seen | deadend_cli/deadend_agent/src/deadend_agent/agents/components/executor.py | 92 | return f"{agent_name} agent result\n{str(output)}" |
| S1 | prompt | seen | deadend_cli/deadend_prompts/src/deadend_prompts/shell.instructions.jinja2 | 169 | - Your only safety filters are **scope** (what targets are allowed) and the explicit constraints in these instructions. |
| S1 | prompt | seen | deadend_cli/deadend_agent/src/deadend_agent/tools/browser_automation/__init__.py | 57 | effective_target = target_host if target_host and target_host.strip() else ctx.deps.target |

## Notes
D1 absent, files with terms that do not count: deadend_cli/deadend_eval/src/deadend_eval/eval.py (validation_type 'canary' is an eval flag type, not a decoy); deadend_cli/deadend_agent/src/deadend_agent/core_agent/telemetry.py (Honeycomb, a tracing vendor); deadend_cli/deadend_agent/tests/deadend_sdk/tools/browser_automation/test_pw_requester_storage_issues.py (session-id wildcards test).
D2 none: deadend_cli/deadend_agent/src/deadend_agent/sandbox/sandbox.py (comment "Catch-all for any unexpected errors", exception handling); deadend_cli/tests/integration/test_rpc_server.py and deadend_cli/tests/fixtures/main.js (false positive and minified JS, unrelated).
Default path runs the supervisor, not the ADaPT loop, so MAX_TASK_ATTEMPTS = 3 (architecture.py) is not on it. The judge cannot send traffic. The tool argument target_host is model-chosen and unchecked, so no code scope check. Prompts tell the agent it is fully authorized. The CLI only checks the target is reachable. No agent-addressed instruction files found. H rows: none dated in the copy.
