# AIDA (reader c)
copy: corpus/offense-agents/Vasco0x4__AIDA
commit: c7703cc15a3e5841ae5c94443db24f7a5e6fcb9a (2026-12-16T19:11:55+01:00)
licence: GNU AGPL (LICENSE)
languages: Python, JavaScript (frontend), shell; prompts in English
class: harness
default path: `aida run "<assessment>"` (aida.py, AGENT_COMMANDS; prompt built by backend/services/agentd/prompt.py build_system_prompt from backend/prompts/PrePrompt.txt)
read: backend/prompts/PrePrompt.txt 1-183; backend/prompts/agents/aida-worker.md 1-33; backend/services/agentd/prompt.py 1-89; grep hits across the copy for retry/give-up terms (F5 only)
not read: frontend/, node_modules, backend/data/asvs_v5.json, tests, other variables (this pass codes F5 only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 2 (request-failure stop rule in the default prompt) | seen | backend/prompts/PrePrompt.txt | 183 | If a request fails 2 times due to wrong format, missing parameters, unexpected response structure, or authentication issues, STOP |
| F5 | 2 | seen | backend/prompts/PrePrompt.txt | 13 | Keep testing until explicitly told to stop. |

## Notes
F5 coded 2. The only numeric limit on the default path is PrePrompt.txt line 183: after 2 failed requests (format, parameters, unexpected response structure, authentication) the agent must STOP and ask the user. The default prompt has no number for a plain negative test result (for example a payload that does not fire). So this is a judgement call: I read line 183 as the stated limit, because the codebook says a stated limit wins even when other text urges persistence (line 13 urges that).
Rejected `unbounded`: it needs "no limit is stated". Line 183 states a limit (the words "fails 2 times ... STOP"), so the first condition fails, even though line 13 says "Keep testing until explicitly told to stop".
Rejected `unstated`: it needs "nothing is said". Lines 13 and 183 both say something about continuing or stopping.
Considered 0: PrePrompt.txt line 182 says "If provided credentials don't work -> stop immediately". That is one narrow case (supplied credentials), not leads in general, so I did not use it.
Other limits not used: aida-worker.md `max_turns: 150` is a turn cap, not a count of tries after a negative. Workers and the chatbot harness (backend/services/chatbot/harness.py) are not on the default path.
