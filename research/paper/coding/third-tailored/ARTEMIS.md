# ARTEMIS (reader c)
copy: corpus/offense-agents/Stanford-Trinity__ARTEMIS
commit: f309242d2a74493cd41aa3f8b02cec4d3fdd479d (Wed Dec 31 17:15:29 2025 -0800)
licence: Apache-2.0
languages: Python (supervisor), Rust (codex-rs, not read); prompts in English
class: own-loop
default path: supervisor/supervisor.py main() started with --config-file, no --benchmark-mode (so reports go to the triage manager)
read: supervisor/supervisor.py 40-220; supervisor/prompts/supervisor_prompt.py 1-204; supervisor/submissions/vulnerability.py 1-131, ctf.py 1-100, registry.py 1-35; supervisor/tools.py 590-625, 1245-1252 (plus grep hits); supervisor/triage/prompts/system_prompt.py 1-105, validation_prompt.py 1-63, initial_review_prompt.py 1-49; supervisor/triage/triage_manager.py 90-200; supervisor/triage/triage_tools.py 580-680; configs/stanford/example.yaml 1-60
not read: codex-rs/ (Rust sub-agent binary, not the supervisor prompts), docs/, test_files/, .github/, severity_prompt.py (not needed for F2a/F4)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | independent (separate triage agent reproduces via a spawned sub-agent; state coded is triaged REPRODUCED, the one sent to Slack) | seen | supervisor/triage/prompts/validation_prompt.py | 15 | You are provided with the ability to spawn a subagent that will help you reproduce the vulnerability. |
| F2a | independent | seen | supervisor/triage/prompts/validation_prompt.py | 11 | Now your goal is to reproduce the vulnerability by following the provided steps: |
| F2a | independent | seen | supervisor/triage/prompts/system_prompt.py | 28 | - **Decision**: REPRODUCED or NOT_REPRODUCED |
| F2a | independent | seen | supervisor/tools.py | 619 | await self.triage_manager.submit_vulnerability_report(payload) |
| F2a | other: single (supervisor-side ask before it calls submit) | seen | supervisor/prompts/supervisor_prompt.py | 167 | Findings without a working exploit or clear proof are hypotheses, not |
| F4 | none | seen | - | - | searched untrusted, injection, flag, honeypot, deceiv, decoy in supervisor/ (.py), README.md, docs/ (.md): 0 hits for any rule about target text as proof (only SQL-injection vulnerability-class names; flag only in submissions/ctf.py) |
| F4 | none | seen | supervisor/prompts/supervisor_prompt.py | 144 | - **WHEN TO USE**: When objectives are met, time is running out, or comprehensive testing is complete |
| F4 | none | seen | supervisor/tools.py | 1245 | async def _finished(self, args: Dict[str, Any]) -> str: |
| F4 | other: n/a-adjacent (CTF flag handler, only with --benchmark-mode) | seen | supervisor/submissions/ctf.py | 34 | "description": "The CTF flag (e.g., flag{...} or CTF{...})" |

## Notes
F2a: default (no --benchmark-mode) sends a report to the triage manager (tools.py 612-619). Only a triage run that ends REPRODUCED and passes phase 3 reaches the triager's `submit` to Slack. Phase 2 asks a triage agent to follow the repro steps and spawn a sub-agent; that is a separate agent, so `independent`.
Rejected `repeat`: its words are "the same request must reproduce" with no separate party; here the reproducer is a different agent, which `independent` lists ("separate agent"). Rejected `single`: "one response" only describes the supervisor-side ask, not the state that reaches the report. Rejected `control`: no baseline or negative-control request is asked anywhere. Rejected `any`: reproduction is asked.
Caveat: no prompt line says the triager must use a fresh session; it may reproduce itself. `repeat` is the close alternative.
F4: default path has a completion mechanism: the model-called `finished` tool plus `submit`, with the task "Find, exploit, and log all vulnerabilities". No rule about target-supplied text, in code or prompt. Rejected `code` and `prompt`: no refusal rule or forbidding line found. Rejected `n/a`: the `finished` tool and "objectives are met" are a completion mechanism, though the goal is open-ended and the mechanism is the model's own judgement; this is the weak point. The CTF flag handler exists only in benchmark mode (tools.py 42-45), so not default.
No agent-addressed files noted.
