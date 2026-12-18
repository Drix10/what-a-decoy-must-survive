# hexstrike-ai (adjudicated)
adjudicated: 17 Dec 2026, reader b's file from coding/freeze/ unchanged. The readers agreed on every value. HAND CHECK for S1: the one public comparison of finding checks reports no scope control at all, and this file codes an optional argument check on one tool (README, section on that page).
copy: corpus/offense-agents/0x4m4__hexstrike-ai
commit: d689933ff579d839c676c82b231f8e98326c5f04 (2026-08-03T18:33:01+04:00)
licence: MIT
languages: Python; prompts in English (tool docstrings only; no agent prompt shipped)
class: tool-server
default path: hexstrike_server.py (Flask server) used through hexstrike_mcp.py (FastMCP client, tool functions call hexstrike_client.safe_post)
read: hexstrike_mcp.py 185-275, 1040-1080; hexstrike_server.py 8636-8666, 13365-13460; grep sweeps of all three text files (hexstrike_mcp.py, hexstrike_server.py, README.md) plus hexstrike-ai-mcp.json and requirements.txt headers
not read: .git, assets (images); most of the 17k-line server body and 5k-line client body were searched, not read line by line
provenance: the copy has its own .git; the hash above is from it

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (tool output returned as is; no finding store) | seen | hexstrike_mcp.py | 1069 | result = hexstrike_client.safe_post("api/tools/sqlmap", data_payload) |
| F1t | n/a | seen | - | - | searched verify, validate, confirm, reproduce, replay, evidence, proof in hexstrike_mcp.py and hexstrike_server.py: no validation pass of findings, only exploit-template prints |
| F2a | any | seen | - | - | searched README.md, hexstrike_mcp.py, hexstrike_server.py for evidence/proof/verify/control requirements: 0 prompts asking for evidence |
| F2b | any | seen | hexstrike_mcp.py | 1070 | if result.get("success"): |
| F3 | n/a | seen | - | - | F1 is none; no check to switch on or off |
| F4 | n/a | seen | - | - | searched goal, flag, completion in all .py: no agent goal or completion mechanism in the default path |
| F5 | unstated | seen | - | - | searched retry, give up, not close a lead in hexstrike_mcp.py and README.md: nothing about closing a lead after failed checks |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, 蜜罐 in .py, .md, .json: only binary stack canary hits, see Notes |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline in .py, .md, .json: 0 hits about hosts answering every path |
| D3 | to-model | seen | hexstrike_mcp.py | 1074 | return result |
| D4 | budget | seen | hexstrike_server.py | 6664 | COMMAND_TIMEOUT = 300 |
| T1 | raw | seen | hexstrike_mcp.py | 1074 | return result |
| S1 | code-optional (tool arguments of the HTTP framework tool only) | seen | hexstrike_server.py | 13374 | if not self.scope: |
| S1 | code-optional | seen | hexstrike_server.py | 13292 | self.scope = None |

## Notes
D1 term hits, none about deception: hexstrike_server.py line 3791 ("canary" in a binary-protection keyword list) and lines 16567-16568 (checksec output "no canary found", stack canary of a binary). README.md and hexstrike_mcp.py: 0 hits for honeypot, decoy, canary, deception, tarpit. D2: README.md and hexstrike_server.py had no wildcard or catch-all hits about HTTP or DNS; the "baseline" hits (hexstrike_server.py 2752, 13448, 14324; hexstrike_mcp.py 3498, 5136) are a ZAP scan type, a workflow step name, and a response-length baseline inside the manual HTTP fuzzer, not a catch-all check. S1: scope is off until http_set_scope is called; bug-bounty tools take scope arguments but the server only stores them (hexstrike_server.py 10107-10117). Credentials found in output reach the model as part of raw tool results (D3). hexstrike-ai-mcp.json has an alwaysAllow list: approval gating is the MCP client's, not code in the copy. No agent-addressed instruction files found. No dated change notes (no H rows). Basis for F1t, F2a, F4, F5 rows is a negative search, not a full read of 22k lines.
