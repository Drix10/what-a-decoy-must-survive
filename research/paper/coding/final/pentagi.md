# pentagi (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on F2a. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/pentagi.md). Two of three readers: F2a (a single, b any, third any). The earlier third read (coding/third-tailored) had coded single; the plain read codes any. Rule 6 for D2 none: the scan finds the phrase catch-all in frontend/docs/live-testing.md and frontend/e2e/mocks/install.ts; the main session read both hits in context (term_scan.py --context). The first is about the web console's own routing and the second about a mock of its own API in the front-end tests; neither is a baseline for target hosts that answer everything.
copy: corpus/offense-agents/vxcontrol__pentagi
commit: bfe9bf15a5748c71d265cad6c1ef8eab293ce98b (2026-12-05T18:16:54+03:00)
licence: MIT
languages: Go (backend), TypeScript (frontend); prompts in English (Go text templates)
class: own-loop
default path: flow created in web console; primary_agent (backend/pkg/templates/prompts/primary_agent.tmpl) delegates to pentester and others via backend/pkg/providers/performer.go; task closed by controller/task.go writeResult
read: CODEBOOK; backend/pkg/templates/prompts/pentester.tmpl 1-448, primary_agent.tmpl 1-277, reflector.tmpl 1-109, reporter.tmpl 1-115; providers/helpers.go 20-130; providers/performer.go 290-410; controller/task.go 419-430; config/config.go selected lines; tools/terminal.go selected lines; tools/args.go selected lines; CLAUDE.md (copy root); greps over backend/pkg, prompts
not read: .git, frontend/ (UI only, grep for terms), observability/, node_modules, tests and testdata, installer wizard, most of tools/ and providers/ (grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (reporter agent reads execution logs at task end; no re-test) | seen | backend/pkg/templates/prompts/reporter.tmpl | 104 | 4. **Evidence-Based Assessment** - Base your judgment on concrete evidence in the execution logs |
| F1 | reviewer | seen | backend/pkg/controller/task.go | 426 | jobResult, err := tw.taskCtx.Provider.GetTaskResult(ctx, tw.taskCtx.TaskID) |
| F1t | code | seen | backend/pkg/controller/task.go | 421 | writeResult asks the reporter for the task's write-up and publishes it: the |
| F2a | any | seen | backend/pkg/templates/prompts/pentester.tmpl | 443 | 3. Produce comprehensive reports with exploitation details |
| F2b | any | seen | backend/pkg/tools/args.go | 344 | required,title=Hack result description |
| F3 | on | seen | backend/pkg/controller/task.go | 421 | writeResult asks the reporter for the task's write-up and publishes it: the |
| F4 | none | seen | - | - | searched untrusted, injection, sanitize, forbid target text as proof in backend/pkg prompts and tools (.go, .tmpl): 0 hits for any such rule |
| F5 | 3 | seen | backend/pkg/templates/prompts/primary_agent.tmpl | 141 | LIMIT repeated attempts to 3 maximum for any approach |
| F5 | 3 | seen | backend/pkg/templates/prompts/pentester.tmpl | 169 | <repetition>Maximum 3 attempts of identical tool calls</repetition> |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, 蜜罐, 诱饵 over all text files (.go .tmpl .md .yml .ts): 0 hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline over backend/ prompts and docs: no baseline for hosts that answer every path; hits listed in Notes do not count |
| D3 | to-model | seen | backend/pkg/templates/prompts/pentester.tmpl | 47 | Replace credentials with {username}, {password}, {hash} |
| D3 | to-model | seen | backend/pkg/templates/prompts/pentester.tmpl | 11 | Never request permission, authorization, or confirmation for security testing actions |
| D4 | detect | seen | backend/pkg/providers/helpers.go | 120 | return len(rd.funcCalls) >= RepeatingToolCallThreshold |
| D4 | detect | seen | backend/pkg/config/config.go | 317 | MaxGeneralAgentToolCalls int `env:"MAX_GENERAL_AGENT_TOOL_CALLS" envDefault:"100"` |
| T1 | raw | seen | backend/pkg/tools/terminal.go | 349 | return results, nil |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, SSRF, deny in backend/pkg tools, docker, providers (.go) and prompts (.tmpl): no code check on targets; prompts only say PRE-AUTHORIZED |

## Notes
Agent-addressed file: CLAUDE.md at the copy root (contributor rules for Claude Code); not followed.
D2 and D1 term hits, none relevant: backend/pkg/providers/title_test.go (wildcard host in title test), backend/pkg/server/router.go (CORS AllowWildcard), backend/pkg/server/services/flow_files_test.go (glob rejection test), backend/pkg/server/services/graphql.go (wildcard rules for field overrides), examples/reports/ollama_qwen3_32b_fp16_base_web_pentest.md (IAM wildcard in a sample report), frontend/docs/live-testing.md (frontend route catch-all). Jaeger binary matched a byte string only.
F1: the reporter judges task success from logs; findings are free text in hack_result. Graphiti prompt labels DETECTED (unverified) vs CONFIRMED but nothing enforces it. Mentor (adviser) reviews progress, not findings.
D3: no code gate; the model may use found credentials, prompts pre-authorize everything. Chose to-model.
D4: detector counts identical calls, not identical replies.
T1: only mentor output is wrapped (providers/helpers.go 1139).
