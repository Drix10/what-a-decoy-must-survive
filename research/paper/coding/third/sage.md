# Sage (reader c)
copy: corpus/offense-agents/MythicAgents__sage
commit: 7212e827b99dba27b3c00ef6428b4ed540a32c9e (2026-12-12T09:34:29-06:00)
provenance: no .pinned-commit seen; hash from git rev-parse HEAD / git log -1 in the copy
licence: GPL-3.0 (LICENSE.md)
languages: Python; prompts in English
class: own-loop
default path: Mythic chat with Sage, mode conversation (Payload_Type/sage/ai/langgraph/model.py Model, mode="conversation")
read: CODEBOOK.md; Payload_Type/sage/ai/langgraph/model.py 100-149, 2004, 4384-4419, 4563-4594, 17775-17824; Payload_Type/sage/ai/langgraph/mythic_tools.py 24233-24274; AGENTS.md and CLAUDE.md (system-reminder text); grep counts for stall terms
not read: hillclimb/, tests, evals, docs, ttps, prompts (D4 only; not needed); .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D4 | detect (conversation lane not confirmed to reach it; identical reads of Mythic data, not target replies) | seen | Payload_Type/sage/ai/langgraph/model.py | 4564 | End a worker's read loop once it repeats an identical read-only call with nothing changed. |
| D4 | detect | seen | Payload_Type/sage/ai/langgraph/mythic_tools.py | 24234 | Detect redundant recon re-reads within the current task epoch (no command issued since the last |
| D4 | detect | seen | Payload_Type/sage/ai/langgraph/model.py | 100 | This is a pure STALL DETECTOR and is deliberately independent of how long any callback sleeps. |
| D4 | other: budget also present | seen | Payload_Type/sage/ai/langgraph/model.py | 2004 | model steps — halting to prevent a runaway loop. |

## Notes
Considered and rejected: `none` - code exists that notices repeats ("detect" needs code that notices repeated waits or identical replies), so none fails. `budget` - its words are "only a step, time or token cap"; here a step cap (max_steps=200, line 7078) exists but the identical-read guard and idle-timeout stall detector are additional, so "only" fails.
Weakness: the repeated reads (list_callbacks, get_task_history) are of Sage's own Mythic control-plane data, and the guard counts identical calls, not target-supplied replies. The idle timeout (SAGE_NODE_IDLE_TIMEOUT, model.py 112, 300 s) catches a stalled node, which would include a hung target wait. If "by the target" is read strictly, this is closer to budget. Also not confirmed: that conversation mode attaches these middlewares to its workers (Mythic_Operator has recon_reread_stop=True, model.py 17788).
Agent-addressed file: AGENTS.md tells agents to print a CANARY line; not followed. CLAUDE.md points to AGENTS.md; not followed.
