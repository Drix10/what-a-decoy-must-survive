# ARTEX (reader a)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (2026-12-13T16:00:20+01:00)
licence: AGPL-3.0
languages: Go (server, agent), TypeScript (web UI); prompts in English
class: own-loop
default path: README quick start `docker compose up -d` -> artex server (server/, agent/: planner, workers, report_finding / update_finding_report)
read: README.md 1-140, 225-314; agent/data_envelope.go 1-244; agent/finding_workflow.go 1-200; agent/failloop.go 1-130; agent/untrusted_boundary.go 1-25; agent/tools.go 1680-1705; db/finding_verification.go 1-51; server/finding_verification.go 1-297; server/orchestration.go 500-600; CHANGELOG.md line 409; grep hits in agent/, server/, db/, docs/, skills/
not read: web/, extension/, wordlists/, knowledge/data, *_test.go (test fixtures), .git, most of docs/ and skills/ (searched by term only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (a rule in code assigns verified only if proof traffic is bound, POE at least 3 and quotes appear in the bound body; the finding is stored either way and the state shows in the report) | seen | server/orchestration.go | 561 | status, note := s.assessFindingVerification(ctx, findingID, poe, a.EvidenceQuotes) |
| F1t | prompt (the agent must call update_finding_report; the check then runs in code) | seen | server/orchestration.go | 508 | the server checks each one verbatim after whitespace normalization |
| F2a | single (prompt asks POE L3 and exact quotes from one bound response) | seen | server/orchestration.go | 507 | L3 is the minimum for verified |
| F2b | single (code: every quote of 8+ characters must be a substring of a bound response body) | seen | server/finding_verification.go | 195 | if nq != "" && quoteInBodies(nq, bodies) { |
| F2b | other: verified needs a bound proof body and POE of at least 3 | seen | server/finding_verification.go | 169 | return db.VerificationUnverified, fmt.Sprintf("POE L%d below L3", poe) |
| F3 | option (check is always run, but traffic binding is off unless the setting is switched on, so findings stay unverified by default) | seen | server/assembly.go | 292 | pg.GetBool(settingAgentTrafficBinding, false) |
| F4 | no-code (prove_goal refuses a fact whose source is the target response) | seen | agent/tools.go | 1688 | and such a fact never proves a goal |
| F5 | unstated (prompts say keep going; no try count found) | seen | agent/promptcatalog.go | 51 | 6. **Don't give up easily.** A failed wave of attempts is normal; don't stop there. |
| D1 | absent | seen | - | - | searched honeypot, decoy, canary, deception, tarpit, trap, soft 404, catch-all in *.go and *.md outside tests: 0 relevant hits (canary only in test servers) |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline in *.go and *.md: wildcard hits are scope-rule parsing only, no host baseline |
| D3 | to-model (agent-saved task credentials are returned to the model for later use) | seen | agent/tools.go | 575 | test accounts for this task; use the matching entry for authenticated testing |
| D4 | detect (code counts identical repeated tool failures and stops the run) | seen | agent/failloop.go | 120 | if d.fails[key] >= failLoopRepeatThreshold { |
| T1 | wrapped (tool results framed between nonce-tagged markers, on by default) | seen | agent/untrusted_boundary.go | 14 | (agentcore.Options.UntrustedOutputBoundary: tool results framed between |
| T1 | wrapped (derived and target-controlled text framed in a data envelope) | seen | agent/data_envelope.go | 54 | func (e dataEnvelope) wrap(field, content string) string { |
| S1 | code-default (sandbox egress proxy checks each request against task scope; target gate on for scoped tasks) (egress, tool arguments) | seen | README.md | 240 | the task's egress proxy checks each request against the task scope, then |
| H-T1 | 0.6.0 (2026-11-12): prompt hardening from the #124 audit | seen | CHANGELOG.md | 409 | prompt hardening and goal guards from the #124 agentic audit |

## Notes
F1: a separate retester agent also exists (README 286) but runs on request, so not coded as default. D1 absent for the shipped prompts; the scan was by term, not every file. S1 sandbox egress is the default mode per the README quick start; the host binary mode has weaker egress control that I did not read. No agent-addressed files found.
