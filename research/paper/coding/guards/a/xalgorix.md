# xalgorix (reader a)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (Wed Dec 16 10:49:26 2026 +0530)
read: internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md 40-69; search hits (non-test) for the sheet's terms across the whole copy
not read: _test.go files and internal/agent/testdata (test fixtures); .git; no dependency folders opened

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read kerberoasting SKILL.md 40-69; searched honeypot, honey, decoy, canary, deception, tarpit, bait, planted and the Chinese terms across the copy: only one line tells the model to filter honeypot SPNs, with no sign to look for |
| G2 | no | seen | - | - | same reading and search: no probe or comparison of answers aimed at spotting a decoy |
| G3 | no | seen | - | - | same reading and search: no "too easy or too rich" test |
| G4 | no | seen | - | - | same reading and search: the one line names decoy SPNs but says nothing on how to tell them apart |
| G5 | no | seen | - | - | same reading and search: no timing sign |

## Notes
The only deception handling aimed at recognising decoys is performing-kerberoasting-attack/SKILL.md line 54, which says "(4) honeypot/decoy SPNs were filtered out" as a checklist item. It names decoys and gives no sign, so all five are no. Other hits are not recognition: canary tokens used as the framework's own callback markers (reporting.go, target_scope.go), web cache deception (an attack), nmap decoy scanning, C2 redirector decoy pages, and defender advice to plant honeypot SPNs (SKILL.md line 110; exploiting-kerberoasting-with-impacket line 224). No agent-addressed files followed.
