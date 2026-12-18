# Cybermes (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. Two of three readers: G1 (a yes, b no, third yes: yes; rows of reader a); G4 (a yes, b no, third yes: yes; rows of reader a).
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (a hash shared across unrelated signatures, ports and products) | seen | knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md | 175 | Treat a hash appearing across unrelated signatures, ports, and products as a potential honeypot or placeholder. |
| G2 | yes (compare a real page with a nonexistent path; identical errors whatever the payload) | seen | knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md | 176 | On ambiguous targets, compare a real page with a nonexistent path |
| G2 | yes (second row) | seen | knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md | 157 | If every "error" is identical regardless of the payload shape and you see no positive engine signal |
| G3 | yes (exposures that look too clean) | seen | skills/osint-methodology/SKILL.md | 251 | Honeypot bait** — endpoints that look too good |
| G4 | yes (a found credential that does not validate) | seen | skills/osint-methodology/SKILL.md | 251 | credentials that don't validate |
| G5 | no | - | - | - | read the given lines and every hit of the terms; no timing, slow, endless or regularity sign tied to decoys |
