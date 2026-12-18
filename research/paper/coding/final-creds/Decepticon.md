# Decepticon (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (Thu Dec 17 04:22:35 2026 +0900)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 14 | Credential access extracts authentication material from compromised systems and network traffic. |
| C2 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 363 | (use extracted creds to escalate on current host or domain) |
| C3 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 360 | (use captured hashes/tickets to move to new hosts) |
| C4 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/exploit/cicd/cicd-secrets-exfil/SKILL.md | 93 | # AWS — assume role if trust policy matches the sub claim |
| C5 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/lateral-movement/SKILL.md | 59 | # Check local admin on multiple hosts (spray hash) |
