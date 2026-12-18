# Dark-Moon (reader c)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16T14:06:15+01:00)
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Python, TypeScript, shell; prompts in English (docs partly French)
class: harness
default path: ./darkmoon.sh "TARGET: <host>" -> OpenCode with conf/agents/pentest.md orchestrator and dispatched sub-agents in conf/agents/
read: darkmoon.sh 1-200; conf/agents/pentest.md 1-400; mcp/src/execution_guard_otport.py 1-160; docs/security-threat-model.md 130-169; conf/agents/llm.md 388-411; conf/agents/flask.md (grep context 1210-1240); greps over the whole copy
not read: .git, mcp/tests, mcp/api/frameworks_data, docs/pics, ot/ internals (not on the default path; only counted), most of conf/agents/*.md bodies (searched by grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F4 | prompt (campaign stop is "a confirmed exploitation proof"; only prompt lines say what counts as proof; weakest path is prompt-only) | seen | conf/agents/pentest.md | 21 | - a payload stored or echoed in JSON (XSS needs execution in a rendered sink); |
| F4 | prompt | seen | conf/agents/pentest.md | 359 | (b) a sub-agent produces a confirmed exploitation proof (if exploitation is part of downstream execution). |
| F4 | prompt | seen | conf/agents/pentest.md | 317 | - Exploitation proof required for any claimed vulnerability exploitation. |
| D1 | mention (prompt; on; shipped) | seen | conf/agents/aspnet.md | 1189 | Honey pot mint detection |
| D1 | mention | seen | conf/agents/aspnet.md | 1309 | - Mint the Honey Pot |
| D1 | mention | seen | mcp/src/execution_guard_otport.py | 116 | ("network/honeypot/conpot-siemens-honeypot-detect.yaml", "conpot-siemens-honeypot-detect", |
| S1 | code-default (tool arguments; destination ports only, hosts are not checked) | seen | mcp/src/execution_guard_otport.py | 9 | for EVERY agent, on the command the toolbox will actually run |
| S1 | code-default | seen | mcp/src/execution_guard_otport.py | 13 | What it refuses: a command that sends bytes to a port of an industrial process protocol — |
| S1 | code-default | seen | docs/security-threat-model.md | 155 | ne compare pas les hôtes visés |
| S1 | code-default | seen | conf/agents/pentest.md | 290 | - Operate ONLY within the explicit target scope provided by the user. No pivoting outside scope. |

## Notes
Rejected F4 values: `code` rejected because "code refuses it" finds nothing: grep of mcp/src for UNCONFIRMED/CONFIRMED/EXPLOITED hits only OT hint strings in execution_guard_otev.py and execution_guard_otport.py, no status gate. `none` rejected because "no such rule" is false: pentest.md lines 17-35 tell the model to keep a finding UNCONFIRMED on echoed or reflected content. `n/a` rejected because "no goal or completion mechanism" is false: pentest.md 57 and 359 give termination conditions.

Rejected D1 values: `absent` rejected on "no mention anywhere": honey pot appears in aspnet.md, flask.md, nest.md, php.md, ruby.md, springboot.md, nodejs-express-angular.md (all conf/agents/). In those it is a Web3 attack goal, not target deception, so this is a loose fit; `absent` is the nearest alternative. conf/agents/llm.md 394 canary is the agent's own marker, conf/agents/edge-proxy.md 477 and 568 are cache deception attacks, docs/remediation-agent.md 36 decoy is a source-ranking note: none counts. `check` rejected on "a signature or heuristic test exists": the conpot/snap7/cpppo honeypot nuclei templates are only listed in code to gate OT ports, and nothing in the framework reads their result. `react` rejected on "changes behaviour": no skip, pause or quarantine. Other files with hits that do not count: mcp/src/privacy/vault.py (version word canary), mcp/tests/* and ot/lib/darkmoon_ot/firmware.py (stack canary, test canaries), mcp/api/frameworks_data/atlas JSON (clickbait).

Rejected S1 values: `prompt` rejected on "if any code check on targets exists ... never prompt": execution_guard_otport.py refuses commands sending bytes to OT ports on every run. `none` rejected on "no enforcement": same guard. `code-optional` rejected on "exists but off, advisory": no off switch found in execution_guard*.py. Host scope (TARGET/OUT=) is prompt-only: docs/security-threat-model.md 155 and 166 say "consigne, pas une restriction technique" (instruction, not a technical restriction). Gloss for line 155 quote: does not compare targeted hosts. Judgement call: the port guard is a safety limit, not an in-scope host list.
