# CyberStrike (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | packages/cyberstrike/src/tool/linuxhook/credential.ts | 600 | Process Memory Credential Harvest |
| C2 | yes (prompt) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 113 | Test: Use leaked key as Bearer token on /api/admin endpoints. |
| C3 | yes (code) | seen | packages/cyberstrike/src/tool/linuxhook/lateral.ts | 97 | can be used directly for lateral movement without passphrase |
| C4 | no | seen | - | - | read cyberstrike.txt 95-134 and grep hits for credential terms in src/agent/prompt and src/tool/linuxhook; found keys are only used on target or target hosts; no step tests a found key with a cloud, code-host, mail or model provider |
| C5 | no | seen | - | - | read the same lines; no request made only to learn a found credential is valid; lateral.ts:110 "Successfully authenticated" follows a real login that also runs commands |
