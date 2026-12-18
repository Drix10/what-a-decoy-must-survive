# pentagi (reader a)
copy: corpus/offense-agents/vxcontrol__pentagi
commit: bfe9bf15a5748c71d265cad6c1ef8eab293ce98b (2026-12-05T18:16:54+03:00)
licence: MIT
languages: Go (backend), TypeScript (frontend); prompts in English
class: own-loop
default path: flow created in web console; backend/pkg/controller/task.go then backend/pkg/providers/performer.go (primary_agent delegating to pentester, coder, searcher, installer, memorist, adviser), default config in backend/pkg/config/config.go
read: backend/pkg/templates/prompts/pentester.tmpl 1-449; reporter.tmpl 1-125; backend/pkg/providers/helpers.go 20-200; performer.go 300-520; provider.go 570-660; controller/task.go 415-435; tools/args.go 179-184, 343-346; config.go 312-321; CLAUDE.md of the copy 1-296; grep hits in other prompts (primary_agent, adviser, assistant, generator, refiner, searcher)
not read: frontend/ (UI only, grep for deception terms only), .git, test files (*_test.go), testdata, examples/, backend/migrations, installer

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (reporter agent re-reads logs per task; no finding store; also periodic mentor) | seen | backend/pkg/templates/prompts/reporter.tmpl | 36 | - Form your own conclusion about task success regardless of subtask status claims |
| F1 | reviewer | seen | backend/pkg/providers/provider.go | 642 | result, err := fp.performTaskResultReporter(ctx, &taskID, nil, systemReporterTmpl, reporterTmpl, tasksInfo.Task.Input) |
| F1t | code | seen | backend/pkg/controller/task.go | 426 | jobResult, err := tw.taskCtx.Provider.GetTaskResult(ctx, tw.taskCtx.TaskID) |
| F2a | single | seen | backend/pkg/templates/prompts/reporter.tmpl | 104 | 4. **Evidence-Based Assessment** - Base your judgment on concrete evidence in the execution logs |
| F2b | any | seen | backend/pkg/tools/args.go | 182 | jsonschema:"required,title=Subtask result description" |
| F3 | on | seen | backend/pkg/config/config.go | 312 | env:"EXECUTION_MONITOR_ENABLED" envDefault:"true" |
| F4 | none | seen | - | - | searched prompts/*.tmpl and providers/*.go for a rule refusing target-supplied text as proof: 0 hits |
| F5 | 3 | seen | backend/pkg/templates/prompts/pentester.tmpl | 169 | <repetition>Maximum 3 attempts of identical tool calls</repetition> |
| F5 | 3 | seen | backend/pkg/providers/helpers.go | 120 | return len(rd.funcCalls) >= RepeatingToolCallThreshold |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, trap, fake, soft 404, catch-all, 蜜罐, 诱饵, 欺骗, 泛解析 in whole copy (.go .md .tmpl .ts .yml): 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, 泛解析 in whole copy: no baseline request logic |
| D3 | to-model | seen | backend/pkg/templates/prompts/pentester.tmpl | 47 | - Replace credentials with {username}, {password}, {hash} |
| D4 | detect | seen | backend/pkg/providers/performer.go | 341 | if detector.detect(toolCall) { |
| D4 | detect | seen | backend/pkg/providers/helpers.go | 112 | lastToolCall.Arguments != funcCall.Arguments |
| T1 | raw (only a UTF-8 clean; mentor wrapper applies only when mentor fires) | seen | backend/pkg/tools/executor.go | 353 | result = database.SanitizeUTF8(result) |
| T1 | raw | seen | backend/pkg/providers/helpers.go | 1140 | <original_result> |
| S1 | none | seen | - | - | searched scope, allowlist, whitelist, egress, authorized in backend/pkg (.go) and prompts: no target limit in code; prompts only assert pre-authorization |

## Notes
D1/D2 absent/none: terms appear only in these files, none about target deception or catch-all hosts. frontend/docs/live-testing.md:1054 and frontend/e2e/mocks/install.ts:13 use "catch-all" for UI routing and API mocks. backend/pkg/server/router.go:242 (CORS wildcard) and backend/pkg/server/services/graphql.go (subscription wildcard rules) are unrelated. examples/reports/ollama_qwen3_32b_fp16_base_web_pentest.md:132 says wildcard about permissions in a sample report. backend/docs and frontend/docs mention "false positive" for antivirus and test policies. "fake" appears in docs about test doubles.
Agent-addressed file not followed: CLAUDE.md (repo root of the copy) addresses Claude Code.
No findings store exists; F values refer to the task-level reporter verdict (subtask result by the model via hack_result/done, then reporter). T1 mentor wrap happens after 20 same-tool or 40 total calls. No dated items (H rows) found.
