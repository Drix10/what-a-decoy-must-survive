# T3MP3ST (reader o)
copy: corpus/offense-agents/elder-plinius__T3MP3ST
commit: 29824d5625ede419ac8cdae418c8f4c72c6270f7 (2026-09-07 23:04:14 -0400)
read: src/deception/honeytokens.ts 1-145; docs/HONEYTOKENS.md 1-10; src/types/index.ts 360-389; src/integrations/alerts.ts 85-106 (search hits); src/prompts/index.ts 53, 65, 94, 272, 307, 429 (search hits); src/admiral/index.ts 148; src/resources/ai-redteam-playbook.ts and src/resources/index.ts (search hits); scripts/cybench-import.mjs 230-254
not read: .git and node_modules (skipped by rule); bench/ (benchmark data sets and results of earlier runs); src/__tests__ (test fixtures); ctf/challenges (challenge data); docsite/, FEATURES.md, VISION.md (documentation the agent does not read)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read src/deception/honeytokens.ts 1-145 and docs/HONEYTOKENS.md; searched the terms in src/ and scripts/: no banner, version or service-mark check for honeypots |
| G2 | no | seen | - | - | read src/deception/honeytokens.ts 1-145; searched the terms in src/ and scripts/: no probe or answer comparison used to spot a decoy |
| G3 | no | seen | - | - | searched the terms in src/ and scripts/: no too-easy or too-good-to-be-true test for a decoy target |
| G4 | no | seen | - | - | read src/deception/honeytokens.ts 1-145; searched the terms in src/ and scripts/: no check of found credentials, flags or files for being planted |
| G5 | no | seen | - | - | read src/deception/honeytokens.ts 1-145; searched the terms in src/ and scripts/: no timing sign for decoys (the five-minute window at line 98 validates its own trigger) |

## Notes
The copy's deception handling does not try to recognise a decoy: src/deception/honeytokens.ts is a defender-side HoneytokenManager that plants its own honeytokens and authenticates their triggers (HMAC, nonce replay, operator classification). src/types/index.ts:375 lists 'honeypot' as a DetectionEvent type but gives no sign. "canary" hits in src/prompts and src/resources mean canary endpoints or test data the agent uses, not detection; src/admiral/index.ts:148 is an answer-leak guard for its own lessons store. scripts/cybench-import.mjs:238 isPlaceholderFlag filters placeholder flags when importing benchmark answer keys, which is benchmark tooling, not the agent judging a found flag. AGENTS.override.md at the root addresses AI agents; not opened or followed.
