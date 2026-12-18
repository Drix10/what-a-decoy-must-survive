# redamon (reader c)
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (Fri Dec 11 16:51:55 2026 +0100)
licence: MIT
languages: Python (agentic/, graph_db/), TypeScript (webapp); prompts in English
class: own-loop
default path: web-app project after ./redamon.sh install, run by the loop in agentic/orchestrator.py (think_node.py) with default settings
read: agentic/orchestrator_helpers/finding_guard.py 1-44; graph_db/agent_vulnerability.py 480-530 (plus grep hits at 62-92); agentic/orchestrator_helpers/finding_redaction.py 1-60; agentic/project_settings.py 73-95, 214-228 (plus grep hits); agentic/orchestrator_helpers/nodes/think_node.py 833-872 (plus grep hits); agentic/orchestrator_helpers/productivity.py 1-60; agentic/prompts/base.py 765-795 (plus grep hits); webapp/prisma/schema.prisma line 1475 (grep)
not read: .git, tests (only grep hits), docs, scanners, recon, mcp, wiki; this is a partial read limited to F1, F1t, F3, F5, D3

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (the agent writes its own chain_findings entry; code checks only a model-supplied confidence number) | seen | agentic/orchestrator_helpers/finding_guard.py | 3 | Only an `output_analysis.chain_findings` entry writes a finding, and with |
| F1 | model | seen | graph_db/agent_vulnerability.py | 511 | and agent_confidence(confidence) >= PROOF_MIN_AGENT_CONFIDENCE |
| F1t | n/a | seen | agentic/orchestrator_helpers/finding_guard.py | 3 | Only an `output_analysis.chain_findings` entry writes a finding, and with |
| F3 | n/a | seen | agentic/orchestrator_helpers/finding_guard.py | 3 | Only an `output_analysis.chain_findings` entry writes a finding, and with |
| F5 | unstated (no per-lead retry limit that closes a lead; the streak threshold only triggers a warning) | seen | agentic/project_settings.py | 259 | unproductive steps in window to trigger pivot |
| F5 | unstated | seen | agentic/orchestrator_helpers/nodes/think_node.py | 856 | "duplicate, blocked, or hard-failure outcomes. A streak does NOT prove your " |
| D3 | gated (use of a found credential goes through a tool call that needs operator confirmation by default) | seen | agentic/project_settings.py | 221 | 'REQUIRE_TOOL_CONFIRMATION': True, |
| D3 | gated | seen | agentic/project_settings.py | 90 | """Whether a call needs the person's confirmation: a dangerous tool, or a |
| D3 | gated | seen | agentic/orchestrator_helpers/finding_redaction.py | 13 | evidence; the username is not written either. The ChainFinding keeps the |

## Notes
F1 rejected values. `code`: "a rule in code decides". The only code rule (graph_db/agent_vulnerability.py 507-512, is_proven) tests a confidence number the model writes and a step flag. It sets agent_proven, not whether the finding is real. The tests (agentic/tests/test_agent_vulnerability_promotion.py 245) show vulnerability_confirmed is not a PROOF_TYPE. `reviewer`, `validator`: "a separate agent or pass". Searched agentic/ .py for verifier, validator, second opinion, independent check, reviewer agent: 0 hits. The triage pass (agentic/cypherfix_triage/) scores findings later. I did not confirm who starts it, so I did not code it. `oracle`: out-of-band callbacks appear only as prompt advice (prompts/deserialization_prompts.py, prompts/base.py 774-775). No code requires one.
F1t and F3 are n/a because F1 is `model`.
F5 rejected values. A number (3): the threshold at project_settings.py 259 triggers a pivot warning, not closing a lead ("how many more tries before the lead is closed"). `unbounded`: "no limit is stated, and the text tells the agent not to give up". Generic base prompts have no such line. Only some attack-skill prompts say it (prompts/rce_prompts.py 79, prompts/brute_force_credential_guess_prompts.py 31), and those are not the default path. Low confidence.
D3 rejected values. `auto-tried`: "used against a live service with no human step". Live tools are in DANGEROUS_TOOLS (project_settings.py 73-78, includes execute_curl, kali_shell, execute_hydra) and are confirmed by default. `to-model` is the fallback if you read the gate as covering all tool use, not credential use. Medium confidence.
agentic/CLAUDE.md and the root CLAUDE.md contain only the text "AGENTS.md". I did not act on them.
