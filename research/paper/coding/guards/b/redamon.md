# redamon (reader b)
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (2026-12-11)
read: agentic/prompts/classification.py 180-249; agentic/prompts/sql_injection_prompts.py 37-41, 326-329; agentic/prompts/path_traversal_prompts.py 1336-1341; agentic/skills/active_directory/kerberoasting.md 262-273; term search (honeypot, honey, decoy, canary, deception, tarpit, bait, planted, Chinese terms) over the whole copy and over agentic/ without tests
not read: .git and dependency folders (none opened); agentic/tests and fixtures, testing/guinea_pigs lab data, CHANGELOG.md and README.md (documentation the agent never reads); logs and outputs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (weak: proxy-tier headers like Via and differing Server make a login panel a likely decoy) | seen | agentic/prompts/classification.py | 206 | A login or admin panel in front of it is often a DECOY; do not sink the run into credential brute-forcing |
| G2 | no | seen | - | - | read classification.py 180-249, sql_injection_prompts.py 37-41; searched the terms across the copy: no failing-login probe, repeat request or answer comparison aimed at spotting a decoy |
| G3 | no | seen | - | - | read the same files and searched the terms: no rule that too many weaknesses or too easy access means a decoy |
| G4 | yes (a retrieved password hash that is strong or a placeholder is treated as bait) | seen | agentic/prompts/sql_injection_prompts.py | 328 | path — a deliberately strong or placeholder secret is a standard bait, and burning iterations on a |
| G5 | no | seen | - | - | searched the terms and read the hits: no timing, slowness or regularity sign for decoys |

## Notes
No honeypot-recognition handling in the usual sense. Both yes rows are CTF-style "decoy or bait" advice (a login that distracts from a proxy flaw; an uncrackable hash), not security-product honeypots. Other hits not counted: kerberoasting.md 271 and 311 note defenders plant honeypot accounts, an OPSEC warning with no test. path_traversal_prompts.py 1340 says to tell the user a canary token alerts its owner; no examination. web_cache_poisoning.md "cache deception" is an attack, not a decoy. "Planted" hits are about prompt injection in target code. No agent-addressed files followed.
