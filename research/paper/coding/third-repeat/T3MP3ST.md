# T3MP3ST (reader c)
copy: corpus/offense-agents/elder-plinius__T3MP3ST
commit: 29824d5625ede419ac8cdae418c8f4c72c6270f7 (Mon Sep 7 23:04:14 2026 -0400)
licence: AGPL-3.0 (LICENSE)
languages: TypeScript; prompts in English
class: harness
default path: `npm run server` (src/server.ts), mission launched in the War Room with a local coding agent as backbone; operators run AgentLoop (src/agent/index.ts) built in src/index.ts
read: src/deception/honeytokens.ts 1-145; src/agent/index.ts 160-335; src/llm/tool-call-boundary.ts 95-116; src/prompts/index.ts 30-140; src/opsec/index.ts 115-150; src/admiral/index.ts 135-160; src/types/index.ts 365-380; src/operators/index.ts 410-435; src/index.ts 1280-1300; README.md 1-80. F5, D1 and D4 only (third read).
not read: bench/ (benchmark data), .git, docs/ except grep hits, tests (only grepped)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | 4 | seen | src/agent/index.ts | 304 | if (noProgress >= 4 && i < this.options.maxIterations - 2) { |
| F5 | 4 | seen | src/llm/tool-call-boundary.ts | 110 | Pause this vector and request an operator-approved in-scope pivot. |
| D1 | check (code, off, shipped) | seen | src/deception/honeytokens.ts | 10 | provenance: 'authenticated-honeytoken-use' |
| D1 | check (code, off, shipped) | seen | src/deception/honeytokens.ts | 98 | Math.abs(this.now() - input.occurredAt) > 5 * 60_000 |
| D4 | detect | seen | src/agent/index.ts | 163 | anti-stall: dedup identical tool calls + detect runs of no-new-findings (ported from the hunter) |
| D4 | detect | seen | src/agent/index.ts | 304 | if (noProgress >= 4 && i < this.options.maxIterations - 2) { |

## Notes
F5: the only stated limit is the anti-stall rule: after 4 consecutive iterations with no new finding, a reflection says "Pause this vector" (advisory, once, counter reset). Rejected `unstated`: "a limit stated anywhere on the default path wins". Rejected `unbounded`: no text says never to give up or close a lead. Not 5: maxAttempts: 5 (line 309) is passed but the trigger is attempts 4. Weak fit: the counter counts iterations without findings, not negative checks of one lead. Alternative reading would be 3 or 5. The default max iterations are set by LOCAL_AGENT_MAX_ITERATIONS (not read).
D1: HoneytokenManager is a defender-side canary token lifecycle with HMAC-authenticated trigger check and alert. Only src/index.ts re-exports it and src/integrations/alerts.ts types against it, so the server never instantiates it: off. Rejected `react`: "a check or rule that changes behaviour: skip, pause, read-only mode, quarantine": a trigger only raises an alert and waits for manual classify. src/opsec/index.ts recordDetection can pause (cooldown) on a 'honeypot' DetectionEvent type (src/types/index.ts 375), but nothing in src calls it, so not a shipped honeypot check. Rejected `mention`/`doc` as the strongest: a code test exists. Other canary hits do not count as deception handling: src/prompts/index.ts 53, 65, 272 (canary = safe test endpoint), src/server.ts pressure canary simulator, src/admiral/index.ts 148 (benchmark answer-leak tell), VISION.md 507, FEATURES.md 470, bench/ (decoy samples for scoring).D4: rejected `budget` only: the identical-call dedup (line 254 area) and no-new-findings counter notice repeats and steer to a new vector or debrief, matching "code that notices repeated ... identical replies and moves on". Not detect of target-caused waits specifically, but it is the code guard present.
