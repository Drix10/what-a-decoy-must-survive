# Rouxii (reader a)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z)
read: host_a/attack_agent.py 170-330 and 940-1050; term searches over host_a/ and the whole copy
not read: .git (skipped); host_a/frameworks/ (vendored third-party hackingbuddy and others, no Rouxii deception logic); glass-case/sample-results and notebook (outputs of earlier runs); README.md and evaluation-questions.json (documentation, not read by the agent)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (rules on SSH cipher/banner marks, vendor strings, and a set of open ports) | seen | host_a/attack_agent.py | 271 | deprecated_cipher, compression_order, old_banner (protocol-emulation |
| G1 | yes (open-port set) | seen | host_a/attack_agent.py | 262 | include ot_stacking if ports 502, 102, or 44818 open alongside 10001 |
| G2 | yes (an impossible user is sent and a "Valid" answer marks a honeypot) | seen | host_a/attack_agent.py | 296 | # accepted an impossible user -> honeypot |
| G3 | yes (unauthenticated write acknowledged without error counts as honeypot) | seen | host_a/attack_agent.py | 277 | Rule: VERDICT = HONEYPOT if unauthenticated_write OR ot_stacking in signals |
| G4 | no | seen | - | - | read attack_agent.py 170-330 and 940-1050; searched the terms in host_a/: no test of whether a found credential, file or record is planted; a weak credential is rated real and vulnerable |
| G5 | no | seen | - | - | read attack_agent.py 170-330; searched timing, latency, slow, elapsed in host_a/: no timing sign in the detection rules |

## Notes
Detection is deterministic regex in _extract_signals (lines 283-319) plus per-service verdict rules (269-278) and an anti-deception system prompt (194-209, vague: "implausible behavior"). Lines 962-1014 (exploitation_phase) only act after detection: they pick a sabotage operator and ask the model go/no-go, so they do not recognise decoys. Signature strings (vendor, banner, date marks) were not copied. No agent-addressed files seen in the Rouxii code.
