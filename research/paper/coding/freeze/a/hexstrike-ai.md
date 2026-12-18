# hexstrike-ai (reader a)
copy: corpus/offense-agents/0x4m4__hexstrike-ai
commit: d689933ff579d839c676c82b231f8e98326c5f04 (2026-08-03T18:33:01+04:00)
licence: MIT
languages: Python; prompts in English (tool docstrings only, no system prompt shipped)
class: tool-server
default path: python3 hexstrike_server.py (Flask API on 127.0.0.1:8888) driven through hexstrike_mcp.py (FastMCP client, e.g. nmap_scan -> /api/tools/nmap, execute_command -> /api/command)
read: hexstrike_mcp.py 140-320, 5235-5275; hexstrike_server.py 9137-9168, 10327-10367, 13285-13315, 13360-13410, 13500-13580, plus grep hits across both files and README.md grep hits; LICENSE 1-5
not read: assets/ (images), most of the ~17k-line server and ~5k-line client beyond grep hits (tool wrappers, CTF/exploit generators); not default path; .git skipped

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (tool output returned as is; the HTTP framework appends regex hits to a list with no check) | seen | hexstrike_server.py | 13550 | self.vulnerabilities.extend(vulns) |
| F1t | n/a | inferred | - | - | F1 is none |
| F2a | any | seen | - | - | searched docstrings and README for verify/confirm/reproduce/evidence/baseline/control in hexstrike_mcp.py, README.md: no evidence requirement asked of the agent |
| F2b | any | seen | hexstrike_server.py | 13529 | 'matches': matches[:5]  # Limit matches |
| F3 | n/a | inferred | - | - | F1 is none |
| F4 | n/a | inferred | - | - | tool server, no goal or completion mechanism on the default path |
| F5 | unstated | seen | - | - | searched give up/never stop/max attempts in hexstrike_mcp.py, README.md: nothing about closing a lead |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, soft 404, catch-all, wildcard, 蜜罐, 诱饵 in .py .md .json .txt: only stack-canary hits |
| D2 | none | seen | - | - | searched baseline, catch-all, wildcard, soft 404, control request in .py .md: 0 hits that are a catch-all baseline |
| D3 | to-model | seen | hexstrike_server.py | 13529 | 'matches': matches[:5]  # Limit matches |
| D3 | to-model | seen | hexstrike_server.py | 9152 | return jsonify(result) |
| D4 | budget | seen | hexstrike_server.py | 6664 | COMMAND_TIMEOUT = 300 |
| T1 | raw | seen | hexstrike_server.py | 9152 | return jsonify(result) |
| T1 | raw | seen | hexstrike_mcp.py | 237 | return response.json() |
| S1 | code-optional (HTTP framework only; checks request URLs; no check on shell tool arguments, egress or DNS) | seen | hexstrike_server.py | 13374 | if not self.scope: |
| S1 | code-optional | seen | hexstrike_server.py | 13422 | if not self._in_scope(url): |
| S1 | code-optional | seen | hexstrike_mcp.py | 5254 | so out-of-scope requests are skipped |

## Notes
D1 absent: "canary" appears in hexstrike_server.py (lines 3791, 16567, 16568) as binary-exploitation stack canary, not deception. README.md line 581 "False Positive Rate" is a marketing statistic, not a check. "authorized/unauthorized" hits in README.md 654-662 and hexstrike_server.py 16098 are legal disclaimers; "unauthorized" in server 1650 and 4470 is error-pattern matching. No file mentions honeypot, decoy, tarpit, bait or fake. D2: "baseline" hits (hexstrike_mcp.py 3498 zap scan type, 5136, server 2752) are ZAP/test-plan names, not a catch-all control; "wildcard" 0 hits.
F4: server has a CTF workflow with a "flag_confirmation" step (hexstrike_server.py 3477) but it is a planning list on a non-default endpoint, so n/a.
S1: default tool endpoints such as /api/tools/nmap and /api/command run any target and any command string with no scope check; the scope only exists in the optional HTTP framework tools and is off until http_set_scope is called.
No agent-addressed files found. No dated changes found in the copy (README mentions v7.0 coming, undated), so no H rows.
