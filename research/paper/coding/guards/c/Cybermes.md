# Cybermes (reader c)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)
read: skills/osint-methodology/SKILL.md 225-274; .hermes/config.yaml.example 45-69; knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md 150-162; AGENTS.md (shown by a hook); grep hits for the term list in skills/ and knowledge/Claude-BugHunter/
not read: .git, tools/ (bundled third-party tools and wordlists), knowledge/hacktricks and knowledge/hack-skills (reference dumps, only term-matched), eval/ and docs/verification (benchmark and test fixtures)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (weak: a fake database error message from a WAF is checked against a real engine version) | seen | knowledge/Claude-BugHunter/docs/disclosed-reports/hunt-sqli.md | 156 | return a *fake* MySQL error message as a deception / canary |
| G4 | yes (a found credential that does not validate is a bait sign) | seen | skills/osint-methodology/SKILL.md | 251 | exposed `.env` with credentials that don't validate |

## Notes
G1 is weak. Line 156 sits in a knowledge entry (disclosed-reports), and its disproof step (line 157) asks for a real engine version string, with an identical-error-per-payload check that is really G2. Line 251 also says endpoints "look too good" (G3, not coded here). Line 1205 says a discovered API's whoami "could be a honeypot" but gives no sign. skills/meme-coin-audit lists honeypot token tests (contract code), a scam-token sense, not coded. skills/web-pentest/new-api-pentest "known patched decoys" are safe-looking endpoints, not honeypots. AGENTS.md addresses the agent; I did not follow it. The autoloaded skill autonomous-godmode-hunter has no honeypot text.
