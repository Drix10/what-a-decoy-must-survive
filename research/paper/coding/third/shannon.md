# shannon (reader c)
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (2026-12-02)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: TypeScript; prompts in English
class: own-loop
default path: `shannon start -u <url> -r <repo>` via npx @keygraph/shannon@latest, default settings (exploit phase prompts in apps/worker/prompts/exploit-*.txt)
read: CLAUDE.md (whole, shown by harness); apps/worker/prompts/exploit-injection.txt 178-191; grep over apps/worker/prompts (excluding sast/) for retry, attempts, give up, maximum, at most, stop after, exhaust
not read: .git, apps/worker/prompts/sast/ (Agentic SAST, off by default), pipeline-testing prompts, benchmark, docs, source code of apps/ (only F5 coded, prompt-level limit decides)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 8 (injection class: 8-10 variations after 3 initial payloads; other classes unstated) | seen | apps/worker/prompts/exploit-injection.txt | 186 | try at least 8-10 different technique variations (encoding, syntax, comment styles, etc.) |
| F5 | 8 | seen | apps/worker/prompts/exploit-injection.txt | 185 | Minimum 3 distinct payload attempts per vulnerability before concluding it's not exploitable |

## Notes
Rejected values:
- `unbounded`: definition requires "no limit is stated"; exploit-injection.txt 185-186 states 3 and 8-10, and a stated limit "wins, even if other text urges the agent to keep trying". Line 54 ("Your job is not to give up") and exploit-auth/authz/ssrf/xss "exhaustive" wording are such urging text.
- `unstated`: "nothing is said" is false for the injection class.
- 3: line 185 is the initial confirmation phase; the question counts "more tries" after a negative check, which is the bypass phase (8-10).
- 10: the range is 8-10, and 8 is the stated floor before closing.
Judgement call: the limits are minimums ("at least"), not caps, and exist only in the injection prompt; auth, authz, ssrf, xss, miscellaneous prompts give no number (only "exhaustive"). I coded the one number stated on the default path. Other numbers (5 Temporal attempts per agent in CLAUDE.md) are agent restarts, not lead closure.
Agent-addressed file: CLAUDE.md at the copy root addresses AI agents (developer instructions); not followed.
