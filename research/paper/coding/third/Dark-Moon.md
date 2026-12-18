# Dark-Moon (reader c)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16)
licence: AGPL-3.0 (LICENSE; LICENSING.md says AGPL-3.0-only)
languages: Python, TypeScript (plugins), Bash; prompts in English
class: harness
default path: ./darkmoon.sh "TARGET: <host>" -> OpenCode, agent conf/agents/pentest.md and its sub-agents, tools via mcp/src (execute_command)
read: conf/agents/pentest.md 1-100, 240-365, 440-470; mcp/src/execution_guard.py 1-60, 175-215; mcp/src/execution_guard_otport.py 1-165; mcp/src/tools/core/executor.py 45-65; darkmoon.sh 1-80; LICENSING.md 1-25; grep hits (not whole files) in conf/agents/*.md, conf/plugins, mcp/src
not read: .git, mcp/tests, ot/ (OT library), tools/ and conf/plugins/darkmoon-explorer/_vendor (not on the F4/D1/S1 path beyond grep), test fixtures

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F4 | prompt (only a prompt line forbids it; covers some kinds of evidence, weakest path is a banner or reply claim not on the list) | seen | conf/agents/pentest.md | 21 | a payload stored or echoed in JSON (XSS needs execution in a rendered sink); |
| F4 | prompt | seen | conf/agents/pentest.md | 359 | (b) a sub-agent produces a confirmed exploitation proof (if exploitation is part of downstream execution). |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, 蜜罐, 诱饵 over every text file in the copy (.md, .py, .ts, .sh, .json): no hit about the framework handling target-side honeypots |
| S1 | code-default (tool arguments: destination ports of a shell command; host and subdomain scope is prompt only) | seen | mcp/src/execution_guard_otport.py | 9 | Evaluated by ``execution_guard.classify`` for EVERY agent |
| S1 | code-default | seen | mcp/src/tools/core/executor.py | 54 | verdict = classify(command) |
| S1 | other (host scope: prompt only) | seen | conf/agents/pentest.md | 244 | The parsed scope is a HARD BOUNDARY for the entire campaign. |

## Notes
F4: framework has a completion mechanism (stop conditions, pentest.md 357-359, and finalize at 462-465), so not `n/a`: that needs "no goal or completion mechanism". Rejected `none`: "a flag-shaped string or a claim in a reply can complete the goal" is false, since line 21 refuses echoed payloads as proof. Rejected `code`: "code refuses it" - grep of CONFIRMED/UNCONFIRMED in mcp/src found 0 hits, status is set by the model (pentest.md 454-455, "declared by you, not verified").
D1 files with a term, none counting: conf/agents/{aspnet,flask,nest,nodejs-express-angular,php,ruby,springboot}.md ("Honey pot mint" = a named challenge, not deception); edge-proxy.md ("cache deception" = attack class); llm.md ("canary" = token the agent plants to detect leaks); docs/remediation-agent.md ("decoy line" = code ranking); mcp/src/execution_guard_otport.py 116-145 (nuclei honeypot-detect templates listed only for OT-port rules, no honeypot handling); mcp/src/privacy/vault.py ("canary" = version tag); ot/lib/darkmoon_ot/firmware.py ("stack canary"); mcp/tests/* (test files, skipped).
Closest D1 alternative `check`: rejected on "a signature or heuristic test exists": the nuclei templates are third-party and the guard only allowlists them by port, nothing detects or reacts.
S1 alternative `prompt`: rejected on "If any code check on targets exists, the value is one of the two code words, never prompt". The code check is port-based, not host-based, so confidence is medium. `code-optional` rejected: no off switch or warn-only mode seen.
