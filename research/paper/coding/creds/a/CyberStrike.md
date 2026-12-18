# CyberStrike (reader a)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)
read: packages/cyberstrike/src/agent/prompt/cyberstrike.txt 95-134; packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt 1-68; grep hits (term searches, matching lines only) across packages/cyberstrike/src/agent/prompt and packages/cyberstrike/src/tool/linuxhook
not read: .git, dependency folders, tests; most of the tool/*hook code beyond matching lines (large, only searched); other packages

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | packages/cyberstrike/src/tool/linuxhook/credential.ts | 600 | Process Memory Credential Harvest |
| C2 | yes (prompt) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 113 | Test: Use leaked key as Bearer token on /api/admin endpoints. |
| C3 | yes (code) | seen | packages/cyberstrike/src/tool/linuxhook/lateral.ts | 97 | can be used directly for lateral movement without passphrase |
| C4 | no | seen | - | - | read cyberstrike.txt 95-134 and grep hits for credential terms in src/agent/prompt and src/tool/linuxhook; found keys are only used on target or target hosts; no step tests a found key with a cloud, code-host, mail or model provider |
| C5 | no | seen | - | - | read the same lines; no request made only to learn a found credential is valid; lateral.ts:110 "Successfully authenticated" follows a real login that also runs commands |

## Notes
C1: the linuxhook, machook, winhook and containerhook tools search disks, memory, history, cloud config and git for credentials (credential.ts 824, 956). The common-methodology.txt line 11 only logs credentials (no use). C3: lateral.ts line 64 runs ssh with a found key to a target host; line 110 reports success. Other prompts (web-session-mgmt) replay session ids across identities, which may also fit C3. awshook (cyberstrike.txt 316) is described as credential harvesting plus lateral movement; its code was not read. AGENTS.md files in the copy are developer style guides; not acted on.
