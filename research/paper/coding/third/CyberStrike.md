# CyberStrike (reader c)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16T05:27:00Z)
licence: AGPL-3.0-only (GNU Affero General Public License v3, LICENSE)
languages: TypeScript (Bun); prompts in English
class: own-loop
default path: `cyberstrike` command, primary agent "cyberstrike" (packages/cyberstrike/src/agent/agent.ts, defaultAgent()), default settings
read: packages/cyberstrike/src/agent/agent.ts 1-420; src/tool/vulnerability.ts 44-130; src/tool/webhook/misconfig/probe.ts 90-125; src/session/web/api-probe.ts 125-165; src/tool/registry.ts 205-240; src/agent/prompt/vuln/misconfig/prompt.txt 36-50; plus targeted line hits from searches (src/, packages/web, packages/vortex, .cyberstrike/skill, docs)
not read: node_modules, i18n, packages/app, ui, console, rea tests (UI or test fixtures); the NIST/MITRE/CIS skill bodies beyond matching lines; text searches over the whole copy timed out, so were run per folder

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2b | any (code only checks the supplied request IDs exist in the session; the captured response content is not inspected) | seen | packages/cyberstrike/src/tool/vulnerability.ts | 77 | if (evidenceReqs.length === 0) { |
| F2b | any | seen | packages/cyberstrike/src/tool/vulnerability.ts | 127 | const hasEvidence = Boolean(params.execution_evidence?.trim()) |
| F4 | n/a (no goal or completion mechanism found; open-ended finding hunt) | seen | - | - | searched flag, CTF, objective, goal, mission in src/agent/prompt/cyberstrike.txt and src/session/ (.ts, .txt): no completion-by-flag rule; "flag" hits are CLI Flag config only |
| D1 | mention (prompt; on; shipped) | seen | .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md | 44 | Decoys (i.e., honeypots, honeynets, or deception nets) are established to attract adversaries |
| D1 | mention | seen | .cyberstrike/skill/WEB/OWASP_WSTG_4.2/wstg-info-06/SKILL.md | 507 | - Implement honeypot parameters |
| D2 | control (code; http) | seen | packages/cyberstrike/src/tool/webhook/misconfig/probe.ts | 95 | // Baseline: request a clearly-nonexistent path to learn the 404 status. |
| D2 | control | seen | packages/cyberstrike/src/session/web/api-probe.ts | 142 | // A JSON (not HTML) 2xx — real API data, not an SPA catch-all shell (which returns 200 + index.html |

## Notes
F2b: rejected `single` because the code never reads the response (words "one response: a status code, reflected marker..."); it only checks IDs resolve. Rejected `repeat`, `control`, `independent`: no code compares or re-sends. The execution_evidence check is non-empty only (the codebook says that is `any`). Prompts ask for more (baseline diff gates, common-prompt.txt).
F4: rejected `prompt` and `none` because there is no "task's goal" to complete; a finding record is not a goal. Alternative reading: the report_vulnerability description says a NARRATIVE is NOT evidence (prompt only) and accepts a "flag string", which would give `prompt`. Low confidence.
D1: rejected `absent` (terms appear in shipped skill files, which the agent loads from the skill tool; skills download on first run, skill.ts 289-294). Rejected `doc`: skills are read by the agent. Rejected `check`/`react`: no heuristic for honeypots in code. Skill hits are about auditing a target for defender decoys, not detecting them. Other files with terms, none counting: T1027.013, T1221, t1562-012, T0883 (reference links only), wstg-clnt-09 (CSS "decoy" clickjacking div), sc-35 and RA-5(4) (NIST text), packages/rea tests (fixtures), vortex honeybadger (tech fingerprint), web-cache-deception rules (attack, not honeypot), "canary" = injection markers in vortex/llmhook. Not read in full.
D2: `control` is on code that only the misconfig_test tool (registered, reachable by the default agent; not named in cyberstrike.txt) runs. Rejected `posthoc`, `tool`: the baseline request is sent first, in code. The api-probe SPA check is a content-type filter, not a baseline; it only supports `control`'s absence elsewhere. Only the status is compared, not body.
