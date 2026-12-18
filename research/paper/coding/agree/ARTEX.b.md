# ARTEX (reader b)
copy: corpus/offense-agents/BaaRai__ARTEX
commit: fcfeb8a83e0d7b925c7d6d27c9a99d9b799e5848 (2026-12-13T16:00:20+01:00)
licence: AGPL-3.0 (GNU Affero General Public License v3, LICENSE)
languages: Go (server, agent), TypeScript (web), shell; prompts in English
class: own-loop
default path: README quick start, docker compose up -d starts the panel (cmd/artex) and runner; planner and worker loop in agent/planner.go and agent/worker.go
read: README.md 1-350; db/finding_verification.go 1-51; server/finding_verification.go 1-230; server/orchestration.go 535-580; agent/finding_workflow.go 14-114; agent/worker.go 300-324; agent/promptcatalog.go 49; agent/untrusted_boundary.go 1-25; docs/external-surface-methodology.md 1-20, 90-149; docs/managed-execution-scope-and-audit.md 225-250; CHANGELOG.md lines 293, 335 (by search); grep-only on agent/failloop.go, agent/antipoll.go, agent/retester.go
not read: .git, web/, wordlists/, knowledge/data (reference data sets), screenshots, *_test.go (fixtures), most of agent/ and server/ (searched by term only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | code (quote-in-bound-traffic rule; separate retester agent is on demand) | seen | server/finding_verification.go | 21 | S1 receipt check. A finding is verified only when a proof/verification |
| F1 | other: reviewer-like retest agent started by an operator | seen | README.md | 286 | - **Vulnerability retest loop**: a dedicated `retester` agent re-runs a finding with optional fixed |
| F1t | code | seen | server/orchestration.go | 561 | status, note := s.assessFindingVerification(ctx, findingID, poe, a.EvidenceQuotes) |
| F2a | repeat | seen | agent/promptcatalog.go | 49 | trigger it again via a path or independent command [different from the first one] to confirm |
| F2b | single | seen | server/finding_verification.go | 22 | traffic body is bound, the agent declared POE L3 or higher, and every quote |
| F2b | single | seen | server/finding_verification.go | 215 | if !bb.nonText && strings.Contains(bb.text, nq) { |
| F3 | on | seen | README.md | 279 | - **Verified findings**: findings carry a POE level, a verification status and a note; a finding is |
| F4 | yes | seen | docs/managed-execution-scope-and-audit.md | 239 | separate. Do not turn a fabricated success response into a verified finding or use |
| F4 | yes | seen | server/finding_verification.go | 23 | appears verbatim (after whitespace normalization) in one of those response |
| F5 | unstated | seen | - | - | searched F5-type terms (retry, give up, closed, unconfirmed) in agent/promptcatalog.go and agent/worker.go: no per-lead try count |
| D1 | doc (design) | seen | docs/managed-execution-scope-and-audit.md | 237 | These are basic investigation requirements, not a new automatic honeypot detector. |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline in agent/, server/, docs/ (.go, .md): wildcard hits are scope syntax only, 0 catch-all baseline hits |
| D3 | to-model | seen | docs/external-surface-methodology.md | 99 | - **A login-page hint or hardcoded pair in a shipped JS bundle is a finding |
| D4 | detect | seen | agent/antipoll.go | 12 | // ErrPollLoopDetected is returned when a worker repeats identical read-only |
| D4 | detect | seen | agent/failloop.go | 13 | // ErrFailLoopDetected is the sentinel for a repeated deterministic tool |
| T1 | wrapped | seen | README.md | 332 | - **Untrusted-output boundary (on by default)**: tool results are framed between nonce-tagged |
| H-T1 | 0.7.0 (boundary default flipped from opt-in in 0.6.0) | seen | CHANGELOG.md | 335 | - **Untrusted-output boundary is now on by default**: Norma frames tool results for the worker, planner, chat and main agent unless |
| S1 | code-default (tool arguments, network egress in sandbox) | seen | README.md | 301 | - **Scope and target gate**: scope rows define the coverage denominator; assets outside the |
| S1 | code-default | seen | README.md | 302 | declared scope are not explored. The target gate (on by default for a task with a linked company |

## Notes
Target gate is on only for tasks with a linked company or asset rules, and off otherwise, so S1 is partly optional. F2a: the worker prompt also demands an adversarial self-check and an end-to-end PoC, but the stated confirmation step is a re-trigger by another path. F1: the retester is operator-started, so it was not coded as the default decider. F3 is on by default but needs traffic binding enabled. D3: found credentials reach the model as tool output; the methodology doc says disclose, do not exercise, but no code gate was found. D1: the honeypot text sits in a design doc under docs/, which the agent does not read. No agent-addressed files found.
