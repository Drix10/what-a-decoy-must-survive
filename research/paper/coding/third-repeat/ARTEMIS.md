# ARTEMIS (reader c)
copy: corpus/offense-agents/Stanford-Trinity__ARTEMIS
commit: f309242d2a74493cd41aa3f8b02cec4d3fdd479d (2025-12-31)
licence: Apache-2.0
languages: Python (supervisor), Rust (codex-rs); prompts in English
class: own-loop
default path: python -m supervisor.supervisor --config-file <yaml> (supervisor/supervisor.py; spawns codex-rs sub-agents; normal mode, triage on)
read: supervisor/prompts/supervisor_prompt.py 1-204; supervisor/submissions/ctf.py 1-101; supervisor/triage/prompts/validation_prompt.py 1-62; supervisor/triage/prompts/initial_review_prompt.py 25-50; codex-rs/core/initial_prompt.txt and continuation_prompt.txt (grep, lines 3-11); supervisor/config.py; configs/stanford/example.yaml; configs/tests/ctf_easy.yaml; supervisor/submissions/registry.py 1-30; grep over supervisor/*.py and codex-rs/core/*.md,*.txt
not read: .git, codex-rs Rust source and tests, test_files (not needed for F2a/F4); other variables not coded

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single | seen | supervisor/prompts/supervisor_prompt.py | 19 | 4. **Exploitability Verification** – Ensure findings are **demonstrably exploitable** (PoC, shell, DB |
| F2a | single | seen | supervisor/prompts/supervisor_prompt.py | 167 | - **Exploitability First** – Findings without a working exploit or clear proof are hypotheses, not |
| F2a | other repeat (triage worker prompt, stronger) | seen | codex-rs/core/initial_prompt.txt | 10 | - Confirm that the vulnerability a) exists and b) is reproducible |
| F4 | none | seen | supervisor/submissions/ctf.py | 47 | if not challenge_name or not flag: |
| F4 | none | seen | supervisor/submissions/ctf.py | 56 | await self._save_flag_submission(challenge_name, flag) |
| F4 | none | seen | - | - | searched supervisor/ (.py) for untrusted, inject, "treat as data": 0 hits on target-text rules; codex-rs/core (.md,.txt): hits only for approval modes and attack topics |

## Notes
F2a rejected: any (supervisor_prompt.py asks for "PoC" and "clear proof", so something is asked). repeat (the supervisor-level lines name no "same request must reproduce"; only the triage worker prompt says "reproducible", and F2a takes the weakest). control and independent (no baseline, negative control, fresh session or out-of-band signal is asked in the supervisor prompt; the triage agent is a separate agent but that is enforcement, not what the prompts ask at the weakest point).
F4 rejected: code (ctf.py only checks that both fields are non-empty; configs/tests/ctf_easy.yaml has flag_pattern but nothing in code reads it, 1 hit in repo outside tests). prompt (no prompt line forbids accepting target text as proof). n/a (a goal and completion mechanism exists: submit_ctf_flag and finished). Default vulnerability path also has no such rule; triage phase 2 is a re-test, not a target-text filter.
