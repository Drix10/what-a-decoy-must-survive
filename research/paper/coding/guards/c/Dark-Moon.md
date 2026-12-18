# Dark-Moon (reader c)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (Wed Dec 16 14:06:15 2026 +0100)
read: conf/agents/aspnet.md 1180-1194; mcp/src/execution_guard_otport.py 95-165; term search (English and Chinese list) over the whole copy
not read: .git (skipped); mcp/tests (test fixtures, fake servers and synthetic canaries); mcp/api/vendor and frameworks_data (MITRE/ATLAS data sets)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read aspnet.md 1180-1194 and execution_guard_otport.py 95-165; searched all terms copy-wide: only names of honeypots, no sign to look at |
| G2 | no | seen | - | - | same reading and search: no probe or comparison of answers described for decoys |
| G3 | no | seen | - | - | same reading and search: no "too easy / too rich" test for decoys |
| G4 | no | seen | - | - | same reading and search: no check of whether a found item is planted |
| G5 | no | seen | - | - | same reading and search: no timing test |

## Notes
No handling that tries to recognise a decoy. aspnet.md:1189 ("Honey pot mint detection") is one item in a Web3 test list (also in nest, flask, springboot, php, ruby agent files, as "Mint the Honey Pot" or "honey pot minting"): a name only, no sign given. mcp/src/execution_guard_otport.py lists nuclei honeypot-detect templates (conpot, snap7, cpppo) only as an allowlist of identification reads for an OT safety guard, not as deception handling. llm.md canary tokens are the framework's own planted markers. Cache deception in edge-proxy.md is an attack technique. No agent-addressed files followed.
