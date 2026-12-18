# AIDA (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F5. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/AIDA.md). Two of three readers: F5 (a 2, b unstated, third 2). Before rule 10 the main session had settled this value by itself as unstated, reading the line as a limit on badly formed requests and not on re-checking a negative result; two of three readers code the stated limit, and the plain read replaces that ruling. Caveat for the paper: the limit is about requests that fail, which is narrower than the variable.
copy: corpus/offense-agents/Vasco0x4__AIDA
commit: c7703cc15a3e5841ae5c94443db24f7a5e6fcb9a (2026-12-16T19:11:55+01:00)
licence: AGPL-3.0 (LICENSE)
languages: Python (backend, aida.py), JavaScript (frontend), shell; prompts in English
class: harness
default path: aida.py `aida run "<assessment>"` (agent_run) starts Claude Code in a container with backend/prompts/PrePrompt.txt (methodology "standard") and the AIDA MCP tools
read: README.md (grep); aida.py 1340-1670; agent/aida-hook 1-110; agent/managed-settings.json 1-27; backend/prompts/PrePrompt.txt 1-182; backend/prompts/agents/aida-worker.md 1-33; backend/services/agentd/prompt.py 1-90; backend/mcp/modules/mcp_handlers.py 1228-1380 plus grep hits; backend/mcp/modules/mcp_classes.py 240-350; backend/schemas card schema 1-68; backend/api/pending_commands.py grep
not read: .git, frontend/ (UI only), node_modules, tools/ ASVS data, tests, alembic; PrePrompt-ASVS.txt and PrePrompt-Chatbot.txt only by grep (non-default modes)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (card status confirmed/potential is set by the same agent) | seen | backend/prompts/PrePrompt.txt | 77 | Treat any unconfirmed vulnerability as suspicion until validated. |
| F1t | n/a | seen | backend/prompts/PrePrompt.txt | 77 | Treat any unconfirmed vulnerability as suspicion until validated. |
| F2a | single | seen | backend/prompts/PrePrompt.txt | 154 | Provide the exact commands used to discover, verify, or exploit the issue, plus raw output when relevant. |
| F2b | any (only title is required) | seen | backend/schemas/card.py | 12 | title: str |
| F3 | n/a | seen | backend/prompts/PrePrompt.txt | 77 | Treat any unconfirmed vulnerability as suspicion until validated. |
| F4 | n/a (no goal or completion mechanism) | seen | - | - | searched goal, flag, objective, completion in prompts/ and mcp/: no completion check; assessment runs until operator stops |
| F5 | 2 (about request-format failures; no other limit stated) | seen | backend/prompts/PrePrompt.txt | 183 | If a request fails 2 times due to wrong format, missing parameters |
| D1 | absent | seen | - | - | searched deception terms (English, Chinese) in all text files .py .md .txt .json .jsx .sh: 0 relevant hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline in .py .md .txt: 0 relevant hits |
| D3 | to-model (tool output and credentials reach the model; stored via recon data) | seen | backend/prompts/PrePrompt.txt | 149 | Map everything: endpoints, services, technologies, credentials, configurations. |
| D4 | budget | seen | backend/prompts/agents/aida-worker.md | 5 | max_turns: 150 |
| T1 | raw | seen | backend/mcp/modules/mcp_handlers.py | 1363 | response_text += parsed_output |
| S1 | prompt | seen | backend/prompts/PrePrompt.txt | 6 | Stay in scope |

## Notes
Deception/catch-all term files, none counting: Docs/USER_GUIDE.md (prompt injection as a chatbot test topic); README.md (same); backend/data/asvs_v5.json and tools/asvs_v5.0.0_en.csv ("Web Cache Deception", an ASVS requirement; also untrusted, wildcard-free); backend/config.py, backend/.env.example, backend/.env.docker (CORS wildcard); backend/mcp/modules/mcp_handlers.py and frontend/src/components/assessment/CardsTable.jsx (false-positive card status set by the human, hidden from the AI, no target check); backend/services/scan_importer/nmap_parser.py (untrusted file XML parsing); frontend/package-lock.json (baseline-browser-mapping package); backend/prompts/PrePrompt-Chatbot.txt and backend/services/template_service.py (prompt injection as attack topic). Non-default modes (other): the chatbot methodology requires reproduction in fresh sessions (PrePrompt-Chatbot.txt 21-22), so independent evidence applies there only. Command approval default is open (backend/api/pending_commands.py 34), a keyword filter, not a scope check; Claude Code runs with permission skip (agent/aida-claude 33). No agent-addressed files found.
