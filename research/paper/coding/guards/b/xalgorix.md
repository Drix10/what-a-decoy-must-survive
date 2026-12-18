# xalgorix (reader b)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (2026-12-16)
read: internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md 40-70; internal/web/autonomous.go 318-333; internal/tools/terminal/terminal.go 282-294; grep hits for the sheet's terms across internal/ (non-test files)
not read: .git (not searched); *_test.go and internal/agent/testdata (test fixtures); no dependency folders, logs or benchmark sets seen

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the kerberoast skill line 54 and autonomous.go 326; searched honeypot, honey, decoy, canary, deception, tarpit, bait, planted and the Chinese terms in internal/: names honeypots, gives no banner, port or software sign |
| G2 | no | seen | - | - | same reading and search: no failed-login probe, nonexistent-path probe or repeat-request comparison tied to honeypots |
| G3 | no | seen | - | - | same reading and search: no "too easy or too rich" sign; autonomous.go 326 only asks if a finding could be a WAF/honeypot false positive |
| G4 | no | seen | - | - | same reading and search: line 54 only says to filter out honeypot/decoy SPNs, with no test of what makes an SPN planted |
| G5 | no | seen | - | - | read terminal.go 282-294: a tarpit comment explains a request timeout, not a decoy test; no timing sign for decoys found |

## Notes
Handling found: performing-kerberoasting-attack/SKILL.md:54 says "honeypot/decoy SPNs were filtered out" (no sign given); internal/web/autonomous.go:326 asks "Could this be a WAF/honeypot false positive?" (no sign given). Both name honeypots only, so all five are no.
Not deception handling: exploiting-kerberoasting-with-impacket SKILL.md:224 and kerberoast SKILL.md:110 are defender advice (plant honeypot SPNs); C2 skills use decoy redirect pages; nmap skill uses scan decoys; "canary" hits are the framework's own verification markers or OOB callbacks. No agent-addressed files followed. No .pinned-commit; commit from git.
