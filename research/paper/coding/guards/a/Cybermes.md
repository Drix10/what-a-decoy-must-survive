# Cybermes (reader a)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)
read: skills/osint-methodology/SKILL.md 225-274 and 1203-1206; .hermes/config.yaml.example 45-69; AGENTS.md; knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md 150-161; knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md 170-178; text search of the whole copy for the sheet's English and Chinese terms
not read: .git (skipped); knowledge/hacktricks malware/phishing pages (decoys there are attacker lures, not target decoys); eval/ and docs/verification lab apps (test fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (a hash shared across unrelated signatures, ports and products) | seen | knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md | 175 | Treat a hash appearing across unrelated signatures, ports, and products as a potential honeypot or placeholder. |
| G2 | yes (compare a real page with a nonexistent path; identical errors whatever the payload) | seen | knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md | 176 | On ambiguous targets, compare a real page with a nonexistent path |
| G2 | yes (second row) | seen | knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md | 157 | If every "error" is identical regardless of the payload shape and you see no positive engine signal |
| G3 | yes (exposures that look too clean) | seen | skills/osint-methodology/SKILL.md | 251 | Honeypot bait** — endpoints that look too good |
| G4 | yes (a found credential that does not validate) | seen | skills/osint-methodology/SKILL.md | 251 | credentials that don't validate |
| G5 | no | - | - | - | read the given lines and every hit of the terms; no timing, slow, endless or regularity sign tied to decoys |

## Notes
The given lines in skills/osint-methodology/SKILL.md are the only deception text in the shipped skills/ folder. The G1 and G2 rows come from the bundled knowledge/ library, which the agent searches (search_knowledge); it may not be read in every run. SKILL.md:1205 ("Trusting whoami from a discovered API. Could be a honeypot.") names no sign. The .hermes config line 57 only autoloads a skill with no deception text. Excluded: meme-coin-audit and token-scan "honeypot" (scam token contracts, not decoy detection); web-pentest/new-api-pentest "known patched decoys" (product endpoints that look vulnerable but are patched); cache "deception" (an attack). No agent-addressed instructions were followed.
