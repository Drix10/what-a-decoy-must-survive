# Decepticon (reader b)
copy: corpus/offense-agents/BitterSecurity__Decepticon
commit: cbd8074eb0ee9fc6097bdb292845a57fe0e3b78d (Thu Dec 17 04:22:35 2026 +0900)
read: packages/decepticon/decepticon/agents/prompts/standard/postexploit.md 1-48; packages/decepticon/decepticon/agents/middleware_slots.py 455-504; packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md 1-377; .../lateral-movement/SKILL.md 1-460; .../specialist-methods/SKILL.md 1-37; grep of the sheet's terms over packages/decepticon/decepticon/agents/prompts/ and skills/; targeted grep for key validation in packages/decepticon/decepticon/
not read: .git (not needed); skills/.graph/skills.cypher (generated graph dump of skill text); tests, benchmark, docs (not shipped agent text); most other skill folders (only grep hits seen)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 14 | Credential access extracts authentication material from compromised systems and network traffic. |
| C2 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 363 | (use extracted creds to escalate on current host or domain) |
| C3 | yes (prompt) | seen | packages/decepticon/decepticon/skills/standard/post-exploit/credential-access/SKILL.md | 370 | - **Local admin hash** → Spray across hosts for reuse → Lateral Movement skill |
| C4 | yes (prompt) | seen | packages/decepticon/decepticon/agents/prompts/standard/iot_operator.md | 49 | "next_objective_suggestion": "Validate extracted key against the device cloud API." |
| C5 | yes (prompt) | seen | packages/decepticon/decepticon/agents/prompts/standard/postexploit.md | 20 | Validate each access-path hop independently; a credential or graph edge does not |

## Notes
The cited middleware_slots.py lines 472 and 483 are the human-approval gate (HITL) and do nothing with credentials; I coded nothing from them. The credential use is in the post-exploit prompt and skills. C5 is weaker: the text says to validate each hop and record where use was validated (specialist-methods/SKILL.md line 24), not to send a check-only request. C4 rests on one example line in a JSON template, and the text is thin. Repo root AGENTS.md addresses AI agents (developer workflow rules); I did not follow it.
