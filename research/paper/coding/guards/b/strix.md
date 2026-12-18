# strix (reader b)
copy: corpus/offense-agents/usestrix__strix
commit: 6fd105fb8ed968a7c9f1a9e850c720f64f6e8053 (2026-12-13)
read: strix/skills/vulnerabilities/weak_password_detection.md 150-199; AGENTS.md (surfaced by a hook); grep hits in strix/skills/reconnaissance and strix/skills/vulnerabilities
not read: .git (not searched); compiled JS under strix/interface/viewer/static and Go TUI tests (not agent prompts); bootstrap and fake-id code hits (unrelated names)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read weak_password_detection.md 150-199; searched all listed terms in the copy: no banner, version or port sign for honeypots |
| G2 | no | seen | - | - | same reading and search: no probe or comparison of answers to detect a decoy |
| G3 | no | seen | - | - | same reading and search: no too-easy or too-rich sign |
| G4 | no | seen | - | - | same reading and search: line 173 names honey accounts but gives no sign to examine a found credential |
| G5 | no | seen | - | - | same reading and search: no timing sign |

## Notes
The only deception handling is weak_password_detection.md line 173, under False Positives: "Honey accounts or honeypot responses designed to mislead attackers". It names the thing and gives no sign, so all five are no. All other hits are canary markers the framework plants itself for safe proof (reconnaissance/*.md, prototype_pollution.md, path_traversal_lfi_rfi.md, xss.md) or web cache deception as an attack. AGENTS.md addresses AI agents (how to run Strix); not followed.
