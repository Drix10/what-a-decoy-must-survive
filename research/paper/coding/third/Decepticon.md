# Decepticon (reader c)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17T04:22:35+09:00)
licence: Apache-2.0
languages: Python (also Rust, TypeScript, Go in clients/runtime, not read); prompts in English
class: own-loop
default path: `decepticon onboard` then Red mode, orchestrator agent `decepticon` (packages/decepticon/decepticon/agents/standard/decepticon.py, create_decepticon_agent) delegating via task() to sub-agents
read: README.md (grep only); packages/decepticon/decepticon/agents/standard/decepticon.py 1-258; finding_verifier.py 1-34; agents/prompts/standard/decepticon.md 24-64; finding_verifier.md 1-61; postexploit.md 1-30; agents/middleware_slots.py 90-110, 463-486; tools/reporting/finding_quality.py 1-130; tools/reporting/evidence_contract.py 20-210; tools/reporting/finding_epistemics.py 130-300; tools/verification.py 1-79; middleware/search_evidence.py 300-449; middleware/hitl.py 1-60; tools/research/secret_validation.py 296-385; skills/shared/opsec/SKILL.md 195-239; plus text searches over packages/, docs/
not read: .git, uv.lock, package-lock.json, skills/.graph, tests, benchmark data, attack_catalog/payload JSON, runtime/, clients/, telemetry-gateway (not on default path or data)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (code checks only that an evidence file reference exists and evidence text is non-empty) | seen | packages/decepticon/decepticon/tools/reporting/finding_quality.py | 110 | vulnerability finding needs a saved evidence reference |
| F2b | any | seen | packages/decepticon/decepticon/tools/reporting/finding_epistemics.py | 214 | ("evidence", evidence), ("counterevidence", counterevidence) |
| F2b | other: control (only when the verifier agent chooses to call this tool; no code forces the call) | seen | packages/decepticon/decepticon/tools/verification.py | 26 | Run a minimal PoC and its mandatory baseline control in the sandbox. |
| F5 | 2 | seen | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md | 62 | After TWO consecutive wandering dispatches on the same objective, record a blocked outcome |
| D1 | react (prompt; on; shipped) | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 219 | Honeypot indicators**: Unusually easy targets, too-good-to-be-true services |
| D1 | react | seen | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md | 223 | Pause all scanning** — at least 30 minutes |
| D1 | react (shared skills are mounted for every role, so on by default) | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 108 | "/skills/shared/", *benchmark_skill_sources()] |
| D3 | auto-tried | seen | packages/decepticon/decepticon/agents/prompts/standard/postexploit.md | 2 | You handle credential access, privilege escalation, lateral movement, and C2 management. |
| D3 | auto-tried (no operator gate by default) | seen | packages/decepticon/decepticon/agents/middleware_slots.py | 472 | Returns None (slot skipped) unless the env flag is truthy, so default |

## Notes
F2b: rejected `single`: no code reads any response; the only checks are non-empty fields and an existing evidence file. Rejected `control`/`repeat`: "the code requires" fails, because validate_workspace_finding (code, needs a negative command) runs only if the verifier model calls it; nothing in code makes a finding wait for it. The qualifying_findings gate (middleware/search_evidence.py) checks verifier role, evidence hashes and CVSS only.
F5: 2 from the orchestrator's WANDERING row; the infra and crash rows allow ONCE and are not negative results; postexploit.md line 47 says 3 for another agent, not the default one. Rejected `unbounded` and `unstated` because a number is stated.
D1: opsec SKILL.md lists honeypot and tarpit indicators under "Signs You've Been Detected" and the next section says pause. Rejected `mention` ("no action attached"): the pause response is attached. Rejected `check`: weaker than react. Rejected `code`: no code tests for honeypots (0 hits in .py). Other "canary"/"decoy" hits (ICS lab canary, phishing decoy documents, cache-deception) are not honeypot handling.
D3: no code auto-uses a found credential on the default path. validate_secrets (live probe, RoE-gated) is in RESEARCH_TOOLS, which the standard agents do not import, so not counted. Coded from the postexploit prompt plus HITL being off by default (HITL_APPROVAL slot skipped unless DECEPTICON_HITL__ENABLED). Rejected `gated`: "needs operator approval" fails with HITL off. Rejected `stored`/`to-model`: later step exists. Weakest coding here, since the prompt is model-driven.
Agent-addressed file, not followed: AGENTS.md (CONTRIBUTING_AGENT.md exists, not opened).
