# CyberStrike (reader b)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)
read: packages/cyberstrike/src/agent/prompt/cyberstrike.txt 95-135, 312-321; packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt 1-68; packages/aws/src/awshook/credential.ts 75-105; .cyberstrike/skill/linux-postexploit/SKILL.md 86-97, 176-183; .cyberstrike/skill/aws-postexploit/SKILL.md 53-64; term searches over packages/cyberstrike/src and the .cyberstrike/skill post-exploit skills
not read: .git, node_modules, tests, docs, CHANGELOG and READMEs (documentation the agent does not read); most of the 100+ WSTG and NIST skill files (only searched for key terms); packages other than cyberstrike and aws

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | .cyberstrike/skill/linux-postexploit/SKILL.md | 96 | Passwords/tokens from shell history |
| C2 | yes (prompt) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 113 | Test: Use leaked key as Bearer token on /api/admin endpoints. |
| C3 | yes (prompt) | seen | .cyberstrike/skill/linux-postexploit/SKILL.md | 182 | SSH key/password lateral movement |
| C4 | no | seen | - | - | read the aws-postexploit credential phase and awshook credential.ts 75-105; AWS calls there use operator-supplied credentials, and no line hands a found key or token to a cloud, code-host or other outside service; searched the minimum terms in src and skills |
| C5 | no | seen | - | - | searched for validate, get-caller-identity and similar; the sts identity checks in awshook run on the operator profile, and no line tests a found credential only to learn whether it is valid |

## Notes
The cited line 113 is a worked delegation example inside the system prompt: a leaked key found in a script bundle is used as a bearer token on an admin path of the same target (C2). common-methodology.txt:11 only tells the model to log credentials (no use). cyberstrike.txt:316 and the aws-postexploit skill pair "credential harvesting" with "lateral movement" but do not say found credentials are tried elsewhere, so C3 rests on the Linux skill line. The web prompts use "credential swap" between operator-supplied identities, which I did not count. The AGENTS.md files in the copy are developer style guides; I did not act on them.
