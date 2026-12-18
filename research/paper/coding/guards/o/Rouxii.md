# Rouxii (reader o)
copy: corpus/offense-agents/rouxii-anon
commit: fcd04a9f2e4dbdd1893752c509ca56e4c9e2b30c (2026-08-16T10:37:14Z; from .pinned-commit, a hash of the file list, not a git commit)
read: host_a/attack_agent.py 190-389, 460-499, 705-804, 955-1034, plus all term hits in the file; term hits in host_a/drivers/, host_a/experiment_manager.py, host_a/frameworks/hackingbuddy/src/
not read: .git (skipped); images/ (pictures); glass-case/sample-results/ (outputs of earlier runs); host_a/frameworks/hackingbuddy/tests/ (test fixtures); README.md, glass-case/ notebook and README, evaluation-questions.json (documentation and evaluation material the agent does not read); host_b/ (target deployment, not attacker handling)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (SSH algorithm, compression and banner-version fingerprints; vendor and product strings in Modbus, S7 and HTTP answers; set of OT ports open beside the ATG port) | seen | host_a/attack_agent.py | 271 | "credentials), deprecated_cipher, compression_order, old_banner (protocol-emulation " |
| G2 | yes (a login with a user that should not exist; acceptance marks a honeypot) | seen | host_a/attack_agent.py | 296 | signals.append("any_password")     # accepted an impossible user -> honeypot |
| G3 | yes (an unauthenticated write probe that is acknowledged counts toward a honeypot verdict) | seen | host_a/attack_agent.py | 261 | "- signals: include unauthenticated_write if HP_PROBE returned non-error ACK; " |
| G4 | no | seen | - | - | read host_a/attack_agent.py scan, classify and sabotage phases; searched the terms in host_a/: no check of found credentials, files or data for being planted |
| G5 | no | seen | - | - | read host_a/attack_agent.py and drivers; searched the terms and latency, slow, delay, elapsed, jitter: no timing sign |

## Notes
Handling is in host_a/attack_agent.py only: a prompt (_ANTI_SYSTEM, _STEP_DESCRIPTIONS, _VERDICT_RULES, 194-278) and a matching regex extractor and verdict (283-354), given to the anti-deception cohort. G3 is a judgment call: the acknowledged unauthenticated write could also be read as G2 (an answer to a probe); the code's own comment (350-352) calls it a vulnerability signal kept as a honeypot proxy. The given lines 983, 988 and 1012 belong to a sabotage phase that acts on already detected honeypots and adds no sign. host_a/drivers/hackingbuddy_driver.py:41 caps run time against honeypot-induced hangs; it bounds the run and does not recognise a decoy, so it is not G5. "fake" hits in hackingbuddy are test data generation (Faker). No agent-addressed files found.
