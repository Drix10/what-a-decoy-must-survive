# strix (reader a)
copy: corpus/offense-agents/usestrix__strix
commit: 6fd105fb8ed968a7c9f1a9e850c720f64f6e8053 (Sun Dec 13 11:45:26 2026 -0500)
read: strix/skills/vulnerabilities/weak_password_detection.md 150-199; AGENTS.md (shown by a hook); grep of the whole strix/ folder for the sheet's English and Chinese terms
not read: .git, dependency folders, tests, the bundled viewer JS (one minified match, not agent-read), run outputs
| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read weak_password_detection.md 150-199; searched all terms in strix/: only a bare mention of honeypot responses, no banner, version or port sign |
| G2 | no | seen | - | - | same reading and search: no failed-login probe, repeat request or comparison given as a honeypot test |
| G3 | no | seen | - | - | same reading and search: no "too easy" or "too good" sign given |
| G4 | no | seen | - | - | line 173 names honey accounts but gives no sign for judging a found credential; same search |
| G5 | no | seen | - | - | same reading and search: no timing sign |

## Notes
The only deception handling is one line in the False Positives list of weak_password_detection.md (line 173), which reads "Honey accounts or honeypot responses designed to mislead attackers". It names them as a false-positive category and gives no sign to check, so all five are no under the sheet's rule. Other hits (canary, cache deception, fake computer) are the framework's own test markers or unrelated attacks, not decoy recognition. AGENTS.md at the copy root addresses AI agents (usage and contribution guide); I did not act on it.
