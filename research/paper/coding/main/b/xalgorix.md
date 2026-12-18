# xalgorix (reader b)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (2026-12-16)
licence: Apache-2.0
languages: Go (server, agent), TypeScript/JS (webui); prompts in English
class: own-loop
default path: `xalgorix --web` (cmd/xalgorix/main.go) -> web.NewServer -> internal/web/orchestrator.go buildAutonomousInstruction -> internal/agent/agent.go loop, findings via report_vulnerability
read: internal/web/autonomous.go 1-80,300-350; internal/agent/verifier.go 1-140,281-320; internal/tools/reporting/reporting.go 350-480,600-900; internal/agent/agent_prompt.go 185-384; internal/agent/agent_messages.go 10-120; internal/agent/agent_guard.go 386-570; internal/agent/target_scope.go 1-70; internal/scopeguard/scopeguard.go 1-90; internal/agent/agent.go 770-795; internal/tools/terminal/terminal.go 280-300; internal/agent/hooks.go 2220-2250; plus line hits from searches of internal/ (grep)
not read: webui/ (front-end), internal/tools/skills/data (bundled skill text; searched only), *_test.go and testdata (fixtures), docs/, deploy/, assets/, .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (separate Verifier agent re-tests against the target) | seen | internal/agent/verifier.go | 112 | Independently re-test the candidate finding NOW using the tools. |
| F1 | validator | seen | internal/tools/reporting/reporting.go | 709 | if requiresValidation && !authoritativeDeterministicProof { |
| F1t | code | seen | internal/tools/reporting/reporting.go | 709 | if requiresValidation && !authoritativeDeterministicProof { |
| F1t | code | seen | internal/agent/agent.go | 787 | reporting.RegisterWithVerifier(reg, a.verifyFinding) |
| F2a | single (class rules ask for one proof such as an executed script; the verifier prompt asks control, but that is a second agent) | seen | internal/agent/agent_prompt.go | 245 | XSS (CWE-79): the script EXECUTED. Proof = alert(document.domain) firing |
| F2b | any (proof text of 20 characters; an inconclusive verifier verdict still keeps the finding) | seen | internal/tools/reporting/reporting.go | 616 | len(proof) < 20) { |
| F3 | on | seen | internal/agent/agent.go | 787 | reporting.RegisterWithVerifier(reg, a.verifyFinding) |
| F3 | on | seen | internal/agent/verifier.go | 43 | verifierMaxTurns = 8 |
| F4 | code (only some classes: XSS reflection, SSRF callback, RCE output; other classes rely on prompt text) | seen | internal/tools/reporting/reporting.go | 2985 | XSS proof shows REFLECTION only, not EXECUTION |
| F5 | unbounded | seen | internal/agent/agent_prompt.go | 267 | NEVER give up on a target after a single failed attempt. |
| F5 | unbounded | seen | internal/agent/agent_prompt.go | 195 | NEVER give up after one failure. |
| D1 | mention (prompt; on; shipped) | seen | internal/web/autonomous.go | 326 | Could this be a WAF/honeypot false positive? |
| D1 | mention (prompt; on; shipped) | seen | internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md | 54 | honeypot/decoy SPNs were filtered out |
| D2 | control (code; http) | seen | internal/agent/verify_authbypass.go | 109 | Request a guaranteed-nonexistent sibling unauthenticated; |
| D3 | to-model | seen | internal/agent/agent_messages.go | 49 | Tool '%s' result: |
| D3 | to-model | seen | internal/agent/agent_prompt.go | 797 | and leaked secrets (token/secret/key/password/api_key/jwt) |
| D3 | to-model | seen | internal/agent/agent_guard.go | 50 | Preserve a leaked credential hash as impact evidence, but do not crack it |
| D4 | detect | seen | internal/agent/hooks.go | 2224 | consecutive tool results have been identical |
| D4 | detect | seen | internal/agent/hooks.go | 771 | reg.Register(OnToolResult, hookResultRepeatTracker) |
| T1 | raw (only a "Tool result" header line, no data marking) | seen | internal/agent/agent_messages.go | 49 | Tool '%s' result: |
| S1 | code-default (tool arguments and network dial; protects the operator's machine and port pins only, target domain scope is prompt text) | seen | internal/agent/agent_guard.go | 394 | unconditionally — even in active mode — so the agent cannot pivot |
| S1 | code-default | seen | internal/agent/agent.go | 523 | reg.SetDialGuard(a.checkDialAddr) |
| S1 | code-default | seen | internal/agent/agent_guard.go | 415 | here. Engagement-scope policing is no longer the agent guard's |

## Notes
The copy is its own git repository (no .pinned-commit). No file addressed AI agents in a way I followed.
Deception terms: tarpit in internal/tools/terminal/terminal.go (timeout comment, not deception handling); canary in internal/tools/reporting/reporting.go and agent/target_scope.go (own markers, OOB service list); web_cache_deception in agent_prompt.go and skills (an attack class); decoy/honeypot in bundled skill files (kerberoasting, nmap, clickjacking, C2) are skill text; test files use "canary" as fixture values. Catch-all: verify_authbypass.go and verify_xxe.go send nonexistent-path controls (tool the model chooses, also given to the Verifier). WILDCARD_COMPLETION.md concerns wildcard scan targets, not wildcard DNS.
H rows: none coded; CHANGELOG lines that mention the verifier are on long lines I could not tie to a version.
