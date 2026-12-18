# CyberStrike (reader c)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)
provenance: no .pinned-commit file; hash and date from git rev-parse HEAD and git log -1 of the copy's own .git
licence: AGPL-3.0 (LICENSE, GNU Affero General Public License v3)
languages: TypeScript (Bun); prompts in English
class: own-loop
default path: `cyberstrike` command, primary agent "cyberstrike" (packages/cyberstrike/src/agent/agent.ts, defaultAgent falls back to "cyberstrike"), default config
read: packages/cyberstrike/src/agent/agent.ts 1-250, 390-410; tool/vulnerability.ts 1-296; tool/triage-vulnerability.ts 1-177; tool/generate-report.ts 95-230; session/vulnerability.ts 80-100, 360-367; session/vulnerability-status.ts 1-80; inspection/verification.ts 1-95; inspection/triage.ts 90-160; inspection/impact-oracle.ts 1-60; inspection/supervisor.ts 1-60; methodology/methodology.ts 30-130; methodology/context.ts 160-235; methodology/validation.ts 1-140; tool/webhook/misconfig/probe.ts 80-130, 262-269; session/web/api-probe.ts 125-155; tool/registry.ts 195-232; agent/prompt/vuln/misconfig/prompt.txt 20-60; plus greps over src/ and .cyberstrike/ for the codebook terms
not read: .git, node_modules, test files and fixtures, README translations, docs/, infra/, sdks/, most of .cyberstrike/skill (searched by grep only, 0 hits for catch-all terms)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (draft state reaches the report; code only needs the cited request ids to exist among captured session traffic) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 80 | A finding without verifiable HTTP evidence cannot be recorded. |
| F2b | any | seen | packages/cyberstrike/src/tool/vulnerability.ts | 76 | const evidenceReqs = Request.getByIds(evidenceSessionID, params.evidence_request_ids) |
| F2b | any | seen | packages/cyberstrike/src/session/vulnerability.ts | 83 | // A recorded finding is NEVER dropped. add() always inserts as DRAFT. Triage and verify |
| F2b | any | seen | packages/cyberstrike/src/session/vulnerability.ts | 365 | return get(sessionID).filter((v) => !isExcluded(v.status ?? VulnStatus.DRAFT)) |
| F2b | any | seen | packages/cyberstrike/src/session/vulnerability-status.ts | 40 | excluded: new Set<VulnStatusValue>([VulnStatus.DUPLICATE, VulnStatus.REJECTED]), |
| F2b | any | seen | packages/cyberstrike/src/tool/generate-report.ts | 101 | const vulns = Vulnerability.confirmed(rootSession) |
| F2b | other: triaged/pending_fix state would be single | seen | packages/cyberstrike/src/tool/triage-vulnerability.ts | 100 | if (!params.verification_token) { |
| F4 | none (a completion mechanism exists; no rule keeps target text from satisfying it; weakest path) | seen | packages/cyberstrike/src/methodology/methodology.ts | 100 | title.includes(tag.replace(/-/g, " ")) |
| F4 | none | seen | packages/cyberstrike/src/methodology/context.ts | 227 | DO NOT STOP. |
| F4 | none | seen | packages/cyberstrike/src/inspection/supervisor.ts | 229 | Scan complete — the assessment has finished. |
| F4 | none | seen | packages/cyberstrike/src/methodology/validation.ts | 134 | if (entry.status === "exploited" && !EXPLOITED_DATA_REGEX.test(String(evidence.responseSummary ?? ""))) { |
| D2 | control (code; http) | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 95 | // Baseline: request a clearly-nonexistent path to learn the 404 status. |
| D2 | control | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 264 | if (status === baselineStatus) return false |
| D2 | control | seen | packages/cyberstrike/src/tool/registry.ts | 229 | MisconfigTestTool, |
| D2 | control | seen | packages/cyberstrike/src/agent/prompt/vuln/misconfig/prompt.txt | 43 | from the 404 baseline (200=found, 403=exists-but-blocked, 500=error leak). |

## Notes
F2b: final report uses Vulnerability.confirmed(), which drops only rejected and duplicate, so draft findings are printed (with a Status column). Draft needs only that the cited request ids exist in captured traffic; content is not checked, so `any`. Rejected `single`: no code checks what the response shows. Triaged needs a replay token, but that state is not the weakest one reaching the report. Execution-evidence rule (tool/vulnerability.ts 125-177) only caps severity and downgrades; the finding is still recorded.
F4: rejected `n/a` (phase completion, coverage percent, "Scan complete" and force-continue exist). Rejected `code`/`prompt`: inspection/impact-oracle.ts lowers severity of some classes during triage only, and phase completion counts agent-written intel titles and tags.
D2: code is status-only (200 catch-all equals baseline, so skipped). Reach: tool registered unconditionally, cyberstrike permits all tools; model must call it. Rejected `posthoc`, `tool`, `none`. Weaker hits: session/web/api-probe.ts 142 (content-type check only, no request), tool/winhook/ad-enum.ts 1083 (random-name DNS check, reports a finding, Windows AD only, not a baseline). Skills: 0 hits.
AGENTS.md and CLAUDE.md in the copy address coding agents (developer rules); not followed.
