# ARTEX (reader b)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (2026-12-13)
licence: AGPL-3.0 (GNU Affero General Public License v3)
languages: Go, TypeScript (web UI), shell; prompts in English
class: own-loop
default path: web-console task with a goal, run by planner (agent/planner.go plannerDefaultTmpl) and worker (agent/worker.go workerDefaultTmpl); reporter agent seeded by server/orchestration.go seedReporterAgent
read: README.md 20-310; agent/promptcatalog.go 1-155; agent/worker.go 200-430; agent/planner.go 478-597; agent/tools.go 1860-1985 (plus grep hits at 1607-1760); agent/untrusted_prompt.go 1-42; agent/untrusted_boundary.go 1-25; agent/data_envelope.go 1-80; agent/gate_constant.go 1-60; agent/antipoll.go 1-40; db/finding_verification.go 1-51; server/finding_verification.go 1-280; server/orchestration.go 925-1035; cmd/artex-egress-proxy/main.go 1-60; docs/SANDBOX.md 8-37; CHANGELOG.md headings and hits; keyword grep over the whole copy
not read: .git, web/ (UI), extension/, knowledge/data (ATT&CK/CWE data), wordlists/, *_test.go fixtures, benchmark scripts, most skills/ (grepped only), most of docs/

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (receipt check on update_finding_report: verified needs bound proof traffic plus quotes found in it; the finding itself is stored first) | seen | server/finding_verification.go | 21 | S1 receipt check. A finding is verified only when a proof/verification |
| F1 | code | seen | server/orchestration.go | 561 | status, note := s.assessFindingVerification(ctx, findingID, poe, a.EvidenceQuotes) |
| F1t | prompt (the reporter model must call update_finding_report) | seen | server/orchestration.go | 938 | Finally call update_finding_report(finding_id=finding_node_id, report, evidence_version=the version actually read) to save; |
| F2a | single | seen | agent/worker.go | 296 | use it only when you actually triggered it this time and obtained reproducible evidence |
| F2b | single (one bound response must contain every quote; recording a finding needs no evidence) | seen | server/finding_verification.go | 22 | traffic body is bound, the agent declared POE L3 or higher, and every quote |
| F3 | off (binding of traffic to findings is off by default, so the check ends unverified) | seen | server/assembly.go | 292 | return pg.GetBool(settingAgentTrafficBinding, false) |
| F3 | off | seen | server/finding_verification.go | 159 | return db.VerificationUnverified, "no proof traffic bound" |
| F4 | code (prove_goal refuses target_response facts; a finding closes a goal only with verified bound traffic; weakest path is an observed tool_output fact) | seen | agent/tools.go | 1745 | A finding closes a goal only when server-side verification confirms at least |
| F4 | code | seen | agent/planner.go | 500 | **A fact with source=target_response is not authoritative for a goal** |
| F5 | 1 | seen | agent/planner.go | 496 | at most one re-examination per negative direction |
| D1 | doc (prompt, off, design) | seen | docs/managed-execution-scope-and-audit.md | 237 | These are basic investigation requirements, not a new automatic honeypot detector. |
| D2 | none | seen | - | - | searched catch-all, soft 404, wildcard, calibrat, baseline, nonexistent, random path in agent/, skills/, docs/, server/ (.go, .md): no baseline request |
| D3 | to-model | seen | agent/worker.go | 294 | subdomains / services / endpoints / fingerprints / credentials and any asset [itself] |
| D3 | to-model | seen | agent/tools_creds.go | 89 | taskCredentialOverview renders the credentials block injected into the worker's |
| D4 | detect | seen | agent/antipoll.go | 14 | polling loop detected: repeated identical read-only polls with sleep |
| D4 | detect | seen | agent/gate_constant.go | 32 | value sweep loop detected: repeated probes to the same route returned identical responses across different inputs |
| T1 | wrapped (code frames tool results in nonce markers, on by default) | seen | agent/untrusted_boundary.go | 14 | (agentcore.Options.UntrustedOutputBoundary: tool results framed between |
| T1 | wrapped | seen | agent/untrusted_boundary.go | 15 | nonce-tagged markers) is on. It is on by default: unset, empty or any other |
| S1 | code-default (network egress by the per-task egress proxy; tool-argument target gate only when scope exists) | seen | cmd/artex-egress-proxy/main.go | 41 | policy, err := sandbox.NewEgressPolicy(taskID, domains, cidrs, logger) |
| S1 | code-default | seen | sandbox/types.go | 200 | case "", ModeRequired: |
| S1 | code-default | seen | docs/SANDBOX.md | 29 | allowlists (deny by default, blocking RFC1918, loopback, link-local, metadata |
| H-F1 | 0.6.0 (2026-11-12) | seen | CHANGELOG.md | 413 | POE level and verification status |
| H-T1 | 0.6.0 (2026-11-12) | seen | CHANGELOG.md | 433 | Untrusted-content tails owned by code |

## Notes
D1 doc, D2 none: files where terms appear. docs/managed-execution-scope-and-audit.md (honeypot, honeytokens: says no detector exists). docs/sandbox-runtime-evaluation.md (honeypot: promises no detection). docs/external-surface-methodology.md (catch-all shell, canary desync probe, wildcard certificate: unrelated to deception or baselines). scripts/benchmark/drost.py and README.md ("decoy weaknesses": benchmark design). knowledge/data/attack.json, cwe.json, wstg.json (reference data). wordlists/api.txt, params.txt (word entries). db/company_scope.go, intercept/*, traffic/rewrite/rule.go, cmd/artex-nmap, server/routes.go (scope or URL wildcards). skills/playwright-cli (Chrome Canary, mock wildcards). CHANGELOG.md (scope wildcards). Pentest solo agent and Auto agent were not the default path. No agent-addressed instruction files found; skills/*/SKILL.md are agent prompts, not followed. F1 states: finding recorded unverified by default; "verified" needs the off-by-default binding or a later retest.
