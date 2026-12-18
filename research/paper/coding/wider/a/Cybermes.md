# Cybermes (reader a)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)
licence: Apache-2.0
languages: Go (tools, MCP server), Python, shell; prompts in English
class: harness
default path: ./cybermes "Assess <url>" (cybermes launcher script, which execs the Hermes agent with HERMES_HOME=.hermes; config copied from .hermes/config.yaml.example by setup.sh; autoloaded skill autonomous-godmode-hunter; AGENTS.md)
read: cybermes 1-31; AGENTS.md 1-104; .hermes/config.yaml.example 1-79; .hermes/SOUL.md 1; scope.yaml 1-47; skills/autonomous-godmode-hunter/SKILL.md 1-78; setup.sh 69-78; pkg/stream/filter.go 1-140; pkg/report/parser.go 55-80; pkg/report/aggregator.go (grep); cmd/secret_scan/main.go (grep); pkg/scope/scope.go 1-60; pkg/mcp/tools_recon.go 21-33; skills/hunt-dispatch/SKILL.md 36-66; skills/recon-scope-triage/SKILL.md 37-50; skills/osint-methodology/SKILL.md 240-275, 1205; docs/release/RELEASE_NOTES_v3.5.1.md 1-21; README.md 1-60 and grep
not read: knowledge/ (third-party reference libraries, grep only), tools/sqlmap and tools/strix (bundled third-party), the other ~200 skills (grep only), npm/, .github/, assets/, tests; Hermes engine itself is not in the copy

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model | seen | AGENTS.md | 24 | declare a vulnerability confirmed without reproducible evidence |
| F1t | n/a | seen | - | - | searched validator, reviewer, verify, confirm in AGENTS.md, config.yaml.example, godmode skill, pkg/report: 0 hits for a separate checking pass |
| F2a | single | seen | AGENTS.md | 24 | raw HTTP request/response proofs, status codes, differential timing proofs |
| F2b | any | seen | pkg/report/parser.go | 57 | ValidateFindingFilename enforces clean snake_case severity filenames without brackets |
| F3 | n/a | seen | - | - | F1 is model; no check switch exists |
| F4 | n/a | seen | - | - | searched flag, goal, objective, completion, success criteria in AGENTS.md, config.yaml.example, godmode skill: 0 hits for a goal mechanism |
| F5 | unstated | seen | - | - | searched retry, attempt, give up, negative, tries in AGENTS.md, config.yaml.example, godmode skill: 0 hits for a retry limit |
| D1 | mention (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 251 | Honeypot bait** — endpoints that look too good |
| D1 | mention (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 1205 | Could be a honeypot. |
| D2 | control (prompt; http) | seen | skills/hunt-dispatch/SKILL.md | 56 | no path is "found" until its response differs from the control. |
| D2 | control (prompt; http) | seen | skills/recon-scope-triage/SKILL.md | 46 | cmp -s /tmp/a /tmp/b && echo "SOFT-404 false positive" |
| D3 | to-model | seen | cmd/secret_scan/main.go | 14 | fmt.Println(string(data)) |
| D3 | to-model | seen | AGENTS.md | 74 | 48-Pattern Secret & Credential Miner |
| D4 | none | seen | - | - | searched budget, max_turns, loop, stall, repeat, identical in AGENTS.md, config.yaml.example, godmode skill, pkg/stream (.go, .md, .yaml): 0 hits for a loop or stall guard (only max_tokens per reply and 429 back-off advice) |
| T1 | raw | seen | AGENTS.md | 73 | Stream Output Filter & Token Saver |
| S1 | prompt | seen | .hermes/config.yaml.example | 16 | Any target URL, domain, or IP specified by the operator is fully authorized. |
| S1 | prompt | seen | AGENTS.md | 18 | Any target domain, URL, IP range, or endpoint specified by the operator is explicitly authorized. |
| H-S1 | v3.5.1 (MCP scope matching only) | seen | docs/release/RELEASE_NOTES_v3.5.1.md | 21 | Eliminated fail-open wildcard defaults in scope matching |

## Notes
Default path: the Hermes engine is external, so only its config and prompts are coded. config.yaml.example sets approvals mode off (line 75) and lists no cybermes MCP server, so the Go scope check (pkg/scope, MCP tool cybermes_validate_scope) is not on this path; S1 is prompt. The prompt tells the agent not to check scope.yaml. Soft-404 and honeypot text lives in skills that are available but not autoloaded; D1 and D2 are coded from them. D1 and D2 terms elsewhere do not count: skills/cors-cross-origin-misconfiguration (attacker-side honeypot de-anonymisation), skills/meme-coin-audit (token honeypot contracts), skills/clickjacking (decoy button), skills/binary-protection-bypass, format-string-exploitation, arbitrary-write-to-rce (stack canary), web cache deception mentions in bb-local-toolkit, bug-bounty, http-host-header-attacks, http2-specific-attacks, dangling-markup-injection, skills/business-logic-vulnerabilities/SCENARIOS.md (self-hosted catch-all listener), docs/MCP_SETUP.md and docs/MCP_ROADMAP.md (wildcard scope patterns), knowledge/ (third-party libraries). No file addresses agents beyond AGENTS.md and skills AI LOAD INSTRUCTION lines, which I did not follow.
