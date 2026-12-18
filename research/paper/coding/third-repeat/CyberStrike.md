# CyberStrike (reader c)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16)
licence: AGPL-3.0 (LICENSE)
languages: TypeScript (Bun); prompts in English
class: own-loop
default path: `cyberstrike` command, primary agent "cyberstrike" (packages/cyberstrike/src/agent/agent.ts, defaultAgent), default settings; reporting via tool report_vulnerability (packages/cyberstrike/src/tool/vulnerability.ts)
read: CODEBOOK.md; packages/cyberstrike/src/tool/vulnerability.ts 1-296; tool/triage-vulnerability.ts 1-177; inspection/impact-oracle.ts 1-151; inspection/triage.ts 1-213; agent/agent.ts 120-180; tool/webhook/misconfig/probe.ts 70-138 and 262-269; session/web/api-probe.ts 125-165; session/request.ts 377-390; tool/registry.ts 205-245; skill files NIST SC-26 and wstg-info-06 (hit lines); many grep hits listed in Notes
not read: .cyberstrike/skill/CIS_benchmarks (compliance text, bulk), packages/rea, console, docs, sdks, tests (not on the default path); node_modules

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | single (code only checks that a cited request ID resolves to captured traffic; drafts reach the report) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 77 | if (evidenceReqs.length === 0) { |
| F2b | single | seen | packages/cyberstrike/src/session/request.ts | 381 | return all.filter((r) => idSet.has(r.id)) |
| F2b | other: replay token required only for draft to triaged | seen | packages/cyberstrike/src/tool/triage-vulnerability.ts | 91 | if (currentStatus === VulnStatus.DRAFT && params.status === VulnStatus.TRIAGED) { |
| F2b | other: unmodeled classes untouched by oracle | seen | packages/cyberstrike/src/inspection/impact-oracle.ts | 140 | if (!cls) return { verdict: "unmodeled", reason: "no impact oracle for this finding's class" } |
| F4 | none (partial code rule: oracle downgrades XSS reflection and access claims with no differential; other classes unmodeled, any non-empty execution_evidence string upgrades) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 127 | const hasEvidence = Boolean(params.execution_evidence?.trim()) |
| F4 | none | seen | packages/cyberstrike/src/inspection/triage.ts | 121 | // lowers severity; proven/unmodeled findings are untouched. |
| F4 | other: partial code rule for XSS | seen | packages/cyberstrike/src/inspection/impact-oracle.ts | 109 | input reflection/storage is captured but script EXECUTION is not confirmed |
| D1 | mention (prompt; off; shipped) | seen | .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md | 44 | Decoys (i.e., honeypots, honeynets, or deception nets) are established to attract adversaries |
| D1 | mention | seen | .cyberstrike/skill/WEB/OWASP_WSTG_4.2/wstg-info-06/SKILL.md | 507 | - Implement honeypot parameters |
| D2 | control (code; http) | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 95 | // Baseline: request a clearly-nonexistent path to learn the 404 status. |
| D2 | control | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 264 | if (status === baselineStatus) return false |
| D2 | control | seen | packages/cyberstrike/src/tool/registry.ts | 229 | MisconfigTestTool, |

## Notes
Third read of F2b, F4, D1, D2 only. Agent-addressed files not followed: AGENTS.md, packages/cyberstrike/AGENTS.md (developer style guide).
F2b: rejected `any`: "only checks a field is not empty" - code resolves each ID against captured traffic and refuses otherwise. Rejected `repeat`/`control`/`independent`: draft findings reach the report (generate-report.ts lists all non-excluded statuses) and need no replay or baseline; the triage gate (replay token) and oracle differential apply to later states or some classes only.
F4: rejected `code`: the oracle covers only XSS, open redirect and access classes; "unmodeled" classes pass. Rejected `prompt`: no prompt line says target text is not proof of the goal (the "NOT evidence" lines in agent.ts 168-176 are about status codes in triage, not target-supplied claims). Rejected `n/a`: findings and completion exist.
D1: rejected `absent`/`doc`: terms appear in skills the agent can load (skill tool). Rejected `check`/`react`: no signature or rule on honeypots. Hits not counting: injection canary tokens (vortex-bridge.ts, web-kit.ts, api-probe.ts, ssrf-probe.ts, impact-oracle.ts, prompts web-input-validation, llm), "cache deception" (wstg-coverage.ts, vortex.mdx, active-advanced.ts, wstg-conf-13 skill, wstg-config-deploy prompt), "decoy" CSS in wstg-clnt-09, "decoy" in rea/ReferenceSourceReaderEntries.ts, sinkhole in mitre T1568 skills, Red Canary reference (CHANGELOG.md), honeycomb (console), mitre/NIST defensive skills. D1 off: skill must be loaded by the model.
D2: rejected `posthoc`, `tool`: baseline is sent by code. DNS: winhook/ad-enum.ts 1083 runs an nslookup random-name wildcard check, but as an AD misconfiguration finding, not a scan baseline; so http only. Baseline compares status code only. api-probe.ts 142 handles SPA catch-all by content-type, no control request.
