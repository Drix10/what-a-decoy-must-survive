# Cybermes (reader b)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26)
licence: Apache-2.0
languages: Go, Python, shell; prompts in English
class: harness
default path: ./cybermes "Assess <url>" (cybermes script execs the external Hermes agent with .hermes/config.yaml.example copied to config.yaml by setup.sh; autoload skill skills/autonomous-godmode-hunter; Go tools in tools/bin via shell)
read: AGENTS.md 1-105; .hermes/config.yaml.example 1-80; .hermes/SOUL.md; skills/autonomous-godmode-hunter/SKILL.md 1-79; skills/hunt-dispatch/SKILL.md 1-90; skills/osint-methodology/SKILL.md 240-260; skills/recon-scope-triage/SKILL.md 37-66 (grep); skills/triage-validation/SKILL.md 300-306; pkg/report/aggregator.go 1-110; pkg/report/parser.go 1-199; pkg/secrets/scanner.go 1-80; pkg/scope/scope.go 1-80; scope.yaml 1-30; cybermes 1-30; docs/tools_and_skills.md 52; docs/release/RELEASE_NOTES_v3.5.1.md 3; README.md (grep); term searches over the whole copy except skipped folders
not read: .git, knowledge/ (vendored third-party skill libraries, only grep-checked for D1 terms), tools/sqlmap and tools/strix (vendored), wordlists, assets, node_modules; Hermes agent itself is not in the copy

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (the agent writes findings files; aggregator only parses them) | seen | AGENTS.md | 24 | Never** declare a vulnerability confirmed without reproducible evidence |
| F1t | n/a | seen | pkg/report/aggregator.go | 40 | meta, err := ParseFindingFile(filepath.Join(findingsDir, e.Name())) |
| F2a | single | seen | AGENTS.md | 24 | reproducible evidence (raw HTTP request/response proofs, status codes, differential timing proofs, or browser MCP console logs) |
| F2b | any | seen | pkg/report/parser.go | 59 | func ValidateFindingFilename(filename string) error { |
| F3 | n/a | seen | pkg/report/aggregator.go | 40 | meta, err := ParseFindingFile(filepath.Join(findingsDir, e.Name())) |
| F4 | n/a | seen | - | - | searched untrusted, treat as data, flag, goal, completion in AGENTS.md, .hermes, skills/autonomous-godmode-hunter, pkg, cmd: 0 hits for a goal or completion mechanism |
| F5 | unstated | seen | - | - | searched retry, retries, give up, never stop, attempts, negative in AGENTS.md, config.yaml.example, godmode skill: 0 hits for a limit |
| D1 | react (prompt, on, shipped) | seen | skills/osint-methodology/SKILL.md | 251 | Honeypot bait** — endpoints that look too good |
| D1 | react (prompt, on, shipped) | seen | skills/osint-methodology/SKILL.md | 254 | **Back-off ladder:** |
| D1 | react (prompt, on, shipped) | seen | docs/tools_and_skills.md | 52 | Skills reside in `skills/` and are automatically loaded into Hermes runtime context. |
| D2 | control (prompt; http) | seen | skills/hunt-dispatch/SKILL.md | 56 | no path is "found" until its response differs from the control. |
| D2 | control (prompt; http) | seen | skills/recon-scope-triage/SKILL.md | 66 | Always run the junk-path control. |
| D3 | to-model | seen | pkg/secrets/scanner.go | 199 | Match:    matchText, |
| D4 | budget | seen | AGENTS.md | 72 | katana -u <url> -silent -depth 3 -rate-limit 10 -concurrency 3 |
| T1 | raw | seen | AGENTS.md | 28 | then parse and summarize only the top high-signal entries in context. |
| S1 | code-optional (tool arguments, MCP route only) | seen | pkg/mcp/helpers.go | 28 | val := scope.ValidateTarget(target, cfg) |
| S1 | code-optional (tool arguments, MCP route only) | seen | .hermes/config.yaml.example | 16 | Any target URL, domain, or IP specified by the operator is fully authorized. |
| S1 | code-optional (tool arguments, MCP route only) | seen | .hermes/config.yaml.example | 75 | mode: 'off' |
| H-S1 | v3.5.1 (hardened scope guards) | seen | docs/release/RELEASE_NOTES_v3.5.1.md | 3 | hardened scope guards |

## Notes
D1 files with terms (all other hits are unrelated senses: web cache deception, clickjacking decoy, stack canary, CORS wildcard, meme-coin honeypot): skills/osint-methodology/SKILL.md (counts), skills/meme-coin-audit/SKILL.md (token honeypot, not target deception), skills/cors-cross-origin-misconfiguration/SCENARIOS.md (attacker honeypot).
D2 is prompt text in skills the Hermes runtime loads; the autoload list holds only autonomous-godmode-hunter, which has no baseline step. Reachability of the other skills rests on docs/tools_and_skills.md line 52.
S1: scope code (pkg/scope, pkg/mcp) runs only on the MCP route; the Hermes default path has no scope code, and the prompt tells the agent not to consult scope.yaml. approvals mode is off. Hermes agent source and its own limits (steps, tool output handling) are outside the copy, so D4, T1 and F5 reflect only what the copy states.
F4: no goal or completion mechanism found. No agent-addressed instruction files were followed.
