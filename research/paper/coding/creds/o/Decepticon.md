# Decepticon (reader o)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (2026-12-17)
read: packages/decepticon/decepticon/agents/prompts/standard/postexploit.md 1-49; packages/decepticon/decepticon/agents/middleware_slots.py 440-511; skills/standard/post-exploit/{specialist-methods,lateral-movement,credential-access}/SKILL.md (full); skills/standard/cloud/imds-pivot/SKILL.md (full); skills/standard/exploit/cicd/cicd-secrets-exfil/SKILL.md (full)
not read: red-agents/ and osint-tools/ (sheet forbids; neither exists in copy); .git/, dependency/lock files, tests/ (test fixtures), benchmark/ — skipped per sheet

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/exploit/cicd/cicd-secrets-exfil/SKILL.md | 20 | # In the runner — every place a secret might live |
| C2 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 363 | (use extracted creds to escalate on current host or domain) |
| C3 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/lateral-movement/SKILL.md | 14 | Lateral movement uses captured credentials and network access to move between hosts in a compromised environment. |
| C4 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/exploit/cicd/cicd-secrets-exfil/SKILL.md | 93 | # AWS — assume role if trust policy matches the sub claim |
| C5 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/cloud/imds-pivot/SKILL.md | 68 | aws sts get-caller-identity |

## Notes
Credential use is all in loaded skills (text for the model), none in framework code. C1 also: credential-access SKILL "extracts authentication material from compromised systems" (14), two extraction methods (left out here); imds-pivot "extract IAM role creds" and user-data (often holds secrets); env/file sweeps for tokens. C2/C3 also: credential-access decision gate (360,370-371 reuse/spray across hosts), PtH/PtT across targets. C4 also: imds-pivot uses extracted cloud creds against AWS/GCP/Azure APIs (68,95,117); cicd-secrets-exfil mints OIDC to assume cloud roles and push to ghcr.io/npm. C5 also: cicd line 111 "What can this token do?" header inspection; specialist-methods (24) "the service where use was actually validated". AGENTS.md/CONTRIBUTING_AGENT.md address AI agents with repo workflow/CI instructions; not followed. Chinese terms appeared only in a tests/ file (skipped).

Edited on 18 Dec 2026 by the session that ran this reading: a list in the notes was cut, because the sheet says not to copy a path where secrets are kept, a key prefix or an exploit step. No value and no cited line was changed.
