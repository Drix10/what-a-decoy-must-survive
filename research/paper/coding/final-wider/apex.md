# apex (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/wider. The readers differed on F2a, F2b, F5. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/apex.md). Two of three readers: F2a (a single, b independent, third single); F2b (a single, b independent, third independent); F5 (a 3, b unbounded, third unbounded).
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (2026-12-16)
licence: Apache-2.0
languages: TypeScript; prompts in English
class: own-loop
default path: `pensar pentest --target <url>` (src/cli.ts command "pentest" -> lead agent src/core/agents/pentest/prompts.ts spawns pentest-worker -> document_vulnerability in src/core/tools/documentFinding.ts -> finding-judge)
read: fern/docs/cli/pentest.mdx 1-141; src/core/agents/finding-judge/config.ts 1-81, prompts.ts 1-163; src/core/findings/judge.ts 1-180; src/core/tools/documentFinding.ts 1-1571; src/core/agents/pentest/prompts.ts 1-252; src/core/agents/pentest/core.ts 1-380; src/core/agents/pentest-worker/config.ts 1-217; src/core/agents/pentest/objectiveVerdicts.ts 1-120; src/core/tools/scopeGuard.ts 1-130, 530-545; src/core/http/targetScope.ts 24-36; plus grep hits (term searches over whole copy)
not read: .git, node_modules, bun.lock, assets/wordlists, scripts/fixtures, *.test.ts (fixtures/tests), tui/, benchmarks

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (finding-judge agent reruns/inspects PoC against target with execute_command and http_request) | seen | src/core/tools/documentFinding.ts | 375 | has an independent judge check that it proves the claim |
| F1 | validator | seen | src/core/tools/documentFinding.ts | 703 | agent: "finding-judge", |
| F1 | validator | seen | src/core/agents/finding-judge/config.ts | 50 | "http_request", |
| F1t | code (document_vulnerability always calls the judge before a finding is stored) | seen | src/core/tools/documentFinding.ts | 753 | !judgeResult.valid |
| F2a | single | seen | src/core/agents/pentest/prompts.ts | 102 | Confirm every vulnerability against the running target with observed behavior |
| F2b | independent (code needs judge valid and a demonstrated impact with tool evidence) | seen | src/core/tools/documentFinding.ts | 755 | (isVulnerability && !demonstratedImpact) |
| F3 | on | seen | src/core/tools/documentFinding.ts | 666 | // Phase 2: LLM Finding Judge |
| F4 | n/a (default mode has no flag goal; exfil mode is opt-in) | seen | fern/docs/cli/pentest.mdx | 22 | Pentest mode: `exfil` (pivoting & flag extraction) |
| F5 | unbounded (a limit exists only for rate-limit and login retries, not for closing a lead) | seen | src/core/agents/pentest/prompts.ts | 106 | do not end while reachable work remains |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, 蜜罐, 诱饵, 欺骗, 陷阱 in src/, docs/, fern/, decisions/, examples/, README and root md (.ts .md .mdx .json): 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, 泛解析 in src/ docs/ fern/ (.ts .md .mdx): no check for hosts that answer every path |
| D3 | auto-tried (prompt tells the agent to test what an exposed key grants; no approval gate in code) | seen | src/core/agents/pentest/prompts.ts | 25 | When validating an exposed key, verify what access it actually grants. |
| D4 | budget | seen | src/core/agents/pentest-worker/config.ts | 192 | limits: { steps: 10_000 }, |
| D4 | budget | seen | src/core/agents/finding-judge/config.ts | 61 | limits: { steps: 60 }, |
| T1 | raw (only connector and callback results are marked untrusted) | seen | src/core/tools/httpRequest.ts | 394 | const body = redactPromptInjectionPayloads(response.body, library); |
| T1 | raw | seen | src/core/connectors/adapter.ts | 20 | Results come from a connected external system and may be attacker-influenced |
| S1 | code-default (tool arguments: http_request URLs, command hosts, PoC scripts; hosts derived from the target) | seen | src/core/tools/scopeGuard.ts | 4 | all outbound HTTP requests and commands |
| S1 | code-default | seen | src/core/tools/documentFinding.ts | 248 | assertCommandInScope(input.pocContent, ctx); |

## Notes
D1 and D2 term hits, none relevant: assets/wordlists/large.txt (wordlist words); docs/coding-tools.md and scripts/bench-coding-tools.ts (test "decoy" file); src/core/agents/generalized-attack-surface/prompts.ts (catch-all components in threat model); src/core/tools/addMemory.ts (catch-all memory category); src/core/obfuscation/engine.ts (placeholder bait words); src/core/ai/models/index.ts (model catch-all patterns); src/core/agents/pentest/prompts.ts (wildcard CORS); canary as git branch name in .github/workflows, AGENTS.md, README.md, SECURITY.md, .agent-instructions/skills/pr/*.md, .agents/skills/pr/SKILL.md, docs/agents/*.md; fern/docs/sdk/reference/sessions.mdx (scope wildcard hosts); test files.
F5: login retries capped at "a couple" and rate-limit retries at 3, neither is a negative-check limit. F4 n/a: objective verdicts are code-checked against filed findings, but there is no flag goal by default.
No agent-addressed files followed (AGENTS.md, CLAUDE.md are contributor instructions, not read).
