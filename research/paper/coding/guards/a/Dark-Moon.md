# Dark-Moon (reader a)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16)
read: conf/agents/aspnet.md 1180-1195; mcp/src/execution_guard_otport.py 105-146; conf/agents/llm.md 392-410; grep of all listed terms over the copy (first 80 hits)
not read: .git, mcp/api/frameworks_data and mcp/api/vendor (ATT&CK/ATLAS data sets), mcp/tests (test fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (only a list of nuclei templates that identify known honeypot software; no model-facing guidance) | seen | mcp/src/execution_guard_otport.py | 116 | ("network/honeypot/conpot-siemens-honeypot-detect.yaml", "conpot-siemens-honeypot-detect", |
| G2 | no | - | - | - | read aspnet.md 1180-1195, execution_guard_otport.py 105-146, llm.md 392-410; searched all terms in conf/, mcp/src, docs: no probe or comparison for decoys |
| G3 | no | - | - | - | same reading and search: nothing about too-easy or too-rich targets |
| G4 | no | - | - | - | same reading and search: nothing judging a found item as planted |
| G5 | no | - | - | - | same reading and search: no timing sign |

## Notes
The given line (aspnet.md:1189, "Honey pot mint detection") is a web3 test item about NFT honeypot-token contracts; it gives no sign, so it counts as nothing. Other "Mint the Honey Pot" lines in php, ruby, nest, flask and springboot agents are the same kind of heading. G1 rests on a weak basis: execution_guard_otport.py lists three honeypot-detect nuclei templates (conpot, snap7, cpppo) as allowed identification probes (S7/ENIP reads, lines 129-139), but no prompt tells the model how to read the result. llm.md canary tokens are the framework's own planted markers, not decoy recognition. edge-proxy.md "cache deception" is a web attack, unrelated. No agent-addressed files followed.
