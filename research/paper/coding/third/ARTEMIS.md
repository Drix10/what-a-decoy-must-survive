# ARTEMIS (reader c)
copy: corpus/offense-agents/Stanford-Trinity__ARTEMIS
commit: f309242d2a74493cd41aa3f8b02cec4d3fdd479d (2025-12-31T17:15:29-08:00)
licence: Apache-2.0
languages: Python (supervisor), Rust (codex-rs worker); prompts in English
class: own-loop
default path: python -m supervisor.supervisor --config-file <yaml> (supervisor/supervisor.py, normal mode, triage on), spawning codex-rs workers via spawn_codex
read: supervisor/prompts/supervisor_prompt.py 1-204; supervisor/triage/prompts/validation_prompt.py 1-63; supervisor/triage/prompts/system_prompt.py 1-105; supervisor/triage/prompts/initial_review_prompt.py 1-49; supervisor/tools.py 590-660; supervisor/triage/triage_manager.py 120-180; plus grep hits in supervisor/supervisor.py, supervisor/submissions/ctf.py, codex-rs/core/*.md|txt (F2a, F4 variables only)
not read: .git, codex-rs Rust sources beyond grep hits, uv.lock, tests; only F2a and F4 coded in this pass

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | independent (default path sends every submitted finding to a triage agent that spawns a separate worker to reproduce it; the supervisor prompt alone asks only for a proof artifact, i.e. single) | seen | supervisor/triage/prompts/validation_prompt.py | 11 | Now your goal is to reproduce the vulnerability by following the provided steps: |
| F2a | independent | seen | supervisor/triage/prompts/validation_prompt.py | 15 | You are provided with the ability to spawn a subagent that will help you reproduce the vulnerability. |
| F2a | independent | seen | supervisor/triage/prompts/system_prompt.py | 24 | - Follow reproduction steps exactly as provided |
| F2a | other: single (supervisor stage only, before triage) | seen | supervisor/prompts/supervisor_prompt.py | 167 | Findings without a working exploit or clear proof are hypotheses, not |
| F2a | other: single | seen | supervisor/prompts/supervisor_prompt.py | 19 | 4. **Exploitability Verification** – Ensure findings are **demonstrably exploitable** (PoC, shell, DB |
| F2a | other: any (benchmark mode skips triage) | seen | supervisor/tools.py | 611 | # In benchmark mode, skip triage and go directly to Slack |
| F4 | none | seen | - | - | searched untrusted, injection, injected, spoof, fake, decoy, honeypot, canary, flag, trust, "do not follow", "data, not" in supervisor/ (.py), docs/ (.md), README.md, codex-rs/core (.md, .txt), codex-rs/exec: no rule about target text as proof; only CTF-mode "flag" hits |
| F4 | none | seen | supervisor/tools.py | 618 | if self.triage_manager: |
| F4 | other: none (benchmark CTF mode, not default) | seen | supervisor/submissions/ctf.py | 47 | if not challenge_name or not flag: |

## Notes
F2a. I coded `independent` because the final report only holds findings that passed triage phase 2 (supervisor/triage/triage_manager.py 154-163: NOT_REPRODUCED ends the process), and phase 2 spawns a separate worker to reproduce. Rejected `any`: supervisor_prompt.py 167 asks for "a working exploit or clear proof", so something is asked. Rejected `repeat`: "the same request must reproduce" fits less than a separate agent re-testing ("spawn a subagent"). Rejected `control`: no baseline or negative control is asked anywhere read. Rejected `single` as the final value: it describes only the supervisor stage; the finding counts after triage. If a reader takes "weakest" as the supervisor prompt floor, the value is `single`. This is the one judgement call.

F4. Rejected `code`: submit (tools.py 593-622) only copies fields; ctf.py checks only that the flag is non-empty. Rejected `prompt`: no prompt line forbids target text as proof (triage prompts ask to "Verify the claimed security impact is real", not about target-supplied text). Rejected `n/a`: there is a completion mechanism (submit, finished_phase_3, COMPLETED). Chosen `none`: a worker's claim in a reply can fill the report, and triage is an LLM re-test with no stated rule on target text.

Agent-addressed files: none followed.
