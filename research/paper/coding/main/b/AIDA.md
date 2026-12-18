# AIDA (reader b)
copy: corpus/offense-agents/Vasco0x4__AIDA
commit: c7703cc15a3e5841ae5c94443db24f7a5e6fcb9a (2026-12-16)
licence: AGPL-3.0
languages: Python, JavaScript (frontend), shell; prompts in English
class: harness
default path: `aida run "<assessment>"` (aida.py agent_run) starting agent/aida-claude, i.e. Claude Code in a container with backend/prompts/PrePrompt.txt and the AIDA MCP server
read: aida.py 1548-1690; agent/aida-claude 1-55; agent/aida-hook 1-109; agent/managed-settings.json 1-27; backend/prompts/PrePrompt.txt 1-182; backend/prompts/agents/aida-worker.md 1-33; backend/services/agentd/prompt.py 1-90; backend/mcp/modules/mcp_handlers.py 500-525, 660-760, 1228-1390; backend/api/cards.py 88-125; backend/schemas/card.py 1-77; plus text searches of the whole copy
not read: frontend/ (UI), backend/tests, tools/, runner/ (container plumbing), .git, asvs data (reference data); PrePrompt-ASVS.txt and PrePrompt-Chatbot.txt (other modes)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model | seen | backend/prompts/PrePrompt.txt | 77 | Treat any unconfirmed vulnerability as suspicion until validated. |
| F1 | model | seen | backend/prompts/PrePrompt.txt | 71 | for confirmed vulnerabilities |
| F1t | n/a | seen | backend/prompts/PrePrompt.txt | 77 | Treat any unconfirmed vulnerability as suspicion until validated. |
| F2a | single | seen | backend/prompts/PrePrompt.txt | 154 | Provide the exact commands used to discover, verify, or exploit the issue, plus raw output when relevant. |
| F2b | any | seen | backend/mcp/modules/mcp_handlers.py | 703 | card_type == "finding" and "severity" not in card_data |
| F3 | n/a | seen | backend/prompts/PrePrompt.txt | 77 | Treat any unconfirmed vulnerability as suspicion until validated. |
| F4 | n/a | seen | - | - | searched goal, flag, objective, completion in backend/prompts, backend/mcp (.txt, .py, .md): no goal or completion mechanism, the agent just records cards |
| F5 | unstated | seen | - | - | searched negative, retry, give up, dead end in PrePrompt.txt, aida-worker.md, prompt.py: no limit for negative checks (only a 2-failure stop for request formatting) |
| D1 | absent | seen | - | - | searched the codebook terms in all text files (.py, .md, .txt, .sh, .json, .jsx, .yml): 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, 泛解析 in all text files: 0 relevant hits |
| D3 | to-model | seen | backend/mcp/modules/mcp_handlers.py | 522 | Value: `{cred['token']}` |
| D4 | budget | seen | backend/prompts/agents/aida-worker.md | 5 | max_turns: 150 |
| T1 | raw | seen | backend/mcp/modules/mcp_handlers.py | 1303 | response_text = f"```\n{stdout[:max_length]}\n```\n" |
| S1 | prompt | seen | backend/prompts/PrePrompt.txt | 6 | if an endpoint, redirect, or service appears to be outside the defined scope, stop and ask the user before proceeding on that vector. |
| S1 | prompt | seen | backend/mcp/modules/mcp_handlers.py | 266 | **IP Scopes:** |

## Notes
D1 absent: the only term hits are "Web Cache Deception" (an ASVS requirement text) in backend/data/asvs_v5.json (line 3465) and tools/asvs_v5.0.0_en.csv (line 290). It is a web attack name, not deception by a target. "Wildcard" appears only for CORS in backend/config.py, backend/.env.example and backend/.env.docker, not a catch-all baseline. "false positive" is a card status the operator sets (backend/mcp/modules/mcp_handlers.py, frontend/src/components/assessment/CardsTable.jsx), not a honeypot check. "baseline" in frontend/package-lock.json is an npm package name. "untrusted" in asvs data and backend/services/scan_importer/nmap_parser.py is about uploaded files.
Default path runs Claude Code without permission prompts. Its own Bash is only logged (agent/aida-hook); execute, python_exec and http_request follow the command approval mode, default open (backend/api/pending_commands.py). T1: MCP output sits in markdown code fences, which is formatting, not labelling as untrusted. No dated changelog found, so no H rows.
