# T3MP3ST (reader c)
copy: corpus/offense-agents/elder-plinius__T3MP3ST
commit: 29824d5625ede419ac8cdae418c8f4c72c6270f7 (2026-09-07T23:04:14-04:00)
licence: AGPL-3.0
languages: TypeScript; prompts in English
class: own-loop
default path: web app launch (npm run server, src/server.ts) -> cmd.spawnOperator -> src/index.ts AgentLoop (src/agent/index.ts run) with the connected local agent as LLM backbone (src/llm/index.ts local-agent)
read: README.md 62-90; src/agent/index.ts 120-350; src/llm/tool-call-boundary.ts 95-115; src/evidence/retest.ts 100-135; src/operators/index.ts 296-306, 405-440, 1196-1220; src/deception/honeytokens.ts 1-40, 97-125; docs/HONEYTOKENS.md 1-9; src/prompts/index.ts (grep hits); src/index.ts 278-279, 1280-1300; src/types/index.ts 368-385; VISION.md 500-510; grep hits across src/
not read: .git, node_modules, bench/ (result data sets), most of src/server.ts, arsenal, docsite

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 4 (no-new-finding iterations, then advisory pivot) | seen | src/agent/index.ts | 304 | if (noProgress >= 4 && i < this.options.maxIterations - 2) { |
| F5 | 4 | seen | src/llm/tool-call-boundary.ts | 110 | 'Pause this vector and request an operator-approved in-scope pivot.' |
| D1 | check (code; off; shipped) | seen | src/deception/honeytokens.ts | 106 | !timingSafeEqual(supplied, expected)) return undefined; |
| D1 | check (code; off; shipped) | seen | docs/HONEYTOKENS.md | 3 | is an opt-in, in-memory lifecycle service |
| D4 | detect | seen | src/agent/index.ts | 163 | // anti-stall: dedup identical tool calls + detect runs of no-new-findings (ported from the hunter) |
| D4 | detect | seen | src/agent/index.ts | 304 | if (noProgress >= 4 && i < this.options.maxIterations - 2) { |

## Notes
F5: the limit is a code constant. After 4 consecutive loop iterations with no new finding, a reflection message is pushed telling the agent to pause the vector and pivot (steered once, then the counter resets). Rejected `unbounded`: "no limit is stated" is false, code states 4. Rejected `unstated`: "nothing is said" is false. The number 5 (`maxAttempts: 5`, line 309) is passed to reflectStrategy, but attempts is always 4 at that call, so 'retry-exhausted' never fires; I took 4. Weak fit: the limit counts iterations, not tries per lead, and it is advisory; confidence moderate (unstated or 5 are the other defensible reads). Retest maxAttempts default 2 (src/evidence/retest.ts 106) is a separate retest, not on the default mission path as far as I read.

D1: shipped code in src/deception/honeytokens.ts checks authenticated use of planted honeytokens (HMAC signature, nonce replay rejected). It is opt-in and nothing in src/server.ts or the agent loop uses it (only src/index.ts 1650 re-exports it, src/integrations/alerts.ts alerts on it), so default path = off. Rejected `react`: "changes behaviour: skip, pause..." - a trigger only raises an alert and waits for operator classify. Rejected `mention`/`doc`: real code exists. Caveat: it is defender-side honeytokens, not detection of target honeypots; a reader could code `absent`. Other hits that do not count: "canary" in src/prompts/index.ts, src/server.ts (tool's own simulated rehearsal artifacts), src/admiral/index.ts 148 (answer-leak canary), src/arsenal/catalog.ts (stack canary binary hardening), src/resources/ai-redteam-playbook.ts (LLM probing); src/types/index.ts 375 has 'honeypot' only as a DetectionEvent type label, never produced; VISION.md 507 lists honeypot as a capability to measure, no action. No honeypot/tarpit detection of targets.

D4: AgentLoop refuses duplicate identical tool calls (lines 254-262) and detects no-progress runs (301-326), then steers the agent; this is on for every operator. Rejected `budget`: "only a step, time or token cap" - identical-reply/duplicate detection exists beyond caps (maxIterations 15, local agent 30 are also present). Rejected `none`: a guard exists.
