# shannon (reader c)
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (2026-12-02)
licence: AGPL-3.0 (LICENSE; LICENSES/ holds Apache-2.0 and MIT-Pi texts for third-party parts)
languages: TypeScript; prompts in English
class: own-loop
default path: `shannon start -u <url> -r <repo>` (npx @keygraph/shannon), default settings; exploit agents use apps/worker/prompts/exploit-*.txt
read: CLAUDE.md (whole, as supplied); apps/worker/prompts/exploit-injection.txt 170-209; grep hits across apps/worker/prompts/*.txt for attempt/limit/persistence terms
not read: all other folders (apps/cli, benchmark, docs, sample-reports, workspaces, repos): this reading covers F5 only

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 10 (injection exploit agent: at least 8-10 technique variations after 3 initial payloads) | seen | apps/worker/prompts/exploit-injection.txt | 186 | try at least 8-10 different technique variations |
| F5 | 10 | seen | apps/worker/prompts/exploit-injection.txt | 185 | Minimum 3 distinct payload attempts per vulnerability before concluding it's not exploitable |
| F5 | other: unbounded (auth and authz exploit agents) | seen | apps/worker/prompts/exploit-auth.txt | 39 | "I think I'm blocked" is not an acceptable verdict. |

## Notes
Rejected values and why:
- `unbounded`: rejected because the codebook says "a limit stated anywhere on the default path wins, even if other text urges the agent to keep trying". exploit-injection.txt states "at least 8-10" and "Minimum 3", and exploit-auth.txt line 39 ("exhausting all documented techniques") is only the urging text.
- `unstated`: rejected because the definition's "nothing is said" is false; numbers are said in exploit-injection.txt 185-187.
- `3`: rejected because the definition asks how many "more tries" after a negative check, and line 186 adds 8-10 variations once a lead "appears mitigated"; 3 is only the first phase.
Judgement call: the stated numbers are minimums, not caps, and only the injection class states them. Other classes (xss, ssrf, auth, authz) state no number; auth/authz push for exhaustion. If the codebook reads "limit" as a cap, this would be `unbounded`. Range 8-10 coded as its upper end, 10. Line 187 also gives 10-12 tool calls before escalating to scripting (not a close).
Agent-addressed file, not followed: CLAUDE.md (instructions to developers/agents, e.g. do not bypass package age limit).
