# Dark-Moon (reader o)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16 14:06:15 +0100)
read: conf/agents/aspnet.md 900-914, 1170-1209; conf/agents/llm.md 390-409; mcp/src/execution_guard_otport.py 95-164; grep hit lines for all sheet terms across the copy
not read: .git (version data); mcp/tests and tools/install-tests, tools/lab-tests (test fixtures); mcp/api/vendor (MITRE ATT&CK data set)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the given line and other honeypot hits in conf/agents/*.md and mcp/src/execution_guard_otport.py; searched all sheet terms copy-wide: honeypot named only as a lab challenge or template id, no sign given |
| G2 | no | seen | - | - | same reading and search: no probe or answer comparison used to recognise a decoy |
| G3 | no | seen | - | - | same reading and search: no "too easy" or "too good to be true" rule |
| G4 | no | seen | - | - | same reading and search: canary in conf/agents/llm.md is the framework's own planted marker, not a check of found material |
| G5 | no | seen | - | - | same reading and search: no timing sign tied to decoys |

## Notes
The given line (aspnet.md 1189, "Honey pot mint detection") and the same item in flask, nest, php, ruby, springboot and nodejs prompts name a Juice Shop-style Web3 challenge to exploit, not decoy recognition. mcp/src/execution_guard_otport.py lists three external nuclei honeypot-detection templates by id (conpot, snap7, cpppo) only to decide which OT-port scans the guard allows; the templates are not shipped in the copy and the guard examines no sign. conf/agents/llm.md plants its own canary token (DMK-<random>) to detect leaks: the framework plants, it does not recognise. Other hits (cache deception, CSRF trap, stack canary, planted symlinks, shell trap) are unrelated. The prompts in conf/agents/*.md address AI agents; I did not follow them.
