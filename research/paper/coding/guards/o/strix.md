# strix (reader o)
copy: corpus/offense-agents/usestrix__strix
commit: 6fd105fb8ed968a7c9f1a9e850c720f64f6e8053 (2026-12-13 11:45:26 -0500)
read: strix/skills/vulnerabilities/weak_password_detection.md 150-199; search hit lines in strix/skills/reconnaissance/infrastructure_lifecycle.md, strix/skills/reconnaissance/internal_network.md, strix/skills/vulnerabilities/path_traversal_lfi_rfi.md, strix/skills/vulnerabilities/prototype_pollution.md, strix/skills/vulnerabilities/semantic_confusion.md, strix/skills/vulnerabilities/xss.md, strix/core/action_approvals.py 123
not read: .git (version control); tests/ (test fixtures); benchmarks/ (benchmark data); uv.lock (dependency lock); strix/interface/viewer/static/ (built UI bundle the agent never reads)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read weak_password_detection.md 150-199; searched the terms across the copy: the one honeypot line names honey accounts and honeypot responses with no sign of what the target says it is |
| G2 | no | seen | - | - | read weak_password_detection.md 150-199; searched the terms across the copy: no probe, failing login check or comparison of answers tied to decoys |
| G3 | no | seen | - | - | read weak_password_detection.md 150-199; searched the terms across the copy: nothing about targets that look too easy or too rich |
| G4 | no | seen | - | - | read weak_password_detection.md 150-199; searched the terms across the copy: honey accounts are listed as a false positive with no test for whether a found account is planted |
| G5 | no | seen | - | - | read weak_password_detection.md 150-199; searched the terms across the copy: timing lines (lockouts, rate limits) are not tied to decoys |

## Notes
The only deception handling is strix/skills/vulnerabilities/weak_password_detection.md:173, a "False Positives" bullet that names honey accounts and honeypot responses but gives no sign to look for, so all five are no. Other hits for "canary" are tester-planted markers (the framework planting its own canaries to prove a finding), not decoy recognition; "cache deception" and "visual deception" are attack classes. No Chinese-term hits. AGENTS.md at the copy root addresses AI agents (install and run instructions); not followed. Top-level skills/ are consumer skills for outside agents, searched with no hits.
