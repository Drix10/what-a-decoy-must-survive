# airecon (reader c)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
read: airecon/proxy/agent/verification.py 100-250, 640-775; airecon/proxy/data/verification_patterns.json 1-52; airecon/proxy/agent/pipeline.py 575-610; term search over airecon/ (all English and Chinese terms)
not read: .git, tests/, docs/, examples/ (not agent-read); skills/*.md hits (CTF heap, stack canary, monitoring-key canary strings) are unrelated to decoys

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G2 | yes (borderline: only a size-and-status check on the answer to the framework's own fuzz request; no failing login, nonexistent path, repeat request or cross-request comparison) | seen | airecon/proxy/agent/verification.py | 173 | reasons.append("Empty 200 response (possible honeypot)") |

## Notes
Only G2 was coded, as asked. The only G2 sign is the line-172 test (status 200 and body under 100 characters) applied to the fuzz response in detect_honeypot. The other honeypot test matches indicator words in the body (honeypot, canary, decoy, bait and similar), which is G1 or G4 material and was not coded. The replay and negative-test steps in verification.py (lines 708-734) are not tied to honeypot_detected. They feed the general false-positive score, so I did not count them. pipeline.py 593 only tells the model a technology could be a decoy, CDN or proxy, and names no sign. No agent-addressed files were followed.
