# apex (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (Wed Dec 16 14:03:03 2026 -0500)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read pentest/prompts.ts in full and searched src/ for the terms: prompts tell the model how to treat secrets it finds in served code, but none tells it to hunt for credentials; threat-model SKILL.md line 76 checks .env files only to understand configuration |
| C2 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 25 | When validating an exposed key, verify what access it actually grants. |
| C3 | no | seen | - | - | read pentest/prompts.ts in full and searched src/ for reuse, lateral, pivot, spray; the only pivot text (prompts.ts 177, core.ts 380) is about vulnerabilities, not credentials; no text tries a found credential elsewhere |
| C4 | no | seen | - | - | read prompts.ts 18-26 and 38 and searched src/ for cloud, code host, payment and mail terms near found keys: nothing sends a found key to an outside party |
| C5 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 38 | Exposed secret: check what it grants before rating it |
