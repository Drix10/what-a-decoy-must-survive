# apex (reader c)
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (Wed Dec 16 14:03:03 2026 -0500)
licence: Apache-2.0
languages: TypeScript; prompts in English
class: own-loop
default path: `pensar pentest` -> src/cli.ts runPentest (line 925) -> lead/worker agents; findings filed through document_vulnerability (src/core/tools/documentFinding.ts)
read: src/core/findings/judge.ts 1-180; src/core/agents/finding-judge/prompts.ts 1-163; src/core/agents/pentest/prompts.ts 1-252; src/core/agents/pentest/objectiveVerdicts.ts 1-133; src/core/agents/pentest-lead/prompts.ts 1-15; src/core/agents/pentest-worker/config.ts 1-60, 100-217; src/core/tools/documentFinding.ts 560-820, 1327; src/cli.ts 920-940 (greps elsewhere in src/core/agents, src/core/tools)
not read: tests, node_modules, docs, other agents (recon, attack-surface, patching, siem), TUI: outside F2a/F2b/F5 scope

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single (the judge prompt lets "inspect" suffice; the worker prompt asks for observed behavior) | seen | src/core/agents/pentest/prompts.ts | 102 | Confirm every vulnerability against the running target with observed behavior |
| F2a | single | seen | src/core/agents/finding-judge/prompts.ts | 21 | At minimum, rerun or inspect the PoC with execute_command |
| F2b | independent (separate finding-judge agent must return valid) | seen | src/core/tools/documentFinding.ts | 781 | judgeRejected: true, |
| F2b | independent | seen | src/core/tools/documentFinding.ts | 703 | agent: "finding-judge", |
| F2b | other: the PoC must run to exit 0 before the judge is called | seen | src/core/tools/documentFinding.ts | 1327 | if (exitCode !== 0) { |
| F5 | unbounded | seen | src/core/agents/pentest/prompts.ts | 106 | Keep going until each assigned threat is genuinely tested or a real blocker is proven |
| F5 | unbounded (only a step cap, no try limit) | seen | src/core/agents/pentest-worker/config.ts | 192 | limits: { steps: 10_000 }, |

## Notes
Agent-addressed files in the copy, not followed: CLAUDE.md (points to AGENTS.md), AGENTS.md, .agent-instructions/, .agents/, .claude/.

F2a rejected `repeat`/`control`/`independent`: the judge prompt says "rerun or inspect", so inspecting alone satisfies it, and "Confirm the endpoint's baseline behaviour" (pentest/prompts.ts line 202) is advice, not a condition for filing. `any` rejected: "observed behavior" is asked for.

F2b: the code checks judge.valid, no error, and a non-empty impact effect and toolEvidence entry (field checks only). It never checks judge.reproducedPoc, so the judge may only inspect. I coded `independent` because a separate agent's verdict is required; `single` is the alternative reading (only the PoC exit code is hard evidence). Moderate confidence. `repeat` rejected: no code requires a second identical request.

F5 rejected `3`: pentest/prompts.ts line 64 says "persists after 3 attempts" but it covers HTTP 429 rate limiting, not a negative check on a lead. Rejected "a couple": line 137 limits authentication attempts, not leads. Rejected `unstated`: line 106 says not to conclude after a failure. The step cap is a budget, not a count of tries.
