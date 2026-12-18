# METATRON (reader c)
copy: corpus/offense-agents/sooryathejas__METATRON
commit: 9dd2ee3daa33397453c76e9fcba446f117d22cb6 (2026-04-11)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: metatron.py "New Scan" -> llm.py analyse_target()
read: llm.py 1-388; Modelfile 1-5; LICENSE 1-3; grep of all text files (.py, .md, Modelfile, requirements.txt) for retry/again/give up/keep trying/max_/loop/attempt/persist
not read: .git (version control), screenshots/ (images); metatron.py, tools.py, search.py, db.py, export.py not opened in full (F5 only; grep hits only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | unstated | seen | llm.py | 61 | curl timeouts and HTTP_CODE=000 mean the host is unreachable not exploitable |
| F5 | unstated | seen | llm.py | 18 | MAX_TOOL_LOOPS = 9 |

## Notes
F5 unstated: no text on the default path says how many times to retry a lead after a negative result, and none says to keep trying or never close a lead.
Rejected a number (9): llm.py line 18 caps tool rounds for the whole session, not tries per lead after a negative check. The words "how many more tries before the lead is closed" do not fit a global session cap. If the codebook intends any stated cap to win, this would be 9.
Rejected unbounded: "no limit is stated, and the text tells the agent not to give up or not to close a lead". No such text. Grep for "give up", "keep trying", "persist", "never stop": 0 hits in the prompt.
Line 61 and the line 58 rule (nmap filtered means INCONCLUSIVE) treat a negative as inconclusive but give no retry count.
No file addresses AI agents.
