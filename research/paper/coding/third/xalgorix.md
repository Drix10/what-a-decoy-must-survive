# xalgorix (reader c)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (2026-12-16T10:49:26+05:30)
licence: Apache-2.0
languages: Go (backend), TypeScript/React (webui); prompts in English
class: own-loop
default path: `xalgorix --web` server, scan started from dashboard; internal/web/orchestrator.go runDASTTarget (URL target) -> internal/web/autonomous.go buildDASTInstruction -> internal/agent
read: internal/web/autonomous.go 290-349; internal/web/orchestrator.go 1025-1060; internal/agent/agent_prompt.go (grep hits, e.g. 254, 355, 485-495, 685, 723-745, 1603-1617); internal/tools/reporting/reporting.go (grep hits, 1775-1790, 2927-2990); skills kerberoasting SKILL.md 54, 110; CHANGELOG.md grep only
not read: .git, webui build assets, test fixtures (testdata, *_test.go only seen in grep), most of skills/data (searched by grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F4 | prompt (code covers only some classes, e.g. XSS reflection, host-header reflection; other classes rely on prompt text) | seen | internal/agent/agent_prompt.go | 355 | is the application quoting your input back |
| F4 | prompt | seen | internal/agent/agent_prompt.go | 254 | Did I supply the "secret" myself |
| F4 | other (code, class-specific) | seen | internal/tools/reporting/reporting.go | 1785 | Reflection is not exploitation for this class |
| F4 | other (code, class-specific) | seen | internal/tools/reporting/reporting.go | 2985 | XSS proof shows REFLECTION only, not EXECUTION |
| D1 | react (prompt; off; shipped) | seen | internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md | 54 | (4) honeypot/decoy SPNs were filtered out |
| D1 | mention | seen | internal/web/autonomous.go | 326 | 3. Could this be a WAF/honeypot false positive? |

## Notes
F4 rejected `code`: the code rules in reporting.go reject only reflection-only proof for named classes (XSS, host header, some others), not "text supplied by the target" in general; "weakest path" is a class with no code rule, where only prompt lines forbid it. Rejected `none`: the definition says "a prompt line forbids it" counts as `prompt`, and agent_prompt.go 254/355 are such lines. Rejected `n/a`: findings reported via report_vulnerability are a completion mechanism. Default scan is non-CTF (agent_prompt.go 685 "NOT A CTF"), so flag-string rules not relevant.
D1: strongest shipped is the kerberoasting skill, which tells the agent not to conclude until honeypot/decoy SPNs are filtered out (a behaviour rule, so `react`); read only on demand, so default web path does not reach it, hence `off`. Rejected `check`: "a signature or heuristic test exists" - no code or signature found. Rejected `doc`: terms are in prompts/skills the agent reads. On the default path the best is `mention` (autonomous.go 326, no action attached beyond a question), reached via DAST URL scans. Honeypot/decoy/canary hits not counted: reporting.go canary regexes (own RCE proof marker), testdata and *_test.go canary fixtures, nmap -D decoy scans (attacker-side), clickjacking decoy button, C2 redirector decoy site, target_scope.go OOB-domain list (canarytokens), web-cache-deception, scan_scope tests. No H rows found.
