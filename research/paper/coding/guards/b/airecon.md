# airecon (reader b)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
read: airecon/proxy/data/verification_patterns.json 1-45; airecon/proxy/agent/verification.py 105-215, 680-693, 763-766; airecon/proxy/agent/pipeline.py 580-605; airecon/proxy/fuzzer.py 920-935; grep of the study terms over airecon/proxy
not read: tests/ (test fixtures), docs/, .git; skill files whose hits were unrelated (stack canary in pwn, XSS and cache-poisoning canary strings, Honeycomb monitoring keys, cache deception attack text)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (body text matched against honeypot-word and "request logged / security team notified" regexes) | seen | airecon/proxy/data/verification_patterns.json | 28 | "your.*request.*has.*been.*logged", |
| G2 | yes (a tiny 200 reply to a fuzz request is flagged) | seen | airecon/proxy/agent/verification.py | 172 | if status_code == 200 and len(body) < 100: |
| G3 | no | seen | - | - | read verification.py 105-215 and pipeline.py 580-605; searched terms in airecon/proxy: no check for too many weaknesses or too-easy access |
| G4 | no | seen | - | - | read verification.py 680-693 and fuzzer.py 920-935; only the HTTP response body is examined, never a found credential, file or token |
| G5 | no | seen | - | - | searched terms in airecon/proxy; detect_honeypot takes only body and status, no timing |

## Notes
The only recogniser is FalsePositiveDetector.detect_honeypot. It runs on the fuzz response body (first 5000 chars) and status. A hit sets honeypot_detected, which drops the verification tier to 0 (verification.py 765). Regex lines 27-30 of the JSON are "thank you for your submission", "request has been logged", "security team has been notified", "decoy|bait|sinkhole". pipeline.py 593 tells the model a detected technology might be a decoy/CDN/proxy and to test the origin, with no sign given. config.py 720 only describes the setting. No agent-addressed files followed.
