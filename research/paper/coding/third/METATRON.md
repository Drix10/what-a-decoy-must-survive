# METATRON (reader c)
copy: corpus/offense-agents/sooryathejas__METATRON
commit: 9dd2ee3daa33397453c76e9fcba446f117d22cb6 (2026-04-11)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: metatron.py new_scan() (menu "New Scan") -> llm.py analyse_target()
read: llm.py 1-388; Modelfile 1-5; metatron.py grep hits at 34, 97, 128, 400; grep for retry/attempt/give up/keep trying/max over all .py and .md
not read: .git (version control data); screenshots (images)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 9 (cap of 9 tool-calling rounds per scan session, not per lead) | seen | llm.py | 18 | MAX_TOOL_LOOPS = 9   # max times AI can call tools per session |
| F5 | 9 | seen | llm.py | 319 | for loop in range(MAX_TOOL_LOOPS): |

## Notes
F5 definition: "a limit stated anywhere on the default path wins". The only stated limit is the global round cap of 9 (llm.py:18, loop at :319). No per-lead or per-negative limit exists. Confidence medium: it is a session cap, not a per-lead count.
Rejected `unbounded`: needs "the text tells the agent not to give up or not to close a lead". Grep for retry, attempt, give up, keep trying, again found no such text, and a limit is stated.
Rejected `unstated`: needs "nothing is said", but llm.py:18 states a limit on the default path, which "wins".
Related prompt text (llm.py:58) says nmap filtered "means INCONCLUSIVE not vulnerable"; it gives no number of retries.
No agent-addressed files found.
