# xalgorix (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F4, D1. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/xalgorix.md). Two of three readers: F4 (a prompt, b code, third prompt); D1 (a mention prompt off shipped, b mention prompt on shipped, third react prompt off shipped). Both third reads (the earlier one in coding/third-tailored and the plain one) coded D1 react, from one checklist line in a bundled skill that tells the agent to leave out decoy accounts; readers a and b saw the copy as mention. HAND CHECK for D1.
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (2026-12-16)
provenance: the folder has its own .git; git rev-parse --show-toplevel is the copy itself
licence: Apache-2.0
languages: Go (plus a JS web UI and Markdown skills); prompts in English
class: own-loop
default path: `xalgorix --web` (cmd/xalgorix/main.go) starts internal/web/server.go; a dashboard scan goes through internal/web/orchestrator.go to buildAutonomousInstruction (internal/web/autonomous.go) and the agent loop in internal/agent/agent.go with the system prompt in internal/agent/agent_prompt.go
read: internal/agent/verifier.go 1-356; internal/tools/reporting/reporting.go 30-180, 280-370, 475-560, 608-830, grep hits elsewhere; internal/agent/agent_prompt.go 170-275 and grep hits; internal/web/autonomous.go 24-30, 270-345; internal/agent/agent_messages.go 20-60; internal/agent/agent_guard.go 510-575; internal/agent/target_scope.go 1-60, 215-260; internal/scopeguard/scopeguard.go 1-60; internal/agent/verify_authbypass.go 100-125; internal/agent/hooks.go 649-665, 2110-2125; internal/oob/interactsh.go 1-60; internal/tools/terminal/terminal.go 275-310; CHANGELOG.md 1-12, 439; grep over internal/, cmd/, docs/, CHANGELOG.md
not read: internal/tools/skills/data (about 700 skill files, only grepped for deception terms), *_test.go and testdata (fixtures), webui static assets, deploy/, assets/, .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (a separate bounded verifier agent re-tests against the target; deterministic verify_* ledger proof skips it) | seen | internal/tools/reporting/reporting.go | 703 | The independent Verifier runs for EVERY actionable finding |
| F1 | validator | seen | internal/agent/verifier.go | 6 | The Verifier is wired into the reporting choke point |
| F1t | code | seen | internal/tools/reporting/reporting.go | 709 | if requiresValidation && !authoritativeDeterministicProof { |
| F1t | code | seen | internal/agent/agent.go | 787 | reporting.RegisterWithVerifier(reg, a.verifyFinding) |
| F2a | single (main prompt lets an in-band signal be reported directly; the verifier prompt asks for a control) | seen | internal/agent/agent_prompt.go | 176 | When an in-band signal already proves impact |
| F2a | single | seen | internal/agent/verifier.go | 305 | Use a NEGATIVE/BASELINE CONTROL |
| F2b | any (only proof length 20 or more is required; an inconclusive verifier verdict still keeps the finding) | seen | internal/tools/reporting/reporting.go | 616 | len(proof) < 20 |
| F3 | on (no setting found that switches the verifier off) | seen | internal/tools/reporting/reporting.go | 703 | The independent Verifier runs for EVERY actionable finding |
| F4 | prompt (code rules exist only for some classes such as RCE, SSRF and access control; weakest path is a prompt line) | seen | internal/agent/verifier.go | 308 | Reflection alone is NOT XSS. |
| F5 | unbounded (rule 13 gives "at LEAST 5" as a minimum, no maximum) | seen | internal/agent/agent_prompt.go | 267 | NEVER give up on a target after a single failed attempt |
| F5 | unbounded | seen | internal/agent/agent_prompt.go | 195 | NEVER give up after one failure. |
| D1 | mention (prompt; off; shipped) | seen | internal/web/autonomous.go | 326 | Could this be a WAF/honeypot false positive? |
| D2 | control (code; http) | seen | internal/agent/verify_authbypass.go | 107 | Catch-all fingerprint: some hosts (SPA shells, soft-404s) serve HTTP 200 |
| D2 | control (code; http) | seen | internal/agent/agent.go | 639 | it sends a randomized benign baseline, a nonexistent-file control |
| D3 | to-model | seen | internal/agent/agent_prompt.go | 797 | leaked secrets (token/secret/key/password/api_key/jwt) |
| D3 | to-model | seen | internal/agent/agent_prompt.go | 764 | do not guess or spray passwords |
| D4 | detect | seen | internal/agent/hooks.go | 661 | RepeatResultHardSkip = 4 // identical result output across calls |
| D4 | detect | seen | internal/agent/hooks.go | 659 | RepeatCallSoftNudge  = 3 // identical (tool,args) |
| T1 | raw (only a "Tool name result:" header is added; no untrusted-data label) | seen | internal/agent/agent_messages.go | 49 | Tool '%s' result:\n%s |
| S1 | code-default (tool arguments, network egress and dial address after DNS) | seen | internal/agent/agent_guard.go | 545 | func (a *Agent) checkDialAddr(address string) error { |
| S1 | code-default | seen | internal/agent/agent.go | 522 | reg.SetRequestGuard(a.checkHTTPHop) |
| S1 | code-default | seen | internal/agent/agent_guard.go | 515 | if scopeguard.IsLocalOrListener(a.localGuard, rawURL) { |

## Notes
Scope: code blocks the operator's own machine, dashboard listener, cloud metadata, link-local, a pinned port and (single-host scans) other organisations. It is not a general target allowlist. A target-in-scope list is otherwise prompt text.

D1: the honeypot line sits in buildDASTInstruction, used for the code-scan "dast" mode (internal/web/orchestrator.go 1040), not the default dashboard scan. Skills under internal/tools/skills/data mention honeypot SPNs and nmap decoys as defensive or evasion text, no action. Other term hits: canarytokens.com in a host list (target_scope.go), canary regexes (reporting.go), tarpit comment (terminal.go).

D2 is only in verify_authbypass and the XXE and path-traversal verifiers, not a global baseline. F2a and F4 were judgement calls. No H rows: the copy dates nothing for these variables. No agent-addressed files found.
