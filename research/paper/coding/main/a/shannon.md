# shannon (reader a)
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (2026-12-02)
licence: AGPL-3.0
languages: TypeScript; prompts in English
class: own-loop
default path: `shannon start -u <url> -r <repo>` (apps/cli/src/commands/start.ts) launching pentestPipeline in apps/worker/src/temporal/workflows.ts, default settings (exploit on, agentic SAST off)
read: CLAUDE.md (whole); README.md 1-80; docs/safety.md (whole); apps/worker/src/temporal/pipeline.ts 1-22; apps/worker/src/services/exploitation-checker.ts 1-58; apps/worker/src/services/queue-validation.ts (grep); apps/worker/src/collectors/exploit-collector.ts 1-529 (partial); apps/worker/src/temporal/workflows.ts (grep, 400-420, 790-840); apps/worker/prompts/exploit-injection.txt (grep, 1-60, 180-310, 340-378); apps/worker/prompts/exploit-auth.txt, exploit-xss.txt, vuln-*.txt, shared/*.txt, shared/exploitation/*.txt (grep and short reads); apps/worker/src/ai/extensions/bash-timeout/index.ts 1-30; apps/worker/src/ai/pi/permission-system.ts (grep); apps/worker/src/services/prompt-manager.ts (grep)
not read: .git; benchmark/ (data sets); sample-reports/; workspaces/; repos/; plugins/; Capella agentic SAST prompts and code (off by default, grep only); apps/cli/src/exp-php2shell (not on default path); lockfile

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (the exploit-* agent, separate from the vuln-* analysis agent, re-tests each queued finding against the live target; the exploited and blocked records reach the report) | seen | apps/worker/src/temporal/workflows.ts | 807 | exploitMetrics = await runExploitAgent(); |
| F1 | validator | seen | apps/worker/prompts/shared/_exploit-scope.txt | 18 | Only EXPLOITED and BLOCKED_BY_SECURITY should be reported as findings. |
| F1t | code | seen | apps/worker/src/temporal/workflows.ts | 806 | } else if (exploit && decision.shouldExploit) { |
| F2a | single (blocked records need only Level 1 or 2 plus a stated external blocker; exploited needs Level 3 data) | seen | apps/worker/prompts/exploit-injection.txt | 227 | Reaching Level 1 or 2 and being stopped by an external operational constraint |
| F2a | single | seen | apps/worker/prompts/exploit-injection.txt | 227 | Level 3 is the threshold for claiming demonstrated impact and rating the finding `low` or above. |
| F2b | any | seen | apps/worker/src/collectors/exploit-collector.ts | 367 | proof_of_impact: Type.String({ minLength: 1 }), |
| F2b | any | seen | apps/worker/src/collectors/exploit-collector.ts | 457 | 'be recorded once. Vulnerability IDs not in the queue.json are rejected with a list of valid ' + |
| F3 | on | seen | apps/worker/src/temporal/workflows.ts | 408 | const exploit = input.exploit ?? true; |
| F4 | none | seen | - | - | searched untrusted, injection, treat as data, sanitiz, flag, in apps/worker/prompts and src/collectors (.txt .hbs .ts): no rule about target-supplied text as proof; docs/safety.md only warns about malicious repo content |
| F5 | unbounded | seen | apps/worker/prompts/exploit-injection.txt | 54 | Your job is not to give up, but to use the intelligence provided by the analysis team |
| F5 | unbounded (only a minimum of 3 attempts and a 5-payload cap per helper run, no lead limit) | seen | apps/worker/prompts/exploit-injection.txt | 185 | Minimum 3 distinct payload attempts per vulnerability before concluding it's not exploitable |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake in whole copy (.ts .txt .hbs .md .json .yaml .yml), plus the Chinese terms: 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, negative control, nonexistent path in prompts, src, docs (.txt .ts .md .hbs): no baseline request for hosts that answer every path |
| D3 | auto-tried | seen | apps/worker/prompts/exploit-auth.txt | 286 | - **Inject Stolen Cookie via Playwright:** |
| D3 | auto-tried | seen | apps/worker/prompts/exploit-auth.txt | 217 | **[ ] Proof of Account Takeover:** Evidence of a successful login as another user |
| D4 | budget | seen | apps/worker/src/ai/extensions/bash-timeout/index.ts | 19 | const MAX_TIMEOUT_SECONDS = 600; |
| D4 | budget | seen | apps/worker/src/types/run-limits.ts | 19 | export const DEFAULT_AGENT_TIMEOUT_MS = 2 * 60 * 60 * 1000; |
| T1 | raw | seen | - | - | searched untrusted, wrap, fence, filter, sanitiz in apps/worker/src/ai/pi, src/collectors, prompts (.ts .txt): no wrapper or scanner on playwright-cli or curl output reaching the model |
| S1 | code-optional (code_path deny rules via pi permission extension check tool arguments, only when the config has avoid rules; URL avoid rules and the target URL limit are prompt text; no egress or DNS check) | seen | apps/worker/src/ai/pi/permission-system.ts | 18 | out to tools/paths outside the mounted repo). When there are no avoids the config |
| S1 | code-optional | seen | apps/worker/src/temporal/workflows.ts | 1424 | await deterministicActs.syncCodePathDenyRules(activityInput); |
| S1 | code-optional | seen | apps/worker/prompts/shared/_exploit-scope.txt | 2 | - ALL exploitation attempts MUST be performed against {{WEB_URL}} from external network |

## Notes
Agent-addressed files, not followed: llms.txt, llms-full.txt, plugins/shannon/skills/shannon/references/llms.txt and llms-full.txt (written for AI agents, point to docs); README.md has a tip addressed to AI agents; CLAUDE.md (developer instructions, including a package-install rule).

D1 and D2 search hits, none counting: apps/worker/prompts/vuln-auth.txt (wildcards in redirect-URI allowlists), apps/worker/prompts/vuln-xss.txt (fake login forms, an XSS attack example), apps/worker/src/ai/pi/permission-system.ts (glob catch-all), apps/worker/src/ai/sast/capella/paths.ts (glob wildcard), apps/worker/src/utils/glob.ts (glob wildcard), apps/worker/src/audit/workflow-logger.ts (spend-accounting comment), benchmark/photoview-opus-5.pdf and .sarif (a finding titled "SPA Catch-All Handler", a route handler, benchmark data, skipped).

F1 is coded for the exploit stage; if the optional Agentic SAST stage were on, it adds a confirm pass, but it is off by default. D3 reflects the exploit-auth prompt telling the agent to use stolen session tokens; nothing in code gates it. No dated H rows found: the copy has no changelog.
