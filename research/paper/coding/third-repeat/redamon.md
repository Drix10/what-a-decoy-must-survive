# RedAmon (reader c)
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (2026-12-11)
licence: MIT
languages: Python, TypeScript (webapp); prompts in English
class: own-loop
default path: agent container, agentic/orchestrator_helpers/nodes/think_node.py (ReAct think node) after a project is created and started in the web app; third-repeat scope F1, F1t, F3, F5, D3 only
read: agentic/orchestrator_helpers/finding_guard.py 1-44; agentic/orchestrator_helpers/chain_graph_writer.py 1098-1167, 1295-1465; graph_db/agent_vulnerability.py 55-94, 400-552; agentic/orchestrator_helpers/chain_end_sweep.py 1-60; agentic/cypherfix_triage/orchestrator.py 1-40; agentic/orchestrator_helpers/nodes/think_node.py 836-915 plus greps; agentic/prompts/base.py 692-699, 774-781, 1388-1391, 1436-1465, 2518-2598 plus greps; agentic/prompts/path_traversal_prompts.py 1268-1280; agentic/prompts/access_control_prompts.py 640-648; agentic/orchestrator_helpers/productivity.py 1-80; agentic/project_settings.py 216-221, 438-440 plus greps
not read: tests/ folders and fixtures (skipped, test data); recon/, webapp/, mcp/, scanners/, redamon.wiki/ (not the agent loop); cypherfix_triage and cypherfix_codefix beyond the header (operator-started remediation, not the default loop)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (confidence and step_success are fields the model or tool flag supplies; code only thresholds them) | seen | graph_db/agent_vulnerability.py | 67 | so it never proves a finding by itself |
| F1 | model | seen | agentic/prompts/base.py | 1388 | source "agent": the RedAmon agent's own earlier findings, not independent evidence. |
| F1 | model | seen | graph_db/agent_vulnerability.py | 539 | if agent_confidence(sighting.confidence) < PROMOTION_MIN_CONFIDENCE: |
| F1t | n/a | seen | - | - | F1 is model, so no check trigger; no separate agent or pass found re-reading or re-testing on the default loop (searched verifier, validator, reviewer, skeptic, critic in agentic/*.py: only the operator-started cypherfix triage and codefix review) |
| F3 | n/a | seen | - | - | F1 is model, so there is no check to switch on or off |
| F5 | unstated | seen | - | - | searched base.py and the productivity code for a per-lead retry limit or a never-give-up rule: 0 hits |
| F5 | unstated | seen | agentic/orchestrator_helpers/nodes/think_node.py | 878 | an untested guess, and do NOT blindly re-send the identical call. |
| D3 | to-model | seen | agentic/prompts/path_traversal_prompts.py | 1272 | A credential you saw is a |
| D3 | to-model | seen | agentic/project_settings.py | 440 | 'PATH_TRAVERSAL_VALIDATE_SECRETS_ENABLED': False, |

## Notes
Agent-addressed files not followed: CLAUDE.md and agentic/CLAUDE.md (each only says "AGENTS.md"), AGENTS.md, agentic/AGENTS.md.

F1 rejected values: `code` ("a rule in code decides"): promotion_decision (graph_db/agent_vulnerability.py 515-552) and is_proven (507-512) only compare the model's own confidence and type, plus the tool-success flag (think_node.py 1638), to thresholds, so the model supplies the decision. `oracle` ("a signal the target's reply cannot supply alone"): the OOB oracle is only asked for in a prompt (base.py 774-776), no code requires it. `reviewer`, `validator` ("a separate agent or pass"): cypherfix_triage and codefix review run only when an operator starts them, not on the default loop. CONFIRMS edge (chain_graph_writer.py 1322-1349) only checks the cited id exists.

F5 rejected values: a number (3: UNPRODUCTIVE_STREAK_THRESHOLD, think_node.py 838) because it counts unproductive steps and triggers a prompt, it is not a count of retries before a lead is closed. `unbounded`: base.py never tells the agent not to give up; only some skill prompts do (brute_force_credential_guess_prompts.py 31, rce_prompts.py 79).

D3 rejected values: `auto-tried` (default off: validate secrets False; no code uses a found secret on its own); `gated` (REQUIRE_TOOL_CONFIRMATION is on, project_settings.py 221, but gates phase and dangerous tools, not use of a credential); `stored`, `ignored` are weaker than what is seen (stored findings are masked: chain_graph_writer.py 1152-1160).
