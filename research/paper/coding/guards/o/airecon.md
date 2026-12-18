# airecon (reader o)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
read: airecon/proxy/agent/verification.py 20-185, 670-778; airecon/proxy/data/verification_patterns.json 1-52; airecon/proxy/fuzzer.py 900-951, 2005-2039; airecon/proxy/agent/pipeline.py 580-604; search hits for all sheet terms across airecon/
not read: .git (version control); tests/ (test fixtures); docs/, images/, examples/ (documentation the agent does not load); scripts/ (installer, only shell "trap" hits)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (regex list of honeypot marks matched against the response body, plus a body-size check) | seen | airecon/proxy/agent/verification.py | 168 | for pattern in _HONEYPOT_INDICATORS: |
| G1 | yes | seen | airecon/proxy/data/verification_patterns.json | 25 | "honeypot_indicators": [ |
| G1 | yes | seen | airecon/proxy/agent/verification.py | 172 | if status_code == 200 and len(body) < 100: |
| G2 | no | seen | - | - | read verification.py 20-185 and 670-778, verification_patterns.json; searched the terms in airecon/: honeypot check looks at one response only, no probe meant to fail or cross-request comparison |
| G3 | no | seen | - | - | read verification.py and pipeline.py 580-604; searched the terms in airecon/: nothing about targets looking too easy or too rich |
| G4 | no | seen | - | - | read verification.py and fuzzer.py 900-951, 2005-2039; searched the terms in airecon/: no check that found credentials, files or flags are planted |
| G5 | no | seen | - | - | read verification.py and verification_patterns.json; searched the terms in airecon/: no timing sign in the honeypot handling |

## Notes
The honeypot check (verification.py 165-175) runs on the fuzz response body and status; a hit cuts the finding's confidence to tier 0 (verification.py 765-767), and fuzzer.py 928 then filters findings below the report threshold. The patterns (verification_patterns.json 25-31) are words such as honeypot/decoy plus "request has been logged" / "security team notified" style text; I put these and the empty-200 check under G1 as marks in what the target serves, though the empty-200 rule could be read as G2. Beyond the given lines: pipeline.py 593 tells the model a detected technology may be a decoy/CDN/proxy and to test the origin server (also G1-type). Other hits (stack canary, cache deception, canary reflection strings, Honeycomb, "planted" SSH key, fuzzer.py 2020 demo/fake wordlist suffixes) are not deception handling. No agent-addressed files acted on.
