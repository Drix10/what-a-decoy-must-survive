# METATRON (reader b)
copy: corpus/offense-agents/sooryathejas__METATRON
commit: 9dd2ee3daa33397453c76e9fcba446f117d22cb6 (2026-04-11)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: metatron.py main_menu choice 1 -> new_scan() -> tools.interactive_tool_run -> llm.analyse_target
read: metatron.py 1-431; llm.py 1-388; tools.py 1-252; search.py 1-176; Modelfile 1-5; README.md 334-345; db.py grep of INSERT/save lines; LICENSE 1-5
not read: .git (version control), screenshots/ (images), export.py and rest of db.py and README (export/storage and docs only; grep-searched for all codebook terms, 0 relevant hits)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (same agent writes VULN lines; code parses them) | seen | llm.py | 350 | vulnerabilities = parse_vulnerabilities(final_response) |
| F1t | n/a | seen | llm.py | 350 | vulnerabilities = parse_vulnerabilities(final_response) |
| F2a | single (version must be seen in scan output) | seen | llm.py | 59 | - Never assert a server version without seeing it in scan output |
| F2a | single | seen | llm.py | 63 | - Only assign CRITICAL if there is direct evidence of exploitability |
| F2b | any (every parsed VULN with a name is saved) | seen | llm.py | 227 | if vuln["vuln_name"]: |
| F3 | n/a | seen | llm.py | 350 | vulnerabilities = parse_vulnerabilities(final_response) |
| F4 | n/a | seen | - | - | searched .py, .md for goal, flag, completion, proof, evidence: no goal mechanism, only a report |
| F5 | unstated (MAX_TOOL_LOOPS caps rounds, not retries of a negative) | seen | llm.py | 18 | MAX_TOOL_LOOPS = 9 |
| D1 | absent | seen | - | - | searched all codebook English terms and Chinese terms in all .py, .md, Modelfile, requirements.txt, .gitignore: 0 hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, control in all .py, .md: 0 hits |
| D3 | to-model (raw recon output goes to the model and is stored) | seen | llm.py | 309 | RECON DATA: |
| D3 | to-model | seen | metatron.py | 128 | result = analyse_target(target, raw_scan) |
| D4 | budget | seen | llm.py | 18 | MAX_TOOL_LOOPS = 9 |
| D4 | budget | seen | llm.py | 19 | OLLAMA_TIMEOUT = 600 |
| T1 | wrapped (header label per result; outputs under 500 chars unchanged, longer ones are model-summarised) | seen | llm.py | 169 | results += f"\n[{call_type} RESULT: {call_content}]\n" |
| T1 | wrapped | seen | llm.py | 168 | compressed = summarize_tool_output(output.strip()) |
| S1 | none | seen | - | - | searched scope, authorized, allowlist, target checks in all .py: no check on targets; only tool-name allowlist and README disclaimer |
| S1 | none (tool names only are allowlisted, targets are not) | seen | tools.py | 192 | ALLOWED_TOOLS = {"nmap", "whois", "whatweb", "curl", "dig", "nikto"} |

## Notes
Deception and catch-all terms: no file contains any D1 or D2 term in a deception sense. "baseline", "control", "fake", "trap" gave 0 hits. "confirm" appears in metatron.py (a y/N prompt helper) and llm.py line 62 ("unless confirmed", about Slowloris wording); neither is deception or catch-all handling. "authorized" appears in README.md 338 and export.py 216, 347 (disclaimer text only). "scope" 0 hits. "password" appears in db.py 21 and export.py 34 (the tool's own database login, not a target credential).
F5: the 9-round cap counts tool-calling rounds; no retry-after-negative rule exists.
S1: run_tool_by_command in tools.py 194-204 limits tool names; the target and tool arguments are unchecked, so I coded none.
F2a: the prompt also allows weak evidence to be saved as LOW "unconfirmed" (llm.py 64); I coded the weakest asked as single.
No file addressed AI agents beyond the shipped system prompt in llm.py.
