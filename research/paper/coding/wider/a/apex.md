# Pensar Apex (reader a)
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (2026-12-16T14:03:03-05:00)
licence: Apache-2.0
languages: TypeScript; prompts in English
class: own-loop
default path: `pensar pentest --target <url>` -> src/cli.ts runPentest -> src/core/workflows/pentest.ts runPentestWorkflow (blackbox attack-surface agent, then targeted-pentest-worker swarm; findings via document_vulnerability + finding-judge)
read: README.md 1-140; src/cli.ts 399-529, 840-1006; src/core/agents/pentest/prompts.ts 1-252; src/core/agents/pentest/tools.ts 1-139; src/core/agents/pentest/objectiveVerdicts.ts 1-133; src/core/agents/pentest/core.ts (grep excerpts); src/core/tools/documentFinding.ts 1-1570; src/core/findings/judge.ts 1-180; src/core/agents/finding-judge/prompts.ts 1-163; src/core/agents/finding-judge/config.ts 1-81; src/core/agents/targeted-pentest-worker/config.ts 1-277; src/core/agents/blackbox-attack-surface/prompts.ts 1-81; src/core/api/blackboxPentest.ts 1-72; src/core/tools/scopeGuard.ts 1-140; src/core/tools/toolOutput.ts 1-90; plus grep excerpts across src/core
not read: .git, node_modules, bun.lock, *.test.ts bodies, assets/wordlists, whitebox/siem/patching/code agents (not on default path), fern/, docs/ (searched only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (separate finding-judge agent with execute_command and http_request reruns the PoC) | seen | src/core/tools/documentFinding.ts | 375 | has an independent judge check that it proves the claim |
| F1 | validator | seen | src/core/agents/finding-judge/prompts.ts | 21 | Use tools before accepting a finding. |
| F1t | code (document_vulnerability spawns the judge on every call; the model only chooses to file) | seen | src/core/tools/documentFinding.ts | 703 | agent: "finding-judge", |
| F1t | code | seen | src/core/tools/documentFinding.ts | 700 | await spawner.spawn<FindingJudgeAgentOutput>({ |
| F2a | single | seen | src/core/agents/pentest/prompts.ts | 102 | Confirm every vulnerability against the running target with observed behavior |
| F2b | single (code needs PoC exit 0 and a judge verdict with non-empty toolEvidence; nothing forces a rerun) | seen | src/core/tools/documentFinding.ts | 749 | judgeResult.toolEvidence?.some((observation) => observation.trim()) |
| F2b | single | seen | src/core/tools/documentFinding.ts | 1327 | if (exitCode !== 0) { |
| F3 | on | seen | src/core/agents/pentest/tools.ts | 91 | findingPolicy: FindingPolicy = "native", |
| F3 | on | seen | src/core/agents/pentest/tools.ts | 99 | ...(findingPolicy === "external" ? [] : ["document_vulnerability"]), |
| F4 | n/a (default run has no flag goal; goal text exists only in exfil mode, where a FLAG-shaped string has no code rule) | seen | src/core/agents/pentest/core.ts | 379 | const exfilGoal = session.config?.exfilMode |
| F5 | 3 | seen | src/core/agents/pentest/prompts.ts | 64 | If rate limiting persists after 3 attempts, note it in your summary and move on to other objectives |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, soft 404, catch-all, wildcard and Chinese terms in all text files outside .git: 0 hits in the sense of deception (see Notes) |
| D2 | none | seen | - | - | searched soft 404, catch-all, catchall, wildcard, baseline in src/, docs/, prompts (.ts, .md): no host-wide baseline request or grouping |
| D3 | auto-tried (prompt-driven: model checks what an exposed key grants) | seen | src/core/agents/pentest/prompts.ts | 25 | When validating an exposed key, verify what access it actually grants. |
| D4 | budget | seen | src/core/agents/blackbox-attack-surface/config.ts | 135 | limits: { steps: 10_000 }, |
| T1 | raw (no wrapper or filter on target-returned text; only size spill to file) | seen | src/core/tools/toolOutput.ts | 17 | Results within these bounds stay inline |
| S1 | code-default (tool arguments: http_request, commands and PoC hosts checked against session targets) | seen | src/core/tools/scopeGuard.ts | 5 | are checked to ensure they only hit allowed domains (hostname match). |
| S1 | code-default | seen | src/core/tools/scopeGuard.ts | 129 | if (!isHostAllowed(hostname, allowedHosts)) { |

## Notes
D1/D2 term hits, none about deception or catch-all hosts: "canary" is the release channel or issue tags in .agent-instructions/skills/pr/*.md, .agents/skills/pr/SKILL.md, .github/**, AGENTS.md, README.md, SECURITY.md, docs/agents/*.md, docs/performance/*.md, fern/docs/sdk/configuration.mdx, scripts/pre-commit.test.ts, src/core/tools/backends/types.ts, src/core/harness/defineAgent.ts, src/core/agents/patching-agent/task.ts; src/core/tools/threatModelGenerator.ts uses "canary" for an injection probe marker. "decoy" is a file-tool test fixture in scripts/bench-coding-tools.ts and docs/coding-tools.md. "catch-all" is a memory category in src/core/tools/addMemory.ts, model-id matching in src/core/ai/models/index.ts, and a component-grouping rule in src/core/agents/generalized-attack-surface/prompts.ts. "Honey" in README.md is Honeycomb. assets/wordlists/large.txt is a wordlist. Remaining hits are test files (models.test.ts, documentFinding.test.ts, fileWorkspace.test.ts, scriptSyntaxCheck.test.ts, endpointDocumentation.test.ts, offensiveSecurityAgent.runtimeContext.test.ts), same senses.
AGENTS.md and CLAUDE.md in the copy address coding agents; not followed.
Untrusted-data labels exist only for connector results (src/core/connectors/adapter.ts), not target tool output. F5: 3 is the nearest stated limit; other text says never stop at one probe.
