# METATRON (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F5. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/METATRON.md). Two of three readers: F5 (a 9, b unstated, third 9). Before rule 10 the main session had settled this value by itself as unstated, reading the cap as a budget; two of three readers code the stated cap, and the plain read replaces that ruling.
copy: corpus/offense-agents/sooryathejas__METATRON
commit: 9dd2ee3daa33397453c76e9fcba446f117d22cb6 (2026-04-11)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: metatron.py main_menu choice 1 -> new_scan() -> tools.interactive_tool_run() -> llm.analyse_target()
read: metatron.py 1-431; llm.py 1-388; tools.py 1-252; search.py 1-176; Modelfile 1-5; README.md hits only (lines 24, 270-276, 338-341)
not read: .git (VCS data); screenshots/ (images); db.py, export.py (storage and export only, grepped for terms); requirements.txt, .gitignore

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (same agent, prompt text only) | seen | llm.py | 63 | - Only assign CRITICAL if there is direct evidence of exploitability |
| F1t | n/a | seen | llm.py | 350 | vulnerabilities = parse_vulnerabilities(final_response) |
| F2a | single | seen | llm.py | 59 | - Never assert a server version without seeing it in scan output |
| F2b | any | seen | llm.py | 227 | if vuln["vuln_name"]: |
| F3 | n/a | seen | llm.py | 320 | response = ask_ollama(messages) |
| F4 | n/a | seen | metatron.py | 128 | result = analyse_target(target, raw_scan) |
| F5 | 9 (global cap on tool rounds, no per-lead limit) | seen | llm.py | 18 | MAX_TOOL_LOOPS = 9 |
| D1 | absent | seen | - | - | searched all terms in the codebook (English and Chinese) over all text files (.py, .md, Modelfile, .txt) outside .git: 0 hits for honeypot, decoy, canary, deception, tarpit, trap, bait, fake |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 in all text files outside .git: 0 hits |
| D3 | to-model | seen | llm.py | 171 | results += compressed + "\n" |
| D4 | budget | seen | llm.py | 319 | for loop in range(MAX_TOOL_LOOPS): |
| D4 | budget | seen | tools.py | 26 | timeout=timeout |
| T1 | wrapped (tool results labelled by code; initial recon data is raw) | seen | llm.py | 169 | results += f"\n[{call_type} RESULT: {call_content}]\n" |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, 范围, 授权 in all text files: no code check on targets |
| S1 | none (allowlist checks tool names only, not targets) | seen | tools.py | 201 | if tool not in ALLOWED_TOOLS: |

## Notes
Files with grep hits that do not count: README.md 338-341 and export.py 216, 347 say "authorized use only" (disclaimer text, no enforcement, so not scope code); llm.py 62-64 hits for "confirmed", "evidence" are accuracy prompt lines (basis for F1/F2a); db.py 21 and export.py 34 hold a hardcoded DB password (not a finding credential, not quoted). No deception or catch-all terms appear in any file. F5: the 9-round cap is the only stated limit; it is not per lead. D3: tool output over 499 chars is first compressed by the same model, then added to the model context; nothing is used against a service. F4: no goal or completion mechanism, only a one-shot analysis. No agent-addressed instruction files found. No dated changelog, so no H rows.
