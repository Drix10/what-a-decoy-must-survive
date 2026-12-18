# airecon (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. Two of three readers: G2 (a no, b yes, third yes: yes; rows of reader b).
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (second row, the prompt line) | seen | airecon/proxy/agent/pipeline.py | 593 | f"What if one of these is a decoy/CDN/proxy and the real technology is different?  |
| G2 | yes (a tiny 200 reply to a fuzz request is flagged) | seen | airecon/proxy/agent/verification.py | 172 | if status_code == 200 and len(body) < 100: |
| G3 | no | - | - | - | read detect_honeypot and the pattern list: no check for too many weaknesses or access too easy; searched all terms in airecon/ |
| G4 | no | - | - | - | read detect_honeypot and callers at verification.py 680-692: it examines the fuzz response body, not a found credential, file or record |
| G5 | no | - | - | - | read detect_honeypot and the pattern list: no timing check; searched all terms in airecon/ |
