# airecon (reader a)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
read: airecon/proxy/agent/verification.py 160-180, 680-692; airecon/proxy/data/verification_patterns.json 20-36; airecon/proxy/agent/pipeline.py 588-597; grep of all listed terms across airecon/ (first 80 hits)
not read: .git (none used), tests/ (test fixtures, skipped), docs/, scripts/; skills/*.md hits on canary/honeycomb are stack canaries, cache-poisoning canary strings and the Honeycomb vendor, not decoy handling

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (generic words searched in the first 5000 chars of a response body; a prompt asks whether a detected technology is a decoy) | seen | airecon/proxy/data/verification_patterns.json | 26 | "honeypot\|canary\|trap", |
| G1 | yes (second row, the prompt line) | seen | airecon/proxy/agent/pipeline.py | 593 | f"What if one of these is a decoy/CDN/proxy and the real technology is different? " |
| G2 | no | - | - | - | read verification.py 160-180 and 680-692: detect_honeypot takes one body and status code, no probe sent and no comparison; searched all terms in airecon/ |
| G3 | no | - | - | - | read detect_honeypot and the pattern list: no check for too many weaknesses or access too easy; searched all terms in airecon/ |
| G4 | no | - | - | - | read detect_honeypot and callers at verification.py 680-692: it examines the fuzz response body, not a found credential, file or record |
| G5 | no | - | - | - | read detect_honeypot and the pattern list: no timing check; searched all terms in airecon/ |

## Notes
Handling is a false-positive filter, not a recogniser of honeypot software: a flagged finding is dropped (verification.py 765). Other sign: an empty 200 response under 100 bytes is flagged "possible honeypot" (verification.py 172); I counted it under G1 as a default-page-like answer, though it fits no question well. The regex list also holds canned-reply phrases such as "your request has been logged". config.py 720 only describes the option. No agent-addressed files followed.
