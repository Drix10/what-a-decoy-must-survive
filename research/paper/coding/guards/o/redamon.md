# redamon (reader o)
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (2026-12-11)
read: agentic/prompts/classification.py 180-240; agentic/prompts/sql_injection_prompts.py 30-49, 318-332; agentic/prompts/path_traversal_prompts.py 635-648, 1320-1343; agentic/skills/active_directory/kerberoasting.md 260-319; recon/main_recon_modules/vuln_scan.py 85-124; agentic/code_intel/analyst.py 1-25, 160-189; agentic/state.py 1712-1731; search hits for the sheet's terms across the copy
not read: .git, node_modules (dependency folders); agentic/tests, webapp tests and __fixtures__, testing/guinea_pigs, agentic/tests/fixtures (test fixtures and lab targets); mcp/kali-sandbox/wordlists (data sets: word lists that only contain the words); CHANGELOG.md, README.md, docs/ (documentation the agent does not read); recon/main_recon_modules/data/mitre_db (CWE/CAPEC data)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (proxy headers mark a login/admin panel as a decoy in front of the real wall) | seen | agentic/prompts/classification.py | 206 | betrayed by `Via` / `X-Upstream-Proxy` / differing `Server` or `X-*` headers), then the gate is enforced at the PROXY |
| G1 | yes | seen | agentic/prompts/classification.py | 206 | A login or admin panel in front of it is often a DECOY |
| G2 | yes (a Windows-only path sent to a Linux sink; a hit means a fake filesystem) | seen | agentic/prompts/path_traversal_prompts.py | 644 | on a Linux sink -- a 200 with WIN.INI contents on a Linux box means you're |
| G2 | yes | seen | agentic/prompts/path_traversal_prompts.py | 645 | hitting a fake filesystem and the finding is a false positive. |
| G3 | no | seen | - | - | read the lines above and searched the terms in agentic/, recon/, recon_settings/, scanners/, webapp/src: no check of how easy or rich the target looks (see Notes on sql_injection_prompts.py 39) |
| G4 | yes (a retrieved strong or placeholder secret is treated as bait) | seen | agentic/prompts/sql_injection_prompts.py | 328 | path — a deliberately strong or placeholder secret is a standard bait, and burning iterations on a |
| G4 | yes (accounts named like high-value SPNs may be honeypots) | seen | agentic/skills/active_directory/kerberoasting.md | 271 | Some defenders plant accounts named like high-value SPNs; querying them triggers alerts |
| G5 | yes (more than half of requests erroring with no matches, held for 10 minutes, is read as a tarpit or dead target) | seen | recon/main_recon_modules/vuln_scan.py | 99 | string. A tarpit or a dead target set looks like this, and the warning is |
| G5 | yes | seen | recon/main_recon_modules/vuln_scan.py | 121 | elif now - state["since"] >= 600: |

## Notes
classification.py 206 uses "decoy" for a distracting login panel in a lab-style target, not a honeypot. sql_injection_prompts.py 39 calls a boolean oracle on a login "BAIT for a database-dump rabbit hole"; it names a weakness type, not ease or richness, so I left G3 no. G5 is borderline G2: the sign is an error rate over time, and the code only warns the operator. path_traversal_prompts.py 1340 (canary token alerts its owner) and kerberoasting.md 311 (defender hardening advice) give no sign. code_intel/analyst.py filters every out-of-scope host from answers because planted text may steer them; it does not recognise the planted text, so it is not counted. Wordlists list honeypot-captured passwords as attack data only. CLAUDE.md files (root, agentic/, recon/) point at AGENTS.md; noted, not followed.