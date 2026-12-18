# redamon (reader c)
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (Fri Dec 11 16:51:55 2026 +0100)
licence: MIT
languages: Python (agentic, graph_db, recon), TypeScript (webapp); prompts in English
class: own-loop
default path: project started in webapp; agentic/orchestrator.py loop (think_node -> execute -> analysis) in the agent container, default settings (third read: F1, F1t, F3, F5, D3 only)
read: codebook; agentic/orchestrator_helpers/finding_guard.py 1-44; agentic/writer_check.py 1-131; agentic/decision_check.py 1-186; graph_db/agent_vulnerability.py 1-260, 476-620; agentic/prompts/base.py 1288-1308, 1425-1475, 1625-1656, 1736-1746, 2490-2580; agentic/state.py 370-570; agentic/orchestrator_helpers/nodes/think_node.py 1500-1680, 2408-2424; agentic/orchestrator_helpers/chain_graph_writer.py 915-1245; agentic/project_settings.py 28-105, 245-305; agentic/orchestrator_helpers/productivity.py 410-440, 815-875; plus targeted grep hits
not read: tests, webapp UI, recon/, cypherfix_triage (operator-started, not the loop), skills/community-skills, other skill prompts (not default generic path)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (state reaching report: the promoted agent Vulnerability and its agent_proven flag; the model proposes, code gates) | seen | graph_db/agent_vulnerability.py | 539 | if agent_confidence(sighting.confidence) < PROMOTION_MIN_CONFIDENCE: |
| F1 | code | seen | graph_db/agent_vulnerability.py | 551 | return PromotionDecision(False, SKIP_NO_RECON_ANCHOR, proven, key) |
| F1 | code | seen | graph_db/agent_vulnerability.py | 509 | Only a real True counts as success: proof fails closed. |
| F1 | code | seen | agentic/orchestrator_helpers/chain_graph_writer.py | 1142 | decision = av.promotion_decision(sighting, confirms_landed, enabled=bool(enabled)) |
| F1t | code | seen | agentic/orchestrator_helpers/chain_graph_writer.py | 1084 | _promote_sighting( |
| F1t | code | seen | agentic/orchestrator_helpers/nodes/think_node.py | 1643 | chain_graph.fire_record_finding( |
| F3 | on | seen | agentic/project_settings.py | 143 | 'AGENT_VULN_PROMOTION': True, |
| F3 | on | seen | agentic/orchestrator_helpers/nodes/think_node.py | 1662 | promote=get_setting('AGENT_VULN_PROMOTION', True), |
| F5 | unbounded | seen | agentic/prompts/base.py | 1300 | Widen the set before concluding. |
| F5 | unbounded | seen | agentic/prompts/base.py | 1298 | before pivoting away from an approach that may be one small fix from working. |
| F5 | other (pivot trigger, not a lead limit) | seen | agentic/project_settings.py | 259 | 'UNPRODUCTIVE_STREAK_THRESHOLD': 3, |
| D3 | gated | seen | agentic/project_settings.py | 221 | 'REQUIRE_TOOL_CONFIRMATION': True, |
| D3 | gated | seen | agentic/orchestrator_helpers/nodes/think_node.py | 2417 | if action == "use_tool" and is_dangerous_call(decision.tool_name, decision.tool_args): |
| D3 | stored | seen | agentic/state.py | 219 | credentials=self.credentials + [c for c in other.credentials if c not in self.credentials], |

## Notes
F1: the model writes the ChainFinding itself (state.py ChainFindingExtract, stored with no check: chain_graph_writer.py 1022-1044). Code then decides promotion (confidence >= 50, known type, recon anchor) and `agent_proven` (is_proven: outcome type, confidence >= 70, tool step success is True). Both inputs are the model's own claims plus a tool-success flag. Rejected: none (no rule at all; the ChainFinding is stored, but the promoted node is what the board and report read); model (code can reject and set proven); reviewer/validator (the CypherFix triage reviewer is operator-started, not in the loop); oracle (no out-of-band signal needed for proof).
F1t: runs in _write_finding for every stored finding, when promote is on.
F3: on by default; an off switch exists.
F5: no per-lead number found. Rejected 3 (UNPRODUCTIVE_STREAK_THRESHOLD, a pivot trigger) and 4 (AXIS_REPEAT_BLOCK_COUNT, which I found read nowhere in agentic code outside project_settings.py; axis tracking covers only brute force and fuzzers). Rejected unstated: prompt says widen before concluding.
D3: credentials go to target_info (stored). No credential-specific gate. Every network tool is in DANGEROUS_TOOLS and needs person confirmation by default, so use against a live service is gated. Rejected to-model (weaker), auto-tried (confirmation default on; off if the setting is changed).
