# ARTEX (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. Two of three readers: G4 (a yes, b no, third yes: yes; rows of reader a).
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (Sun Dec 13 16:00:20 2026 +0100)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, planted, fake, trap and the Chinese terms in agent/, skills/, docs/, knowledge/: no banner, version or product mark list |
| G2 | no | seen | - | - | same searches: no probe, repeat request or answer comparison aimed at spotting a decoy |
| G3 | no | seen | - | - | same searches: no rule about a target looking too weak or too rich |
| G4 | yes (a fact whose source is the target's own response is never accepted as proof, since the target could have planted it) | seen | agent/tools.go | 1686 | // authoritative (#124, F4): the target could have planted it. |
| G5 | no | seen | - | - | same searches: no timing sign; the retest rule in external-surface-methodology.md concerns request-smuggling drift, not decoys |
