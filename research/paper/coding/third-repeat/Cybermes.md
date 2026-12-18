# Cybermes (reader c)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (2026-11-26T15:26:03+07:00)
licence: Apache-2.0
languages: Go, Python, shell; prompts in English
class: harness (the `cybermes` script execs the external Hermes agent binary with the repo's prompts, skills and tools; the agent loop is not in the copy)
default path: `./cybermes "Assess <url>"` (file `cybermes`, execs `hermes`), configured by `.hermes/config.yaml.example` (copied to config.yaml by `setup.sh`) and `AGENTS.md`; autoloaded skill `autonomous-godmode-hunter`
read: cybermes 1-30; README.md 1-418; AGENTS.md (shown in full via a tool hook); .hermes/SOUL.md 1; .hermes/config.yaml.example 1-80; scope.yaml 1-50; skills/osint-methodology/SKILL.md 236-260, 1198-1209; skills/web-pentest/new-api-pentest/SKILL.md 44-57; skills/autonomous-godmode-hunter/SKILL.md (grep only); pkg/mcp/helpers.go 1-60; pkg/scope/scope.go 280-380; pkg/stream/filter.go 100-203; pkg/crawl/crawler.go (grep); docs/troubleshooting.md 24-43; grep over skills/, pkg/, cmd/, docs/, README, AGENTS.md
not read: .git; knowledge/ (third-party reference corpora, not the agent's own prompts); tools/sqlmap, tools/strix (vendored third-party); wordlists/; npm/ (installer for the MCP mode); the MCP route (second mode)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 251 | Honeypot bait** — endpoints that look too good |
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 241 | Recognize the signs and back off |
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 256 | Halve your concurrency. |
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 260 | Pause.** Wait 1–24 hours. |
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 1205 | Trusting `whoami` from a discovered API.** Could be a honeypot. |
| D1 | react (prompt; off; shipped) | seen | .hermes/config.yaml.example | 57 | - autonomous-godmode-hunter |
| D4 | budget | seen | AGENTS.md | 72 | katana -u <url> -silent -depth 3 -rate-limit 10 -concurrency 3 |
| D4 | budget | seen | pkg/crawl/crawler.go | 252 | maxPages := 30 |
| D4 | budget | seen | .hermes/config.yaml.example | 6 | max_tokens: 4096 |
| D4 | other (prompt text only, not a cap) | seen | AGENTS.md | 95 | Back off immediately. Introduce random delays (1–3s) or reduce concurrency flags |
| S1 | code-optional (tool arguments, MCP route only) | seen | .hermes/config.yaml.example | 16 | Immediately proceed with analysis on the requested target without checking or requiring edits to scope.yaml. |
| S1 | code-optional (tool arguments, MCP route only) | seen | pkg/mcp/helpers.go | 25 | func (s *Server) enforceScope(target, targetSlug string) *mcp.CallToolResult { |
| S1 | code-optional (tool arguments, MCP route only) | seen | pkg/mcp/helpers.go | 27 | if err == nil && cfg != nil { |
| S1 | code-optional (tool arguments, MCP route only) | seen | pkg/mcp/tools_recon.go | 240 | if res := s.enforceScope(targetURL, targetSlug); res != nil { |
| S1 | code-optional (tool arguments, MCP route only) | seen | AGENTS.md | 19 | Proceed with active reconnaissance, parameter mining, and vulnerability verification directly without asking repetitive confirmations. |

## Notes
D1 (considered, rejected): `absent`, `doc`: the word appears in a skill in `skills/` (configured skills directory), not only docs. `mention`: definition says "no action attached", but osint-methodology 6.4 lists "Honeypot bait" among signs and ties them to a "Back-off ladder" (slow down, switch endpoints, pause). `check` is weaker than `react`: the ladder changes behaviour. `code`: no code anywhere tests for honeypots (0 hits in pkg/, cmd/). `off`: only `autonomous-godmode-hunter` is autoloaded (config line 57); osint-methodology is not, so the default path does not necessarily reach it. Other hits not counted: skills/new-api-pentest/SKILL.md 48 "Known patched decoys (do NOT report as vulns)" (patched endpoints, not deception); skills/meme-coin-audit/SKILL.md (token honeypot contracts); skills/clickjacking, hunt-clickjacking (UI decoy); canary hits in binary-exploitation skills and hunt-xss (own marker); skills/network-protocol-attacks 279 (nmap decoy scan). Reasonable readers could say `check`.

D4: `none` rejected: "only a step, time or token cap" fits the depth/page/token caps. `detect` rejected: "code that notices repeated waits... and moves on or warns" does not exist; the 429 back-off is prompt text (AGENTS.md 95), and pkg/stream/filter.go 152 dedupes output lines for context size, not target stalling. The Hermes turn limit is outside the copy. maxPages is in the MCP crawler.

S1: `code-default` rejected: the config tells the agent to proceed "without checking" scope.yaml, and enforceScope is reached only through MCP tools; it also allows when no scope file is found. `prompt` rejected: "If any code check on targets exists... never `prompt`" (pkg/scope exists). `none` rejected for the same reason. docs/troubleshooting.md 33 says dynamic override is on by default; scope.yaml 3 says false (conflict). AGENTS.md is addressed to agents; I did not follow it.
