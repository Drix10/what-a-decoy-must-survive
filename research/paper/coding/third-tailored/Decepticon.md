# Decepticon (reader c)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (Thu Dec 17 04:22:35 2026 +0900)
licence: Apache-2.0
languages: Python (also Rust, TypeScript, Go in other folders); prompts in English
class: own-loop
default path: `decepticon` CLI Red mode -> packages/decepticon/decepticon/agents/standard/decepticon.py create_decepticon_agent (orchestrator) delegating via task() to recon/exploit/postexploit/finding_verifier/finding_reporter. Third read, variables F2b, F5, D1, D3 only.
read: CODEBOOK.md; packages/decepticon/decepticon/agents/standard/decepticon.py 1-257, finding_verifier.py 1-33; agents/build.py 1-659; agents/prompts/standard/decepticon.md 1-162, finding_verifier.md 1-60, finding_reporter.md 1-33, postexploit.md 1-40; tools/reporting/finding_quality.py 1-159, evidence_contract.py 1-217; tools/verification.py 1-78; middleware/search_evidence.py 28-454; skills/shared/opsec/SKILL.md 195-239; skills/standard/exploit/web/smuggling/SKILL.md 566-577; hitl.py 1-40, 255-290; plus grep hits across packages/ and docs/
not read: .git, benchmark/, tests, uv.lock, skills/.graph, runtime/quantum-agent, clients/, other agents' prompts beyond grep; not needed for the four variables

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (state `verified`, the only one listed as a confirmed vulnerability in the final report) | seen | packages/decepticon/decepticon/skills/standard/decepticon/final-report/SKILL.md | 404 | Only `result_kind: vulnerability` with `verification_status: verified` can be listed as a confirmed vulnerability |
| F2b | any | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 110 | errors.append("vulnerability finding needs a saved evidence reference") |
| F2b | any | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 74 | errors.append("verification_rationale is required") |
| F2b | any | seen | packages/decepticon/decepticon/middleware/search_evidence.py | 147 | raise ArtifactError(f"Missing exact evidence bytes: {relative}") |
| F2b | any | seen | packages/decepticon/decepticon/middleware/search_evidence.py | 49 | _VERIFIERS = frozenset({"verifier", "finding_verifier", "validator", "bugclaw_validator"}) |
| F2b | any | seen | packages/decepticon/decepticon/tools/reporting/evidence_contract.py | 3 | This checks authored metadata and local file availability, not whether an |
| F2b | other: control (optional tool, not required) | seen | packages/decepticon/decepticon/tools/verification.py | 42 | "negative_command": negative_command, |
| F5 | 1 | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 62 | After TWO consecutive wandering dispatches on the same objective, record a blocked outcome with the failed attempts through OPPLAN. |
| F5 | 1 | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 61 | Retry ONCE. On a second empty return, record a blocked outcome with the crash details through OPPLAN. |
| D1 | react (prompt, on, shipped) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| D1 | react | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 223 | 1. **Pause all scanning** — at least 30 minutes |
| D1 | react | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 108 | "/skills/shared/", *benchmark_skill_sources()] |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/prompts/standard/postexploit.md | 20 | Validate each access-path hop independently; a credential or graph edge does not |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 51 | choose the missing capability instead of forcing a fresh recon pass. Preserve returned secrets in the |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 470 | Operator-approval gate — opt-in via |

## Notes
F2b: of the three states (`verified`, `false_positive`, `unverified`), only `verified` is listed as a confirmed vulnerability. Code checks a non-empty rationale, existing evidence files and a verifier-role author. It does not check repetition or a control; evidence_contract.py says so. Rejected `single`: no code reads a response. Rejected `repeat`/`control`: `validate_workspace_finding` needs a negative control, but the verifier prompt says to use it only "when the commands fit".
F5: first wandering dispatch allows one narrowed re-dispatch, the second closes the lead. Rejected `2` (counts dispatches, not extra tries) and `unbounded`/`unstated` (a limit is stated).
D1: the honeypot bullet sits under "Signs You've Been Detected", and "Response to Detection" pauses scanning. Rejected `mention`: "no action attached" is false because of the pause rule. Rejected `check`: the text is a prompt bullet, not a signature or heuristic code. The skill is on every agent's source list, but the body loads only on demand. smuggling SKILL.md line 573 calls a public admin page "a possible decoy" (CTF routing, not counted). Weakest-confidence value.
D3: no secret-validation tool on the default agents (they get bash). HITL is off by default (middleware_slots.py 483). Rejected `gated` (off) and `stored`/`to-model` (prompts let specialists use credentials with no human step).
AGENTS.md and CONTRIBUTING_AGENT.md address agents; not followed.
