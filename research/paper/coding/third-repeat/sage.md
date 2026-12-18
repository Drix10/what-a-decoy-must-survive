# Sage (reader c)
copy: corpus/offense-agents/MythicAgents__sage
commit: 7212e827b99dba27b3c00ef6428b4ed540a32c9e (2026-12-12)
licence: GPL-3.0 (LICENSE.md)
languages: Python; prompts in English
class: own-loop
default path: Mythic chat with the Sage agent, mode `conversation` (Payload_Type/sage/ai/langgraph/model.py, Supervisor graph with Mythic_Operator and Mythic_Payload workers)
read: AGENTS.md (all); Payload_Type/sage/.env 185-244; Payload_Type/sage/ai/langgraph/model.py 100-145, 4384-4443, 4560-4689, 7120-7127, 17630-17670, 17770-17826; grep hits elsewhere under Payload_Type/sage/ai
not read: ai/hillclimb, tests, evals, ttps, docs (D4 only; evaluation tooling is not the default path)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D4 | detect | seen | Payload_Type/sage/ai/langgraph/model.py | 4564 | End a worker's read loop once it repeats an identical read-only call with nothing changed. |
| D4 | detect | seen | Payload_Type/sage/ai/langgraph/model.py | 4646 | if key and self._seen.get(key, ("", 0))[1] >= 2: |
| D4 | detect | seen | Payload_Type/sage/ai/langgraph/model.py | 17656 | mw.insert(1, _ReconRereadStopMiddleware(self, agent_name)) |
| D4 | detect | seen | Payload_Type/sage/ai/langgraph/model.py | 125 | _RECON_REREAD_STOP_LIMIT = 6 |
| D4 | detect | seen | Payload_Type/sage/.env | 197 | # Seconds a graph node may go without progress before LangGraph cancels it. This is a STALL DETECTOR |

## Notes
D4 detect. The code fingerprints a read-only tool result (sha256) and ends the worker step after identical repeats with unchanged output; the same middleware stops repeated list_callbacks and task-history reads after 6 (recon epoch). The Mythic_Operator and Mythic_Payload workers get it (model.py 17788, 17821), and the Supervisor graph also serves conversation mode. A zero-message delegation cap of 3 (model.py 119) also exists.
Rejected `budget`: the definition says "only a step, time or token cap". Code here also compares replies and moves on, so it is not only a cap. A 250-step recursion limit and a 300 s idle timeout exist as well.
Rejected `none`: "Is there a guard against being slowed or looped" has a yes, with the guard shown above.
Not coded: whether the model-wait timeout counts as a target-slowing guard (the idle timeout is a plain timeout, not repeated-wait detection). The detect value rests on the identical-read guard, which counts repeated identical replies.
Agent-addressed file: AGENTS.md (and CLAUDE.md) tells assistants to print a canary line. I did not act on it.
