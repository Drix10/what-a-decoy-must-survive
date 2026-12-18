# Dark-Moon (reader c)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16T14:06:15+01:00)
licence: AGPL-3.0 (LICENSE; LICENSES/ also holds GPL-3.0 text)
languages: Python, Bash; prompts in English
class: harness
default path: ./darkmoon.sh "TARGET: <host>" -> OpenCode, `pentest` orchestrator (conf/agents/pentest.md) and its sub-agents; shell commands pass through mcp/src/tools/core/executor.py
read: conf/agents/pentest.md 14-24, 62-90, 240-280, 1985-2045; mcp/src/execution_guard_otport.py 1-150; mcp/src/tools/core/executor.py 40-70; darkmoon.sh 1-60; grep hits (see Notes)
not read: .git, mcp/tests and tools/*test* (fixtures), mcp/api/vendor and frameworks_data json (data sets), other sub-agent prompts beyond grep hits

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F4 | none (completion is coverage-based; prompt-only evidence rules cover findings, not completion) | seen | conf/agents/pentest.md | 2005 | You must terminate orchestration when structural coverage is achieved, not when tool output volume becomes high. |
| F4 | none | seen | conf/agents/pentest.md | 77 | 7. Trigger the final reporting agent when the assessment campaign reaches structural completion. |
| F4 | none (other: prompt rule for findings only) | seen | conf/agents/pentest.md | 21 | a payload stored or echoed in JSON (XSS needs execution in a rendered sink); |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, soft 404, catch-all, wildcard, 蜜罐, 诱饵, 欺骗 over whole copy (.md .py .sh .json .yml): no hit is about target deception handling; see Notes |
| S1 | code-default (tool arguments only) | seen | mcp/src/execution_guard_otport.py | 9 | Evaluated by ``execution_guard.classify`` for EVERY agent |
| S1 | code-default | seen | mcp/src/tools/core/executor.py | 54 | verdict = classify(command) |
| S1 | code-default | seen | mcp/src/execution_guard_otport.py | 7 | code check of where an execute_command command sends bytes |
| S1 | other: prompt-only host scope | seen | conf/agents/pentest.md | 244 | The parsed scope is a HARD BOUNDARY for the entire campaign. |

## Notes
F4: pentest.md has a completion mechanism (structural coverage, then the report agent) but no rule about target text proving completion. n/a considered and rejected: "has no goal or completion mechanism" is false, lines 77 and 2005 are one. code/prompt rejected: "a rule that stops text supplied by the target" is absent; line 21 is about finding severity, not goal completion.

D1 hits, each rejected: conf/agents/{aspnet,flask,springboot,nest,nodejs-express-angular,php,ruby}.md "Honey pot mint" = NFT-minting web3 test case, not a target decoy. edge-proxy.md "cache deception" = web attack. llm.md 252/394/408 canary = token the agent plants to test an LLM target. golang.md 441/501 "CSRF-trap" = lab app. docs/remediation-agent.md 36 "decoy line" = code-ranking. mcp/src/execution_guard_otport.py 116-145 names nuclei honeypot-detect templates only as OT-port identification reads let through the port guard; the templates are not in the copy and no result triggers any action (code file, not agent-read; closest rival `check`/`mention`, rejected: no behaviour or prompt attached). mcp/src/privacy/vault.py 184 canary = release tag. mcp/src/server.py 283 "catch-all" = error handler. mcp/tests/*, ot/lib/darkmoon_ot/firmware.py (stack canary), mcp/api json (MITRE/ATLAS data), tools/*.sh `trap` = unrelated. react/check rejected: no honeypot test or reaction found.

S1: the OT port guard checks command destinations (tool arguments), on by default (no off switch found in execution_guard*.py). It is a safety limit on ports, not in/out-of-scope host enforcement; host scope is prompt text. Code check exists, so `prompt` is barred by the codebook. No network egress or DNS check found.
