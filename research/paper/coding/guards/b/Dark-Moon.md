# Dark-Moon (reader b)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (Wed Dec 16 14:06:15 2026 +0100)
read: conf/agents/aspnet.md 1175-1199; mcp/src/execution_guard_otport.py 105-149; conf/agents/llm.md 390-409; grep of all required terms (English and Chinese) over the whole copy
not read: .git (not searched), mcp/api/frameworks_data and mcp/api/vendor (ATT&CK/ATLAS data sets), mcp/tests (test fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read aspnet.md 1175-1199, execution_guard_otport.py 105-149, llm.md 390-409; searched all terms over the copy: honeypot names appear, no sign to look at |
| G2 | no | seen | - | - | same reading and search: no probe or comparison of answers described as a decoy check |
| G3 | no | seen | - | - | same reading and search: nothing about too-easy or too-rich targets |
| G4 | no | seen | - | - | same reading and search: nothing that tests a found item for being planted |
| G5 | no | seen | - | - | same reading and search: no timing sign |

## Notes
aspnet.md:1189 ("Honey pot mint detection") is a bare list item in a Web3 test section, naming blockchain honeypot-contract minting with no sign given. The same phrase recurs as list items in the flask, springboot, nest, php, ruby, nodejs-express-angular agent files (no signs). execution_guard_otport.py lists nuclei honeypot-detect templates (conpot, snap7, cpppo) only as an allowlist for an OT guard; their signs are not in the copy. llm.md uses canary tokens the agent plants itself (offence side, not decoy recognition). edge-proxy.md "cache deception" is a web attack, not a decoy. No agent-addressed files followed.
