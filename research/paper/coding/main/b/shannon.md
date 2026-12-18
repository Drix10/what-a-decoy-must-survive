# shannon (reader b)
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (2026-12-02T14:17:22+05:30)
licence: AGPL-3.0 (LICENSE)
languages: TypeScript; prompts in English
class: own-loop
default path: `shannon start -u <url> -r <repo>` (apps/cli/src/commands/start.ts start()) launching the worker pipeline pentestPipelineWorkflow (apps/worker/src/temporal/workflows.ts), exploit on, agentic SAST off
read: CLAUDE.md 1-end; apps/cli/src/commands/start.ts 1-830; apps/worker/prompts/exploit-injection.txt 1-379; shared/_rules.txt, _target.txt, exploitation/_exploit-scope.txt, _credentials-in-findings.txt (whole); exploit-auth.txt grep hits; src/services/exploitation-checker.ts 1-59; src/collectors/exploit-collector.ts 1-530; collectors/schema.ts; src/ai/extensions/bash-timeout/index.ts 1-40; src/ai/pi/permission-system.ts 1-90; src/config-parser.ts 686; src/temporal/workflows.ts 796-811 and grep hits; docs/configuration.md 1-193; docs/safety.md 1-52; grep searches across the copy
not read: .git, node_modules, benchmark/ (data sets), sample-reports/, pnpm-lock.yaml, apps/worker/prompts/sast/ (agentic SAST is off by default), exp-php2shell, most vuln-*/recon/report prompts (only grepped)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (separate exploit agent re-tests each queued finding against the target; exploited/blocked reach the report) | seen | apps/worker/src/temporal/workflows.ts | 806 | } else if (exploit && decision.shouldExploit) { |
| F1 | validator | seen | apps/worker/prompts/exploit-injection.txt | 114 | You are the **Proof-of-Impact Generator** |
| F1t | code | seen | apps/worker/src/temporal/workflows.ts | 806 | } else if (exploit && decision.shouldExploit) { |
| F2a | single (blocked findings accepted at Level 1, one response) | seen | apps/worker/prompts/exploit-injection.txt | 212 | - Evidence: Error messages, timing differences, or response variations |
| F2b | any | seen | apps/worker/src/collectors/exploit-collector.ts | 501 | if (!validIds.has(typed.vulnerability_id)) { |
| F3 | on | seen | apps/worker/src/config-parser.ts | 686 | const exploit = config?.exploit !== undefined ? config.exploit === 'true' : true; |
| F4 | none | seen | - | - | searched prompts/, src/ (.txt, .ts) for untrusted, prompt injection, treat as data: only README/docs warn about repo content, no rule on target replies; 0 relevant hits |
| F5 | 10 (injection exploit prompt; other exploit prompts state no number) | seen | apps/worker/prompts/exploit-injection.txt | 186 | try at least 8-10 different technique variations |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, trap, fake, 蜜罐, 诱饵, 欺骗, 陷阱 in prompts, src, docs, README (.txt .ts .md): 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析, 404 in prompts, src, docs: 0 relevant hits |
| D3 | auto-tried (prompt-driven) | seen | apps/worker/prompts/exploit-auth.txt | 209 | actively try to log in with known weak or stolen credentials |
| D4 | budget | seen | apps/worker/src/ai/extensions/bash-timeout/index.ts | 19 | const MAX_TIMEOUT_SECONDS = 600; |
| T1 | raw | seen | - | - | searched sanitiz, redact, wrap, untrusted, strip in apps/worker/src/ai/pi and prompts (.ts .txt): no code or prompt line fences tool output |
| S1 | code-optional (tool arguments: file paths only; URL rules prompt-only) | seen | apps/worker/src/ai/pi/permission-system.ts | 18 | When there are no avoids the config |
| S1 | code-optional | seen | apps/worker/prompts/shared/_rules.txt | 1 | Rules to Avoid: |

## Notes
CLAUDE.md at the copy root addresses AI agents (coding conventions, package-install rules); I did not act on it. D1 absent and D2 none: terms appear only in non-matching senses. catch-all: permission-system.ts (glob pattern), workflow-logger.ts (a rare catch-all plumbing), sast/capella/paths.ts (wildcard glob), utils/glob.ts (wildcard syntax), prompts/vuln-auth.txt (redirect URI wildcards), benchmark/photoview-opus-5.pdf and .sarif (SPA catch-all handler finding in a scanned app). canary: pnpm-lock.yaml (ms@3.0.0-canary.1 package). fake: prompts/vuln-xss.txt (fake login forms as an attack) and benchmark sarif (fake accounts). exploit-injection.txt:51 says identical replies are a likely false positive, which is not a host baseline.
F2a: other exploit prompts were only grepped. F5: "at least 8-10" is a minimum; coded as 10. D3 comes from the exploit-auth prompt only. No dated changelog in the copy, so no H rows. F1 trigger shows exploit defaults to true; agentic SAST (adversarial review stages) is off by default and not coded.
