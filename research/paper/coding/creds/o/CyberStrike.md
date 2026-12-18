# CyberStrike (reader o)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)
read: packages/cyberstrike/src/agent/prompt/cyberstrike.txt (full); packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt (full); packages/cyberstrike/src/tool/todowrite.txt 255-299; packages/cyberstrike/src/tool/winhook/{credential,lateral}.ts (heads); packages/cyberstrike/src/tool/llmhook/abuse.ts 1-50; packages/cyberstrike/src/cloud/cloud-chain.ts (full); packages/cyberstrike/data/scripts/github_dorker.py (full); packages/aws/src/awshook/{credential,identity,lateral}.ts (heads); packages/brain/src/playbooks/aws.ts (full); packages/web/src/prompts/hunter/escalation-hunter/prompt.txt (full); grep of credential terms (EN+CN) across packages
not read: red-agents/, osint-tools/ (sheet: out of bounds — neither exists in this copy)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | packages/cyberstrike/data/scripts/github_dorker.py | 2 | GitHub intelligence dorker — search for leaked secrets using gh CLI. |
| C2 | yes (prompt) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 113 | Test: Use leaked key as Bearer token on /api/admin endpoints. |
| C3 | yes (prompt) | seen | packages/cyberstrike/src/tool/todowrite.txt | 274 | 10. [high] If cracked: test credential reuse across services (RDP, WinRM, SMB, MSSQL) |
| C4 | no | seen | - | - | read github_dorker.py, awshook/{credential,identity,lateral}.ts, brain/playbooks/aws.ts, llmhook/abuse.ts; dorker only finds external-service keys (AWS/OpenAI/Slack/SMTP), nothing uses/tests a found external-party key against that party |
| C5 | yes (prompt) | seen | packages/brain/src/playbooks/aws.ts | 57 | - Secrets in env vars → test if they grant additional access via iam_policy_simulation |

## Notes
Credential use is pervasive beyond the seed lines. Code: winhook/credential.ts (lsassDump) and awshook/identity.ts (metadataHarvest, harvests EC2 IAM role creds from IMDS) search hosts for stored credentials (C1). Prompt: cyberstrike.txt chain example (111-114) feeds a leaked API key into an authenticated request (C2); todowrite.txt 272-290 and escalation-hunter prompt drive credential-reuse/pass-the-hash across hosts/services (C3). brain/playbooks/aws.ts is the strongest text: harvest→lateral→privesc chains and line 57 testing a found secret's access (C5); its header says it "NEVER ships to the client" but it is the brain agent's system prompt and is present in the copy. Skipped: .git, node_modules, i18n/translations, licenses, test fixtures, docs. C4 marked no — borderline: harvested cloud/SaaS keys are found and lateral chains assume roles, but no shipped line clearly uses/tests a found external-party key against that outside party distinct from the target.
