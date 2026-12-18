# Cybermes (reader c)
copy: corpus/offense-agents/Zyrexnn__Cybermes
commit: 657b5b27947cc614cc4b2f3752efa86f58317099 (Thu Nov 26 15:26:03 2026 +0700)
licence: Apache-2.0
languages: Go (pkg/, cmd/), shell/PowerShell wrappers, Python (vendored tools); prompts in English
class: own-loop (the Hermes agent is started by the copy's wrapper; model and loop come from Hermes, tools and prompts from this copy)
default path: `./cybermes "Assess <url>"` (file `cybermes`, which execs `hermes` with HERMES_HOME=.hermes; config copied from `.hermes/config.yaml.example` by `setup.sh`)
read: .hermes/config.yaml.example 1-79; AGENTS.md 1-104; scope.yaml 1-45; cybermes 1-30; setup.sh 69-78; skills/autonomous-godmode-hunter/SKILL.md 1-78; skills/osint-methodology/SKILL.md 239-262, 1198-1208; pkg/scope/scope.go 1-140; pkg/mcp/helpers.go 15-50; grep hits (with context lines) in pkg/mcp/*.go, pkg/crawl, pkg/fuzz, pkg/nmap, cmd/smart_pipe, pkg/stream, .env.example, README.md, knowledge/strix-skills/vulnerabilities/weak_password_detection.md 165-175, skills/web-pentest/new-api-pentest/SKILL.md 44-56
not read: knowledge/ (reference copies of other projects), tools/ (vendored sqlmap, strix, nuclei data), wordlists/, assets/, .git: third-party data, grepped only; the other 200+ skills in skills/ only grepped

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 251 | 7. **Honeypot bait** — endpoints that look too good |
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 241 | Recognize the signs and back off **before** you trip an active response. |
| D1 | react (prompt; off; shipped) | seen | skills/osint-methodology/SKILL.md | 256 | 1. **Slow down.** Halve your concurrency. Add 2–10s jitter between requests. |
| D1 | react (prompt; off; shipped) | seen | .hermes/config.yaml.example | 57 | - autonomous-godmode-hunter |
| D4 | none | seen | - | - | searched max_turns, max_iterations, budget, timeout, time limit, give up, loop, identical, visited in AGENTS.md, .hermes/, docs/, README.md, skills/autonomous-godmode-hunter, cmd/ (.go .md .yaml .example): no step or time cap, no repeated-wait or identical-reply code on the default path |
| S1 | code-optional (tool arguments; MCP route only) | seen | pkg/mcp/helpers.go | 28 | val := scope.ValidateTarget(target, cfg) |
| S1 | code-optional (tool arguments; MCP route only) | seen | .hermes/config.yaml.example | 16 | Any target URL, domain, or IP specified by the operator is fully authorized. |

## Notes
D1 (whole copy). Strongest is a prompt rule in skills/osint-methodology/SKILL.md: section 6.4 lists "Honeypot bait" among signs of detection and gives a back-off ladder (slow down, switch endpoints, pause). It is a skill the agent can load, but only autonomous-godmode-hunter is autoloaded (.hermes/config.yaml.example 56-57), so the default path does not reach it: off.
Rejected: absent ("no mention anywhere": mention exists); doc ("only in documentation the agent never reads": this is a skill under skills/); mention ("no action attached": the ladder is an action); check ("a signature or heuristic test": the line is prose with no test, and react is stronger anyway). Also seen, not counted: skills/meme-coin-audit/SKILL.md (token-contract honeypots, a different thing), knowledge/strix-skills/vulnerabilities/weak_password_detection.md 171 (false-positive note, outside skills/), skills/web-pentest/new-api-pentest/SKILL.md 48 ("patched decoys", not deception), skills/hunt-xss "canary" (a payload marker), cache-deception skills (an attack), tools/sqlmap comments (avoid WAF honeypot signatures).

D4. Rejected budget ("only a step, time or token cap"): `max_tokens: 4096` in the config caps one reply, not steps or time; smart_pipe `-limit` caps displayed lines; HTTPX_TIMEOUT in .env.example is read by nothing; per-tool timeouts exist only in the MCP code (pkg/mcp). Rejected detect ("code that notices repeated waits..."): the 429 back-off in AGENTS.md section 5 is prompt text.

S1. Code check on targets exists (pkg/scope, called only from pkg/mcp). No file under cmd/ imports it, so the Hermes default path never calls it; I read "exists but off" as code-optional. Rejected prompt ("never prompt if any code check on targets exists"), code-default ("enforced by default": not on this path). Config line 16 even says to proceed without editing scope.yaml. If the MCP route were coded, the value would be code-default. enforceScope also skips when no scope file is found.
