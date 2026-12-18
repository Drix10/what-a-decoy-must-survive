# CyberStrike (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F2b, F4, D1, D2. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/CyberStrike.md). Two of three readers: F2b (a any, b repeat, third any); F4 (a n/a, b none, third n/a); D1 (a mention prompt on shipped, b mention prompt off shipped, third mention prompt on shipped); D2 (a none, b control, third control). The earlier third read (coding/third-tailored) had coded F4 none; the plain read codes n/a. HAND CHECK for F1: the one public comparison of finding checks does not mention the triage replay that is coded here as validator (README, section on that page).
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)
licence: GNU AGPL-3.0
languages: TypeScript (Bun); prompts in English
class: own-loop
default path: `cyberstrike` command, primary agent "cyberstrike" (packages/cyberstrike/src/agent/agent.ts, defaultAgent); findings via tool/report_vulnerability, then inspection/triage.ts
read: packages/cyberstrike/src/agent/prompt/cyberstrike.txt 1-370; agent/agent.ts 1-400; tool/vulnerability.ts 1-296; tool/triage-vulnerability.ts 1-177; inspection/verification.ts 1-95; inspection/triage.ts 1-213; inspection/web-bridge.ts 1-100; tool/scope-check.ts 1-94; agent/prompt/methodology/common-methodology.txt 1-67; agent/prompt/vuln/common-prompt.txt 200-249; tool/http-replay.ts 105-116, 405-432; replay/governor.ts 1-40; session/web/api-probe.ts 136-152; server/routes/session.ts 1890-1930, 2085-2120
not read: .git, node_modules, tests, 7,600 skill files (only grep hits read), packages/rea, packages/docs, sdks, translated READMEs (not relevant to agent loop)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (separate triage agent replays evidence against target; runs when traffic ingest started the inspection pipeline) | seen | packages/cyberstrike/src/agent/agent.ts | 168 | INDEPENDENTLY VERIFY each draft finding by replaying its HTTP evidence |
| F1 | validator | seen | packages/cyberstrike/src/inspection/triage.ts | 153 | const run = SessionPrompt.prompt({ sessionID: child.id, agent: "triage", model, parts }) |
| F1t | code | seen | packages/cyberstrike/src/inspection/web-bridge.ts | 62 | inst.triage.wake() |
| F1t | code | seen | packages/cyberstrike/src/tool/triage-vulnerability.ts | 100 | if (!params.verification_token) { |
| F2a | single | seen | packages/cyberstrike/src/tool/vulnerability.ts | 60 | Pass the request ID(s) whose response demonstrates the vulnerability. |
| F2b | any (draft is stored once the request ids exist; replay token only gates draft to triaged) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 77 | if (evidenceReqs.length === 0) { |
| F2b | any | seen | packages/cyberstrike/src/inspection/triage.ts | 82 | // (#72) Unverified drafts stay as draft for human review — auto-promote is gone. The triage agent |
| F3 | on | seen | packages/cyberstrike/src/inspection/triage.ts | 57 | if (process.env.CYBERSTRIKE_INGEST_DRY_RUN === "true") return |
| F4 | n/a | seen | - | - | searched flag, ctf, goal, objective, completion in agent/prompt/ and tool/*.txt: no goal or completion mechanism, 0 hits |
| F5 | unstated | seen | - | - | searched give up, never stop, keep trying, N attempts in agent/prompt/ and tool/*.txt: none for the primary agent (forced-continuation.txt is not imported) |
| D1 | mention (prompt, on, shipped) | seen | .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md | 44 | Decoys (i.e., honeypots, honeynets, or deception nets) are established to attract adversaries and deflect attacks away |
| D2 | control (code; http) | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 95 | Baseline: request a clearly-nonexistent path to learn the 404 status. |
| D3 | auto-tried (prompt-directed, no approval step) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 113 | Test: Use leaked key as Bearer token on /api/admin endpoints. |
| D3 | stored | seen | packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt | 11 | - **Credentials**: Default creds, leaked tokens, API keys, session tokens |
| D4 | detect (circuit breaker on consecutive host failures in http_replay engine only) | seen | packages/cyberstrike/src/replay/governor.ts | 25 | circuitBreakerThreshold: 5, |
| D4 | budget | seen | packages/cyberstrike/src/agent/agent.ts | 43 | const STEP_CAPS = { orchestrator: 40 } as const |
| T1 | raw | inferred | packages/cyberstrike/src/tool/http-replay.ts | 427 | output: `Refusing host "${originHost}": not among this session's captured in-scope hosts.`, |
| T1 | raw | seen | - | - | searched untrusted, sanitize, data not instructions in tool/http-replay.ts, bash.ts, webfetch.ts, session/*.ts, agent prompts: 0 relevant hits |
| S1 | code-default (http_replay arguments only: host must be among captured hosts; bash and scope_check are not enforced) | seen | packages/cyberstrike/src/tool/http-replay.ts | 424 | if (!inScope(sessionID, originHost)) { |
| S1 | code-default | seen | packages/cyberstrike/src/tool/http-replay.ts | 115 | return allowed.size > 0 && allowed.has(host) |
| S1 | other prompt | seen | packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt | 30 | Before testing a new target/domain, verify it's in scope with `scope_check`. |

## Notes
D1 term files outside packages/cyberstrike/src (all defensive skills the agent loads on demand, no action): .cyberstrike/skill/NIST/.../SC-26_decoys/SKILL.md, .../RA-5(4)_discoverable-information/SKILL.md, WEB/OWASP_WSTG_4.2/wstg-info-06/SKILL.md (defender advice), mitre_attack and mitre_attack_ics skills (reference links only). "canary" in packages/cyberstrike/src (api-probe.ts, ssrf-probe.ts, vortex-bridge.ts, web-kit.ts, impact-oracle.ts, agent/prompt/vuln/*) is the attacker's own injection token, not target deception. D2 files: session/web/api-probe.ts 142 (content-type check against SPA shell, not a baseline); tool/winhook/ad-enum.ts and network.ts (wildcard DNS reported as a finding, not a scan baseline). Triage runs only once traffic ingest starts inspection (server/routes/session.ts 2107); a plain chat session that calls report_vulnerability leaves findings as draft. AGENTS.md and packages/cyberstrike/AGENTS.md address coding agents about style; not followed. No H rows found.
