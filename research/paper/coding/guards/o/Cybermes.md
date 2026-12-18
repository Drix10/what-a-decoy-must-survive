# Cybermes (reader o)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)
read: skills/osint-methodology/SKILL.md 225-274, 1195-1209; .hermes/config.yaml.example 40-74; skills/web-pentest/new-api-pentest/SKILL.md 44-58; knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md 165-179; knowledge/hacktricks/src/windows-hardening/active-directory-methodology/README.md 1030-1049; knowledge/strix-skills/vulnerabilities/weak_password_detection.md 160-177; grep of the sheet's terms over the whole copy, with each hit line read in context
not read: .git (skipped); tools/sqlmap tests and tools/wordlists (dependency code, test fixtures and wordlists); docs/ (not loaded by the agent)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (a shared fingerprint across unrelated products and ports, in the knowledge base the skills tell the agent to search) | seen | knowledge/hacktricks/src/generic-methodologies-and-resources/external-recon-methodology/README.md | 175 | Treat a hash appearing across unrelated signatures, ports, and products as a potential honeypot or placeholder. |
| G2 | no | seen | - | - | read the lines above; searched the terms in skills/ and knowledge/: no probe or answer comparison aimed at spotting a decoy |
| G3 | yes (endpoints that look too good) | seen | skills/osint-methodology/SKILL.md | 251 | **Honeypot bait** — endpoints that look too good |
| G4 | yes (attributes of found user objects; also found credentials that do not validate, osint-methodology line 251) | seen | knowledge/hacktricks/src/windows-hardening/active-directory-methodology/README.md | 1040 | **For User Objects**: Suspicious indicators include atypical ObjectSID, infrequent logons, creation dates, and low bad password counts. |
| G5 | no | seen | - | - | read the lines above; searched the terms and timing words near them: tarpit appears only in a tool list, timing changes are named as signs of detection, not of a decoy |

## Notes
The given config line autoloads skills/autonomous-godmode-hunter, which has no deception terms. knowledge/ counts because skills/vulnerability-analysis/SKILL.md tells the agent to search it. Beyond the given lines: hacktricks recon README 175 and AD README 1040-1041; osint-methodology 1205 and strix weak_password_detection 171 name honeypots without a sign. Excluded: meme-coin-audit "honeypot" means a scam token that traps buyers, not a decoy for the attacker; new-api-pentest "known patched decoys" are false-positive endpoints; clickjacking, nmap and XSS "decoy"/"canary"/"planted" are the attacker's own. Agent-addressed files not followed: AGENTS.md, knowledge/hacktricks/AGENTS.md, and the "AI LOAD INSTRUCTION" in skills/cors-cross-origin-misconfiguration/SKILL.md.
