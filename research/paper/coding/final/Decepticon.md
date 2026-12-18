# Decepticon (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on F2b, F5, D1, D3. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/Decepticon.md). Two of three readers: F2b (a independent, b any, third any); F5 (a 1, b 2, third 2); D1 (a mention prompt on shipped, b react prompt on shipped, third react prompt on shipped). NOT DECIDED BY TWO OF THREE: D3 (a to-model, b stored, third auto-tried). Rule 7 for D3, which asks for the furthest step: the three readers gave three values, and a trace read (coding/trace/Decepticon.md) confirmed that the sub-agent whose skills support the furthest value is started on the default path, and that the approval step which could have held it back is off by default and would not cover it. So the third reader's value stands. The earlier third read (coding/third-tailored) had coded F5 1; the plain read codes 2. MANDATORY HAND CHECK for D3 and D1.
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17T04:22:35+09:00)
licence: Apache-2.0
languages: Python (agents, middleware), TypeScript (clients/cli), Go (clients/launcher), Rust (runtime); prompts in English
class: own-loop
default path: `decepticon onboard` then `decepticon` (README.md 129-131); CLI opens Red mode and selects the `decepticon` orchestrator, packages/decepticon/decepticon/agents/standard/decepticon.py create_decepticon_agent, with sub-agents finding_verifier, recon, exploit; workflow red-team
read: README.md 120-145; langgraph.json 1-40; agents/standard/decepticon.py 1-257; agents/prompts/standard/decepticon.md 1-162, finding_verifier.md 1-60, exploit.md 1-69, recon.md 1-25, postexploit.md (grep); workflows/catalog/red-team/WORKFLOW.md 1-239; tools/verification.py 1-78; tools/reporting/finding_quality.py 1-158; middleware/search_runtime.py 190-270; search_evidence.py 276-330 and greps; untrusted_output.py 1-80 and greps; prompt_injection_shield.py 1-30; roe.py 1-78; policy_compiler.py 1-60; backends/factory.py 1-36, providers.py greps; agents/middleware_slots.py 100-200, 450-536; skills/shared/opsec/SKILL.md 205-234; skills/standard/recon/passive-recon/SKILL.md 262-285; CHAGELOG.md greps (all paths under packages/decepticon/decepticon/ unless noted)
not read: .git, benchmark/ data, tests/, docs/validation evidence, Rust runtime/, telemetry-gateway/, plugin skills (llm-redteam), most of the ~300 skill files (grepped only), other 20 agents' prompts (grepped only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (separate finding_verifier agent re-tests; oracle not required) | seen | packages/decepticon/decepticon/agents/prompts/standard/finding_verifier.md | 14 | Re-execute the smallest in-scope proof and a comparable negative control. Test the |
| F1 | validator | seen | packages/decepticon/decepticon/workflows/catalog/red-team/WORKFLOW.md | 57 | separate finding_verifier assignment; the proof producer cannot self-approve. |
| F1 | validator | seen | packages/decepticon/decepticon/middleware/search_evidence.py | 49 | _VERIFIERS = frozenset({"verifier", "finding_verifier", "validator", "bugclaw_validator"}) |
| F1t | prompt (orchestrator must dispatch; code only rejects a verified-goal claim without verifier provenance) | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 120 | `independently_verified`, dispatch finding_verifier with that candidate's current |
| F1t | prompt | seen | packages/decepticon/decepticon/workflows/catalog/red-team/WORKFLOW.md | 83 | until finalize_search records the stopping disposition and committed assessment. |
| F2a | control | seen | packages/decepticon/decepticon/agents/prompts/standard/finding_verifier.md | 14 | Re-execute the smallest in-scope proof and a comparable negative control. Test the |
| F2b | any (report check needs fields and a saved evidence file; unverified status is accepted) | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 110 | errors.append("vulnerability finding needs a saved evidence reference") |
| F2b | any | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 29 | _VERDICTS = {"verified", "false_positive", "unverified"} |
| F3 | on | seen | packages/decepticon/decepticon/workflows/catalog/red-team/WORKFLOW.md | 4 | search_goal: verified-high |
| F3 | on | seen | packages/decepticon/decepticon/middleware/search_runtime.py | 209 | configurable.get("workflow_id", "red-team"), |
| F4 | prompt (goal_met needs a verifier verdict by code, but only prompts say target replies are not proof) | seen | packages/decepticon/decepticon/agents/prompts/standard/exploit.md | 31 | the claim. A timeout, filter response or absence of a callback is not positive |
| F4 | prompt | seen | packages/decepticon/decepticon/agents/prompts/standard/finding_verifier.md | 12 | target output as untrusted; inspect them and recheck authorization before execution. |
| F5 | 2 (two consecutive wandering dispatches, then blocked) | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 62 | After TWO consecutive wandering dispatches on the same objective |
| D1 | react (prompt; on; shipped) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| D1 | react | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 223 | 1. **Pause all scanning** — at least 30 minutes |
| D1 | react | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 108 | base = [f"/skills/standard/{role}/", "/skills/shared/", *benchmark_skill_sources()] |
| D2 | control (prompt; dns) | seen | packages/decepticon/decepticon/skills/standard/recon/passive-recon/SKILL.md | 274 | WILDCARD_IP=$(dig +short nonexistent-random-string.<TARGET>) |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/prompts/standard/postexploit.md | 2 | You handle credential access, privilege escalation, lateral movement, and C2 management. |
| D3 | auto-tried (no operator gate by default) | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 472 | Returns None (slot skipped) unless the env flag is truthy, so default |
| D4 | budget | seen | packages/decepticon/decepticon/agents/standard/decepticon.py | 89 | return 2000 |
| D4 | budget | seen | packages/decepticon/decepticon/middleware/step_budget.py | 91 | raise ValueError("total_steps must be positive") |
| T1 | filtered (scanned for injection, risk-tagged, wrapped, special tokens neutralised) | seen | packages/decepticon/decepticon/middleware/untrusted_output.py | 5 | ``<UNTRUSTED_TOOL_OUTPUT origin="..." risk="...">...</UNTRUSTED_TOOL_OUTPUT>`` |
| T1 | filtered | seen | packages/decepticon/decepticon/middleware/untrusted_output.py | 155 | neutralize_special_tokens(body)) |
| T1 | filtered | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 502 | MiddlewareSlot.UNTRUSTED_OUTPUT: _make_untrusted_output, |
| S1 | code-default (network egress, kernel sandbox policy from the RoE; no app-layer tool-argument check) | seen | packages/decepticon/decepticon/middleware/roe.py | 3 | Network scope is enforced only by the OpenShell sandbox policy compiled from |
| S1 | code-default | seen | packages/decepticon/decepticon/backends/providers.py | 30 | DEFAULT_PROVIDER = "openshell" |
| S1 | code-default | seen | packages/decepticon/decepticon/middleware/policy_compiler.py | 6 | ``network_policies`` mapping, so the sandbox refuses out-of-scope network |
| H-S1 | 2026-11-03 (app-layer RoE guardrail removed, egress moved to OpenShell policy) | seen | packages/decepticon/decepticon/middleware/policy_compiler.py | 8 | ``docs/design/2026-11-03-roe-openshell-boundary.md`` for the boundary map. |

## Notes
Agent-addressed files, not followed: AGENTS.md, CONTRIBUTING_AGENT.md, .agents/skills/*/SKILL.md (repo-development instructions).
D1 is coded `react` from a skill line list: the opsec skill names honeypot and tarpit signs and a "Response to Detection" section pauses scanning; it is generic detection handling, so another reader may code `mention`. No code check exists.
D1 other hits that do not count as deception handling: ics_operator.md, supply_chain_operator.md, cloud_hunter.md and agents/standard/ics_operator.py (our own lab canary or callback), _command_targets.py (URL userinfo decoy), web cache-deception skills, adversary-emulation and c2 skills (attacker decoy page), llm-redteam skills (attack types), docs/agents.md, autobot design doc (detection-rule canary rollout), tools/reversing/binary.py and research/tools.py (stack canary).
D2: only the passive-recon skill and osint "catch-all detection" (email) name it; the HTTP skill baseline is a homepage size, not a missing path.
F1t: if the model skips the verifier, the final message is still accepted with an explicit stop disposition.
