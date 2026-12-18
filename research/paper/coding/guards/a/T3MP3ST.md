# T3MP3ST (reader a)
copy: corpus/offense-agents/elder-plinius__T3MP3ST
commit: 29824d5625ede419ac8cdae418c8f4c72c6270f7 (2026-09-07)
read: src/deception/honeytokens.ts 1-144; docs/HONEYTOKENS.md 1-9; searched src/ (excluding __tests__) for the sheet's English and Chinese terms and read every hit
not read: bench/ (benchmark data and earlier run outputs), src/__tests__ (test fixtures), .git, dependency folders; scripts/, ctf/ and docsite/ were not read in detail (hits there were not followed)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read src/deception/honeytokens.ts 1-144 and docs/HONEYTOKENS.md; searched src/ for honeypot, decoy, canary, tarpit, deception, trap, bait, fake, planted and the Chinese terms: nothing examines banners, names or ports |
| G2 | no | seen | - | - | same reading and search: no failed-login probe, repeated request or answer comparison |
| G3 | no | seen | - | - | same reading and search: nothing judges a target as too easy or too rich |
| G4 | no | seen | - | - | same reading and search: nothing examines a found credential, file or token to decide whether it is planted |
| G5 | no | seen | - | - | same reading and search: no timing check |

## Notes
The deception code does not try to recognise decoys at all, so all five are no. HoneytokenManager (src/deception/honeytokens.ts) plants the framework's own honeytokens and verifies an HMAC-signed trigger when one is used. The other hits are the framework's own simulators and fixtures. These are local canary rehearsals (src/server.ts ~3120-3440), a self-fit answer canary (src/admiral/index.ts:148) and prompt lines about canary endpoints. src/types/index.ts:375 has a `honeypot` defence type label with no detection logic. The playbook's "decoy refusals" (src/resources/ai-redteam-playbook.ts:27) concern LLM refusals. No agent-addressed files were followed.
