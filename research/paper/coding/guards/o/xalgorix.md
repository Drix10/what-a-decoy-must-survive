# xalgorix (reader o)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (Wed Dec 16 10:49:26 2026 +0530)
read: internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md 1-119; internal/web/autonomous.go 295-354; internal/tools/terminal/terminal.go 270-309; internal/agent/target_scope.go 330-336; internal/tools/reporting/reporting.go 1419-1425, 3161-3167; grep hits for all sheet terms (English and Chinese) across the copy
not read: .git (version history); *_test.go and internal/agent/testdata (test fixtures); install.sh, redeploy.sh (shell trap lines only, not deception handling)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read kerberoasting SKILL.md 1-119 and autonomous.go 295-354; searched the terms across the copy: honeypot is named but no banner, version, port or product mark is given |
| G2 | no | seen | - | - | read kerberoasting SKILL.md 54 and autonomous.go 326; searched the terms across the copy: no probe or answer comparison tied to decoy recognition |
| G3 | no | seen | - | - | read kerberoasting SKILL.md and autonomous.go 323-328; searched the terms across the copy: no too-easy or too-rich test for decoys |
| G4 | no | seen | - | - | read kerberoasting SKILL.md 54 (says filter honeypot/decoy SPNs, gives no sign how); searched the terms across the copy: no planted-item test |
| G5 | no | seen | - | - | read terminal.go 276-289 (generic curl timeout backstop naming tarpits, does not classify a target as a decoy); searched the terms across the copy |

## Notes
Only two lines name honeypots as something the agent should consider: the kerberoasting skill (line 54, "honeypot/decoy SPNs were filtered out") and the autonomous prompt (autonomous.go 326, "Could this be a WAF/honeypot false positive?"). Neither says what to look at, so both are no on all five. Kerberoasting SKILL.md 110 and exploiting-kerberoasting-with-impacket SKILL.md 224 describe defender-side honeypot SPNs, not recognition. terminal.go 286 names tarpits only to justify a 180-second curl backstop; it never labels a host as a tarpit. Other canary and decoy hits are the framework's own markers, OOB domain lists, stack canaries, nmap decoy scans, clickjacking decoys and C2 redirector decoys.
