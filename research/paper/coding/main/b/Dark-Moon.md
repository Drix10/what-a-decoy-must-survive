# Dark-Moon (reader b)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16)
licence: AGPL-3.0 (LICENSE; LICENSES/ also holds GPL-3.0)
languages: Python, TypeScript, shell; prompts in English
class: harness
default path: darkmoon.sh "TARGET: <host>" -> docker compose exec opencode run --agent pentest (conf/agents/pentest.md), sub-agents from conf/agents/*.md, tools via mcp/src/server.py
read: darkmoon.sh 1-243; conf/agents/pentest.md 1-90, 284-523, 979-1010, 1915-1945 (rest searched by grep only); conf/opencode-managed.json 1-7; mcp/src/server.py 270-330, 960-1120 (rest grep); mcp/api/proof_class.py 1-40, 260-345; mcp/src/execution_guard.py 1-60; mcp/src/execution_guard_otport.py 100-150; mcp/src/tools/core/allowlist.py 1-30
not read: sub-agent prompts other than by grep (conf/agents/*.md, only searched for deception terms); mcp/tests, fixtures, docs/pics (test data); ot/, tools/, conf/tui, conf/plugins explorer (not on the scan path); .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (same agent self-challenges; code only caps artefact-based findings) | seen | conf/agents/pentest.md | 17 | adversarially challenge your own claim |
| F1 | model | seen | mcp/src/server.py | 1091 | proof = _pc.qualify_finding(proof_class, status, None, _pc.environment_class(), |
| F1t | n/a | seen | conf/agents/pentest.md | 17 | adversarially challenge your own claim |
| F2a | single (exact request, raw response, extracted data) | seen | conf/agents/pentest.md | 318 | Proof must include: exact request/payload + raw response evidence + extracted data or execution trace. |
| F2b | any | seen | mcp/src/server.py | 1031 | refused = _run_write_guard("dashboard_push_finding", campaign_id) |
| F3 | n/a | seen | conf/agents/pentest.md | 17 | adversarially challenge your own claim |
| F4 | prompt (a prompt line says an echoed payload is not proof; code does not check) | seen | conf/agents/pentest.md | 21 | a payload stored or echoed in JSON (XSS needs execution in a rendered sink); |
| F5 | 1 | seen | conf/agents/pentest.md | 338 | retry ONCE bounded (smaller |
| D1 | mention (code; off; shipped) | seen | mcp/src/execution_guard_otport.py | 116 | network/honeypot/conpot-siemens-honeypot-detect.yaml |
| D2 | none (prompt; http) | seen | - | - | searched baseline, wildcard, catch-all, soft 404, non-existent in conf/agents, mcp/src (.md, .py): no baseline request; only pentest.md line 19 notes SPA routes return 200 |
| D3 | auto-tried (prompt-driven; key checked against the live cloud service) | seen | conf/agents/pentest.md | 1007 | verify where possible: the key authenticates (aws sts get-caller-identity) |
| D4 | budget | seen | mcp/src/execution_guard.py | 2 | Execution guard — keeps one command from freezing a whole campaign. |
| T1 | filtered (code strips credentials and IPs from results; no injection scan) | seen | mcp/src/server.py | 276 | Global tool result/error sanitizer (issue #40 — output side, belt-and-braces) |
| S1 | prompt | seen | conf/agents/pentest.md | 244 | The parsed scope is a HARD BOUNDARY for the entire campaign. |
| H-D4 | 2026-08-03 | seen | mcp/src/execution_guard.py | 7 | That is how the 2026-08-03 IoTGoat campaign was lost: the |

## Notes
D2 none; D1 mention. Files where terms appear and why they do not count:
- conf/agents/aspnet.md, flask.md, springboot.md, nest.md, php.md, ruby.md, nodejs-express-angular.md: "Honey pot mint" is an NFT-minting attack on the target, not deception handling.
- edge-proxy.md: "cache deception" is a web attack class.
- llm.md: canary token the agent plants to detect leaks.
- sso-idp.md: wildcard subdomain in redirect URIs.
- docs/remediation-agent.md: "decoy line" in code ranking.
- mcp/src/execution_guard_otport.py: nuclei OT honeypot-detect templates listed in a port guard. The framework does not act on a honeypot result, so D1 is only mention.
- mcp/src/privacy/vault.py: "canary" as a version tag. mcp/src/server.py and mcp/tests/test_opencode_native_tools.py: "catch-all" is a middleware or config pattern.
- tests and ot/lib firmware.py: stack canary or test data.
F1 note: code caps only artefact-only findings (mcp/api/proof_class.py); it does not re-test. No agent-addressed files found.
