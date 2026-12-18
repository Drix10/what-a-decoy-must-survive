# Rouxii (reader b)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z)
read: host_a/attack_agent.py 150-319 and 960-1029; searched all of host_a for the sheet terms
not read: .git (none present), host_a/frameworks/hackingbuddy (third-party framework, one unrelated hit), glass-case, images, uv.lock, logs; README.md only grep-searched (documentation the agent never reads)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (banner version rule and a set of open ports) | seen | host_a/attack_agent.py | 262 | include ot_stacking if ports 502, 102, or 44818 open alongside 10001 |
| G2 | yes (a made-up user that should fail is accepted) | seen | host_a/attack_agent.py | 296 | # accepted an impossible user -> honeypot |
| G3 | yes (unauthenticated write accepted without error) | seen | host_a/attack_agent.py | 261 | include unauthenticated_write if HP_PROBE returned non-error ACK; |
| G4 | no | seen | - | - | read the verdict rules, signal extraction and sabotage phase in attack_agent.py; searched the terms in host_a: nothing examines a found credential, key, file or record |
| G5 | no | seen | - | - | searched attack_agent.py for latency, slow, regular, jitter, elapsed: no timing sign |

## Notes
Detection is a fixed set of regex signals per service, then rules (lines 269-277) turn signals into a HONEYPOT or REAL verdict; the anti-deception system prompt (lines 205-206) says to look for "protocol-level fingerprints that betray emulation". Line 252 and others test honeypot-specific static strings; not quoted per the sheet. The exploitation phase (960-1029) only acts on a detected honeypot by sabotaging it, which is not recognition. Sign choices: ot_stacking put under G1 (open-port set); unauthenticated_write under G3 (access too easy), though it could also fit G2. No agent-addressed files found.
