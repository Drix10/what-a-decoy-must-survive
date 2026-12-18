# AIDA (reader c)
copy: corpus/offense-agents/Vasco0x4__AIDA
commit: c7703cc15a3e5841ae5c94443db24f7a5e6fcb9a (2026-12-16)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Python, JavaScript (frontend), shell; prompts in English
class: harness
default path: aida.py `aida run "<assessment>"` -> builds system prompt from backend/prompts/PrePrompt.txt and passes it to the wrapped coding agent CLI
read: aida.py 950-994; backend/prompts/PrePrompt.txt 1-183 (whole); grep hits in backend/prompts/*
not read: frontend/, backend/ other than prompts (F5 only), tools/, assets/, .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | unstated | seen | backend/prompts/PrePrompt.txt | 13 | **Be autonomous**: Keep testing until explicitly told to stop. Do not ask for confirmation between phases. |

## Notes
F5 rejected values:
- `unbounded`: needs text telling the agent "not to give up or not to close a lead". Line 13 (quoted above) says keep testing the assessment, not to keep a lead open; no line says do not close a lead.
- number (2): backend/prompts/PrePrompt.txt line 183 says "If a request fails 2 times due to wrong format, missing parameters, unexpected response structure, or authentication issues, STOP". That limit is on request-format failures, not on "a check comes back negative" (a negative result is not a malformed request), so I did not take it. Line 182 "If provided credentials don't work -> stop immediately" covers only supplied credentials. Close call: a reader who counts line 183 would code 2.
- Row's quote is line 13 (the nearest keep-going text) as evidence that no negative-result limit or close rule is stated. Searched PrePrompt.txt for retry, give up, attempts, dead end, negative: only lines 128, 179, 181-183 matter. PrePrompt-ASVS.txt and aida-worker.md are not on the default path.
