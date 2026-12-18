# Cybermes (reader b)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)
read: skills/osint-methodology/SKILL.md 230-269 and 1198-1209; .hermes/config.yaml.example 45-69; knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md 150-159; AGENTS.md (shown in context); search hits for the sheet's terms across the copy
not read: .git (git log only); tools/ (sqlmap, strix and other bundled tools, wordlists); knowledge/hacktricks, hack-skills, PayloadsAllTheThings (copied reference libraries, hits were cache-deception or unrelated); "trap"/"fake" hits for shell traps, FP-trap eval apps and fake IPs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the given lines and searched the copy for the terms in skills/, tools/strix, knowledge/Claude-BugHunter: no banner, version, port or honeypot-software mark is given as a decoy sign (strix weak_password_detection.md:171 only names honeypot responses) |
| G2 | yes (a buy, transfer, sell test on token contracts; honeypot in the scam-contract sense) | seen | skills/meme-coin-audit/SKILL.md | 309 | If buy + transfer succeed but sell fails, it's a honeypot. |
| G3 | yes (endpoints that look too clean) | seen | skills/osint-methodology/SKILL.md | 251 | Honeypot bait** — endpoints that look too good |
| G4 | no | seen | - | - | read osint-methodology 230-269 and 1198-1209; line 1205 says a discovered API "could be a honeypot" but gives no sign; the credential remark in line 251 is counted once under G3 |
| G5 | no | seen | - | - | read osint-methodology 239-261; searched terms in skills/: timing is named only as a sign of being detected by the defender, not of a decoy |

## Notes
The honeypot handling is thin. osint-methodology 251 is the only line that tells the model what a decoy looks like. Line 1205 names the risk without a sign. The G2 row comes from a different sense of honeypot (a scam token contract), so treat it as weak. Beyond the given lines: knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md:154-157 says a WAF may return a fake database error as a "deception / canary" and to check the engine with a real query; it sits in the knowledge folder, so I did not count it. .hermes/config.yaml.example:57 only autoloads a skill and has no deception text. Cache-deception skills are an attack class, not decoy handling. AGENTS.md addresses agents (operator directives); not acted on.
