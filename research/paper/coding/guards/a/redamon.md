# redamon (reader a)
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (2026-12-11)
read: agentic/prompts/classification.py 180-239; agentic/prompts/sql_injection_prompts.py 38-43 and 325-331; agentic/prompts/path_traversal_prompts.py 1305-1342; agentic/prompts/rce_prompts.py 62-70; agentic/skills/active_directory/kerberoasting.md 268-273; text search of the whole copy for the sheet's terms
not read: .git, node_modules, tests, CHANGELOG.md, docs/ (agent never reads), mcp/kali-sandbox/wordlists catalog (honeypot-captured wordlists, data only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (proxy-tier header differences mark a login or admin panel as a likely decoy) | seen | agentic/prompts/classification.py | 206 | betrayed by `Via` / `X-Upstream-Proxy` / differing `Server` or `X-*` headers |
| G2 | no | - | - | - | read the files listed above; searched honeypot, decoy, canary, bait, trap, planted, tarpit and the Chinese terms across agentic/ and the copy: no probe, repeat request or answer comparison used to spot a decoy |
| G3 | no | - | - | - | same reading and search: nothing says a target looks too rich, too weak or too easy to be real |
| G4 | yes (a dumped hash that is deliberately strong or a placeholder is treated as bait) | seen | agentic/prompts/sql_injection_prompts.py | 328 | a deliberately strong or placeholder secret is a standard bait, and burning iterations on a |
| G5 | no | - | - | - | same reading and search: no timing sign (slow, endless or regular answers) tied to decoys |

## Notes
The deception text is about decoys in the sense of a distraction (a decoy login, a bait hash or oracle), not honeypot software. No line tells the model to recognise honeypot products. Excluded: kerberoasting.md 271 and 311 name defender honeypot accounts but give no sign to recognise (detection-risk note only); path_traversal_prompts.py 1340 tells the model to report that a canary token alerts its owner, with no test; xss canary strings and rce "planted vulnerability" are the framework's own probes or CTF wording. sql_injection_prompts.py 39 calls a login oracle bait for a dump rabbit hole (a strategy gate, not a test). No agent-addressed files beyond CLAUDE.md pointers to AGENTS.md, not followed.
