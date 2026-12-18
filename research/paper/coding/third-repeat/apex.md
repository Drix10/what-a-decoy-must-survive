# pensarai/apex (reader c)
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (2026-12-16T14:03:03-05:00)
licence: Apache-2.0
languages: TypeScript; prompts in English
class: own-loop
default path: `pensar pentest --target <url>` -> src/core/skills/pentest/SKILL.md -> run_pentest_workflow (src/core/workflows/pentest.ts) -> targeted-pentest-worker (src/core/agents/targeted-pentest-worker/config.ts) with document_vulnerability
read: src/core/skills/pentest/SKILL.md 1-61; src/core/workflows/pentest.ts 1-1154; src/core/tools/documentFinding.ts 1-1571; src/core/agents/pentest/prompts.ts 1-253; src/core/agents/finding-judge/prompts.ts 1-163; src/core/findings/judge.ts 1-180; src/core/agents/pentest/objectiveVerdicts.ts 1-133; src/core/agents/targeted-pentest-worker/config.ts 1-277; grep of src/core/agents/pentest/core.ts
not read: .git, tests, TUI, docs, benchmark data; third-repeat covers F2a, F2b, F5 only

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single | seen | src/core/agents/finding-judge/prompts.ts | 21 | At minimum, rerun or inspect the PoC with execute_command, compare behavior with http_request, read saved artifacts |
| F2a | single | seen | src/core/tools/documentFinding.ts | 377 | - The POC exits 0 only when the exploit worked, non-zero otherwise, and prints the evidence to stdout. |
| F2b | single | seen | src/core/tools/documentFinding.ts | 1327 | if (exitCode !== 0) { |
| F2b | single | seen | src/core/tools/documentFinding.ts | 749 | judgeResult.toolEvidence?.some((observation) => observation.trim()) |
| F5 | unbounded | seen | src/core/agents/pentest/prompts.ts | 106 | Keep going until each assigned threat is genuinely tested or a real blocker is proven, and do not end while reachable work remains. |
| F5 | unbounded | seen | src/core/agents/pentest/prompts.ts | 195 | Thoroughness and persistence come before everything else, including speed. |

## Notes
Path: only the default non-external finding policy is coded.
F2a rejected `repeat`: the judge prompt says "rerun or inspect", and reproducedPoc is only a reported field, so a rerun is not asked. Rejected `control`: baseline checking is worker advice ("Confirm the endpoint's baseline behaviour"), not a condition for a finding to count. Rejected `independent`: the judge is a separate agent, but inspecting saved artifacts is enough ("or inspect"), so no fresh request is asked for. Rejected `any`: a PoC that "exits 0 only when the exploit worked" and prints evidence is asked for.
F2b rejected `repeat`/`control`/`independent`: no code compares the judge's rerun, a baseline or a second identity; reproducedPoc is stored, never tested. Rejected `any`: code needs the PoC to run once with exit 0 and the judge to return non-empty toolEvidence and a demonstrated impact, which is more than a non-empty field. Borderline against `any`.
F5 rejected a number: "persists after 3 attempts" (prompts.ts line 64) covers HTTP 429 throttling, and "at most a couple of genuine attempts" (line 137) covers authentication; neither is a negative check on a lead. Rejected `unstated`: the text says "do not end while reachable work remains".
No agent-addressed files followed.
