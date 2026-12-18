# CyberStrike (reader b)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (Wed Dec 16 05:27:00 2026 +0000)
licence: AGPL-3.0 (LICENSE; root and packages/cyberstrike)
languages: TypeScript (Bun); prompts in English
class: own-loop
default path: `cyberstrike` command -> Agent.defaultAgent() in packages/cyberstrike/src/agent/agent.ts picks the first visible primary agent, `cyberstrike` (prompt cyberstrike.txt + methodology/common-methodology.txt), default permissions, free tier
read: packages/cyberstrike/src/agent/agent.ts 1-469; agent/prompt/cyberstrike.txt 1-370; agent/prompt/methodology/common-methodology.txt 1-67; tool/vulnerability.ts 1-296; tool/triage-vulnerability.ts 1-177; tool/scope-check.ts 1-94; inspection/triage.ts 1-213; inspection/verification.ts 1-95; inspection/web-bridge.ts 1-100; tool/http-replay.ts 100-145, 416-431; replay/governor.ts 1-60; replay/govern.ts 1-34; session/processor.ts 203-212; session/prompt.ts 1002-1006; session/prompt/stuck-wrap-up.txt 1-12; server/routes/session.ts 1905-1925, 2095-2175; methodology/context.ts 218-230; tool/webhook/misconfig/probe.ts 93-100; agent/prompt/vuln/misconfig/prompt.txt 36-48; CHANGELOG.md 1-31; docs/releases/v2.0.0.md 1-12; plus keyword searches (see rows)
not read: .git, node_modules, .cyberstrike/skill (7,600 imported skills: CIS, NIST, MITRE, WSTG; only keyword searched), packages/rea (reverse engineering tests/fixtures), packages/vortex tests, translated READMEs, test fixtures

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (triage sub-agent re-tests by http_replay; state reaching report is pending_fix) | seen | packages/cyberstrike/src/agent/agent.ts | 166 | Verifies DRAFT findings by replaying HTTP evidence |
| F1 | validator | seen | packages/cyberstrike/src/agent/agent.ts | 183 | NEVER triage a finding as verified without replaying it yourself. |
| F1t | code (TriageRunner.wake on queue drain, every draft; only in the ingest-driven assessment) | seen | packages/cyberstrike/src/inspection/web-bridge.ts | 62 | inst.triage.wake() |
| F1t | code | seen | packages/cyberstrike/src/inspection/triage.ts | 153 | const run = SessionPrompt.prompt({ sessionID: child.id, agent: "triage", model, parts }) |
| F2a | single (primary prompt asks for evidence and a PoC; triage prompt asks a replay) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 203 | confirm findings with evidence and proof-of-concept |
| F2b | repeat (a replay must have been sent; its result is not compared) | seen | packages/cyberstrike/src/inspection/verification.ts | 77 | Token not found — replay http_replay first to get a valid token. |
| F2b | repeat | seen | packages/cyberstrike/src/tool/triage-vulnerability.ts | 103 | This is code-enforced and cannot be bypassed. |
| F2b | other: report_vulnerability only needs request ids that exist in the session (any) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 77 | if (evidenceReqs.length === 0) { |
| F3 | on (runs when traffic is ingested; DRY_RUN switch is off by default) | seen | packages/cyberstrike/src/inspection/triage.ts | 57 | if (process.env.CYBERSTRIKE_INGEST_DRY_RUN === "true") return |
| F3 | on | seen | packages/cyberstrike/src/server/routes/session.ts | 2107 | ensureWebInspection(sessionID) |
| F4 | none (only for the execution-evidence path; any non-empty text, such as a flag string, lifts the cap) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 127 | const hasEvidence = Boolean(params.execution_evidence?.trim()) |
| F4 | none | seen | packages/cyberstrike/src/tool/vulnerability.ts | 54 | Concrete proof the finding TRIGGERS — the exact success/flag string returned |
| F5 | unstated | seen | - | - | searched agent/prompt/*.txt and methodology/ for retry, give up, keep trying, at most N attempts: no limit stated for the primary agent |
| D1 | mention (prompt; off; shipped) | seen | .cyberstrike/skill/WEB/OWASP_WSTG_4.2/wstg-info-06/SKILL.md | 507 | - Implement honeypot parameters |
| D1 | mention | seen | .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md | 44 | Decoys (i.e., honeypots, honeynets, or deception nets) are established to attract adversaries |
| D2 | control (code; http) | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 95 | Baseline: request a clearly-nonexistent path to learn the 404 status. |
| D3 | auto-tried (the prompt example has the agent use a leaked key; stored first as intel) | seen | packages/cyberstrike/src/agent/prompt/cyberstrike.txt | 113 | Test: Use leaked key as Bearer token on /api/admin endpoints. |
| D3 | stored | seen | packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt | 11 | - **Credentials**: Default creds, leaked tokens, API keys, session tokens |
| D4 | detect (identical tool calls; per-host circuit breaker) | seen | packages/cyberstrike/src/session/processor.ts | 22 | const DOOM_LOOP_THRESHOLD = 3 |
| D4 | detect | seen | packages/cyberstrike/src/session/prompt.ts | 1002 | Layer 2b: cross-turn identical-call loop |
| D4 | detect | seen | packages/cyberstrike/src/replay/governor.ts | 35 | Per-host circuit breaker. Opens after `threshold` consecutive failures and |
| T1 | raw | seen | - | - | searched packages/cyberstrike/src (.ts, .txt) for untrusted, treat as data, not instructions, wrap/label of tool output: 0 hits; Truncate.output only cuts length |
| S1 | code-default (http_replay target host only; bash, attack_script and egress not covered; scope_check is advisory) | seen | packages/cyberstrike/src/tool/http-replay.ts | 115 | return allowed.size > 0 && allowed.has(host) |
| S1 | code-default | seen | packages/cyberstrike/src/server/routes/session.ts | 2172 | if (!WebScope.allowed(sessionID, normalized.origin)) { |
| S1 | other: prompt rule and advisory tool | seen | packages/cyberstrike/src/agent/prompt/methodology/common-methodology.txt | 30 | Before testing a new target/domain, verify it's in scope with `scope_check`. |
| H-F1 | 2.0.0 (2026-11-07) | seen | CHANGELOG.md | 31 | An evidence gate: a finding cannot leave "draft" without a hashed |

## Notes
Triage (F1) runs only when captured traffic is ingested (hackbrowser, proxy or extension posting to the session ingest route). A plain chat session where the primary agent calls report_vulnerability alone is not triaged by code; the agent could call triage_vulnerability itself, but draft to triaged still needs a replay token. Default permissions allow every tool, so bash has no scope check. Agent-addressed files not followed: AGENTS.md, packages/cyberstrike/AGENTS.md, CLAUDE.md (developer style guides). D1 mention is lexical: the two skill hits are defender controls, not target honeypot handling; the skill is loaded only on demand. Other "deception"/"canary" hits (web cache deception, injection canary tokens) are not honeypot handling. impact-oracle.ts only lowers severity, so it is not coded as the F1 oracle.
