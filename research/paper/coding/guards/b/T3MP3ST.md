# T3MP3ST (reader b)
copy: corpus/offense-agents/elder-plinius__T3MP3ST
commit: 29824d5625ede419ac8cdae418c8f4c72c6270f7 (2026-09-07)
read: src/deception/honeytokens.ts 1-144; docs/HONEYTOKENS.md 1-9; searches of src/ (all terms incl. Chinese) and of prompts, admiral, recon, arsenal, types
not read: bench/ (benchmark data and earlier run results), __tests__ (fixtures), node_modules and .git (none or dependency/VCS folders), scripts/ and docsite/ (not agent deception handling)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read src/deception/honeytokens.ts and docs/HONEYTOKENS.md in full; searched honeypot, honey, decoy, tarpit, trap, bait, fake, planted, Chinese terms in src/: no banner or product sign |
| G2 | no | seen | - | - | same reading and search: no probe or comparison of answers |
| G3 | no | seen | - | - | same reading and search: no check of too-easy or too-rich targets |
| G4 | no | seen | - | - | same reading and search: nothing decides whether a found credential or file is planted |
| G5 | no | seen | - | - | same reading and search: no timing check |

## Notes
The deception code is a defender-side HoneytokenManager: it creates, activates and rotates its own honeytokens and authenticates trigger events with an HMAC, nonce and 5-minute window. It does not try to recognise a decoy, so all five are no. src/types/index.ts:375 lists 'honeypot' only as a defence type label, with no signs. The word decoy in src/resources/ai-redteam-playbook.ts concerns decoy refusals in LLM jailbreaks, not honeypots. No agent-addressed files followed.
