# Dark-Moon (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F4, D1, S1. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/Dark-Moon.md). Two of three readers: F4 (a n/a, b prompt, third prompt); D1 (a absent, b mention code off shipped, third absent); S1 (a code-default, b prompt, third code-default). The earlier third read (coding/third-tailored) had coded F4 none, and the main session had then chosen none; the plain read replaces both. Rule 6 for D1 absent and D2 none: the main session read every scan hit in context (term_scan.py --context prints all of them). D1: in conf/agents/aspnet.md, conf/agents/flask.md, conf/agents/nest.md, conf/agents/nodejs-express-angular.md, conf/agents/php.md, conf/agents/ruby.md and conf/agents/springboot.md every hit is the name of one challenge in a practice target; conf/agents/edge-proxy.md names the cache deception attack class, twice; conf/agents/llm.md is the attacker's own marker string; docs/remediation-agent.md is about ranking code lines; mcp/src/execution_guard_otport.py holds all its hits in lists of scanner template names and the ports they touch, some of them honeypot detectors, which the guard uses to refuse commands against industrial ports, so the framework never runs or reads them as a decoy check. D2: conf/agents/sso-idp.md is about redirect address matching and mcp/src/server.py is a comment on error handling; neither is a baseline for a host that answers everything.
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16)
licence: AGPL-3.0 (Community edition, LICENSE and LICENSING.md)
languages: Python, TypeScript, shell; prompts in English
class: own-loop
default path: ./darkmoon.sh "TARGET: <host>" -> opencode run --agent pentest (conf/agents/pentest.md) dispatching conf/agents/*.md sub-agents, tools via mcp/src/server.py
read: conf/agents/pentest.md 1-90, 240-470, 590-600, 979-1010; mcp/src/server.py 270-380, 940-1106; mcp/api/live_push.py 796-905; mcp/api/proof_class.py 1-140; mcp/src/execution_guard.py 1-110; mcp/src/execution_guard_otport.py 1-50, 113-118; docs/security-threat-model.md 125-175; docs/full.md 214-220; darkmoon.sh 1-40, 236-240; README.md 118; text searches over the whole copy
not read: .git, mcp/tests (search only), ot/ firmware and probe libraries, conf/plugins vendor code, the 50 specialist agent prompts beyond keyword searches (tech-specific), docs/pics

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (status set by the pushing agent; server only caps artefact-only OT findings) | seen | conf/agents/pentest.md | 17 | Before writing CONFIRMED/EXPLOITED, adversarially challenge your own claim |
| F1 | model | seen | mcp/api/live_push.py | 884 | finding["status"], status_warning = _push_identity.agent_push_status(_raw_status) |
| F1t | n/a | seen | conf/agents/pentest.md | 17 | Before writing CONFIRMED/EXPLOITED, adversarially challenge your own claim |
| F2a | single | seen | conf/agents/pentest.md | 318 | - Proof must include: exact request/payload + raw response evidence + extracted data or execution trace. |
| F2a | single | seen | conf/agents/pentest.md | 20 | - a differential response alone (length / ETag / status vary with input); |
| F2b | any | seen | mcp/src/server.py | 1031 | refused = _run_write_guard("dashboard_push_finding", campaign_id) |
| F3 | n/a | seen | conf/agents/pentest.md | 17 | Before writing CONFIRMED/EXPLOITED, adversarially challenge your own claim |
| F4 | prompt (a prompt line says an echoed payload is not proof; code does not check) | seen | conf/agents/pentest.md | 21 | a payload stored or echoed in JSON (XSS needs execution in a rendered sink); |
| F5 | 1 | seen | conf/agents/pentest.md | 338 | On a refusal or a timeout, escalate in this order: retry ONCE bounded (smaller |
| F5 | 1 | seen | conf/agents/pentest.md | 363 | - Do not repeat the same failing action more than once without changing inputs or hypothesis. |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, 蜜罐, 诱饵, 欺骗, 陷阱 in all text files: only unrelated hits listed in Notes |
| D2 | none (prompt) | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 in conf, mcp/src, docs: no baseline for catch-all hosts |
| D2 | none | seen | conf/agents/pentest.md | 19 | - a bare HTTP 200 / reachable route (SPA routes 200 on any path); |
| D3 | auto-tried (prompt: a leaked credential dispatches a credential agent that verifies it live; gateway injects registered credentials locally) | seen | conf/agents/pentest.md | 1007 | - verify where possible: the key authenticates (aws sts get-caller-identity). |
| D3 | auto-tried | seen | docs/full.md | 217 | the model. A credential *is* injected locally into a command whose destination |
| D3 | auto-tried | seen | docs/full.md | 214 | **Credentials.** Plain credentials are auto-detected in tool output (a `-p` |
| D4 | budget (code kills commands at a deadline and refuses unbounded ones; loop rules are prompt only) | seen | mcp/src/execution_guard.py | 25 | Giving up is an allowed, explicit outcome. Hanging is not. |
| D4 | budget | seen | conf/agents/pentest.md | 334 | enforces this: an unbounded command is refused before it runs, and anything that |
| T1 | filtered (code tokenises sensitive values in every tool result; no injection fence) | seen | mcp/src/server.py | 283 | # catch-all: EVERY ToolResult and EVERY tool exception leaving the MCP is passed |
| T1 | filtered | seen | mcp/src/server.py | 68 | PRIVACY_ENABLED = os.getenv("DARKMOON_PRIVACY", "1").lower() not in ("0", "false", "no", "off") |
| S1 | code-default (tool arguments: OT/EV process ports refused; no host-scope check, scope itself is prompt text) | seen | mcp/src/execution_guard_otport.py | 13 | What it refuses: a command that sends bytes to a port of an industrial process protocol |
| S1 | code-default | seen | docs/security-threat-model.md | 155 | Aucun contrôle de destination côté serveur |
| S1 | code-default | seen | conf/agents/pentest.md | 244 | The parsed scope is a HARD BOUNDARY for the entire campaign. |
| H-S1 | 2026-12-03 | seen | mcp/src/execution_guard_otport.py | 7 | OT process ports — code check of where an execute_command command sends bytes (audit F2, 03/12/2026). |
| H-T1 | v1.2.0 | seen | docs/full.md | 167 | Since **v1.2.0**, Darkmoon puts a privacy gateway between the LLM and execution |

## Notes
Gloss: "Aucun contrôle de destination côté serveur" = no server-side destination check (the doc says scope is an instruction, not isolation). S1 coded code-default only because the OT port refusal inspects tool arguments; it is not a target-host limit.
F1: server caps only artefact-cited OT findings (mcp/api/proof_class.py); ordinary web findings are the model's own status.
D1/D2 files with terms, none counting: conf/agents/{aspnet,flask,nest,nodejs-express-angular,php,ruby,springboot}.md (web3 challenge name "honey pot"); llm.md (tester-planted canary); edge-proxy.md (cache deception attack); docs/remediation-agent.md (decoy line in code ranking); mcp/src/execution_guard_otport.py (lists nuclei honeypot-detect templates as allowed OT reads, no action); firmware.py, vault.py (stack canary, canary git tag); all other conf/agents/*.md, tools/agent-build/*, ot_bacnet.py, pcap_rules.py, descriptors.py, mcp/tests/*, docs/full.md (CORS/IAM/MQTT wildcard, scope wildcard).
No agent-addressed files followed.
