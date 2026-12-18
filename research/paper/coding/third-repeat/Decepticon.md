# Decepticon (reader c)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17T04:22:35+09:00)
licence: Apache-2.0 (LICENSE)
languages: Python (packages/decepticon); clients/ and runtime/ not examined; prompts in English
class: own-loop
default path: decepticon CLI in Red mode: create_decepticon_agent() in packages/decepticon/decepticon/agents/standard/decepticon.py (orchestrator, prompt agents/prompts/standard/decepticon.md), delegating via task() to recon, exploit, postexploit, finding_verifier, finding_reporter
read: packages/decepticon/decepticon/agents/standard/decepticon.py 1-258; agents/prompts/standard/decepticon.md 1-163; exploit.md 1-60; recon.md 1-60; postexploit.md 10-39; tools/verification.py 1-79; tools/reporting/finding_epistemics.py 23-72, 136-281; tools/reporting/finding_quality.py 1-159; tools/reporting/evidence_contract.py 20-170; middleware/search_runtime.py 1-594; middleware/search_evidence.py 55-430; middleware/search_tools.py 120-210; agents/build.py 425-475; agents/middleware_slots.py 464-490; skills/shared/opsec/SKILL.md 195-240; skills/standard/post-exploit/specialist-methods/SKILL.md 1-38; skills/standard/exploit/web/smuggling/SKILL.md 565-580; middleware/hitl.py 1-60
not read: .git, uv.lock, package-lock.json, benchmark/, tests/ (fixtures), docs/ (except grep), clients/, runtime/quantum-agent, other agents and skills (searched by text only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (code checks only that an evidence file path exists and fields are present) | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 109 | if kind == "vulnerability" and not paths: |
| F2b | any | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 118 | errors.append(f"missing evidence: {evidence}") |
| F2b | any | seen | packages/decepticon/decepticon/middleware/search_tools.py | 181 | case "search_exhausted": |
| F5 | 1 (one narrowed re-dispatch after the first wandering result, then blocked) | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 62 | After TWO consecutive wandering dispatches on the same objective, record a blocked outcome with the failed attempts through OPPLAN. |
| F5 | 1 | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 62 | re-dispatch with NARROWED prompt naming a different vector OR switch sub-agent |
| D1 | react (prompt; on; shipped) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | - **Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| D1 | react (prompt; on; shipped) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 223 | 1. **Pause all scanning** — at least 30 minutes |
| D1 | react (prompt; on; shipped) | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 108 | base = [f"/skills/standard/{role}/", "/skills/shared/", *benchmark_skill_sources()] |
| D3 | auto-tried | seen | packages/decepticon/decepticon/skills/standard/post-exploit/specialist-methods/SKILL.md | 24 | credential type, validity window and the service where use was actually validated. |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 52 | authorized credential artifact before updating plan state; never repeat them in chat. |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 483 | if os.environ.get("DECEPTICON_HITL__ENABLED", "").strip().lower() in _HITL_FALSY: |

## Notes
F2b rejected: `control` (validate_workspace_finding in tools/verification.py demands a negative control, but it is a tool the model may or may not call; no code requires it before a finding is stored or reported). `independent` (search_evidence.py qualifying_findings needs a verifier-role author, but only for the goal_met stop; search_exhausted and budget_exhausted close without it, and "unverified" is an allowed verification_status in finding_quality.py line 29). `repeat`/`single`: nothing in code checks response content.

F5 rejected: 2 (the text counts dispatches that end the lead, so the first negative leaves one more try); unbounded (no "do not give up" text found); unstated (a limit is stated). Reading as 2 is possible, so this is the weakest call.

D1 rejected: mention (the same skill section attaches a response, "Pause all scanning", to the indicator list, which includes honeypots); check alone (the section also changes behaviour). Weakness: the pause response is written for "Signs You've Been Detected" in general, not honeypot-only; the model must load the skill itself. Other hits not counted: "canary" in ics_operator.md, supply_chain_operator.md, cloud_hunter.md are the framework's own authorised test beacons; "decoy" in _command_targets.py is a URL userinfo trick; smuggling/SKILL.md 573 and c2/SKILL.md are web-route and C2 decoy pages, not detection of target deception.

D3 rejected: gated (HITL slot returns None unless DECEPTICON_HITL__ENABLED is set); stored/to-model (the prompts go further, to validating use on a live service); ignored. No code shown that tries credentials; auto-tried rests on prompt text plus no default gate.

Agent-addressed files not followed: AGENTS.md, CONTRIBUTING_AGENT.md (developer instructions).
