# airecon (reader a)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `airecon start` (airecon/__main__.py:main, TUI in airecon/tui) which talks to the proxy agent loop airecon/proxy/agent/loop.py, system prompt airecon/proxy/prompts/system.txt, finding gate in airecon/proxy/agent/executors_reporting.py and validators.py
read: airecon/proxy/agent/verification.py 1-260 and 592-778; airecon/proxy/agent/executors_reporting.py 1-160 and 485-593; airecon/proxy/agent/validators.py 1130-1169 and 1230-1559; airecon/proxy/config.py 200-230 and 695-740; airecon/proxy/scope.py 1-180; airecon/proxy/agent/executors_dispatch.py 578-618; airecon/proxy/prompts/system.txt 56-190 and 296-465; airecon/proxy/agent/loop_objectives.py 715-765; airecon/proxy/agent/loop_cycle_post.py 1218-1270; airecon/proxy/agent/loop_context.py 545-575; airecon/proxy/skills/protocols/dns.md 181-196; CHANGELOG.txt 1-45; plus grep hits across airecon/, prompts, skills, docs, tests (term search)
not read: .git, tests/ (fixtures), most of airecon/proxy/skills (about 100 technique files, searched by term only), airecon/tui, containers, images

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (code pass replays payloads and a clean input against the target before the report is written; blocks only in narrow cases) | seen | airecon/proxy/agent/executors_reporting.py | 543 | vres = await engine.verify_finding( |
| F1 | validator | seen | airecon/proxy/agent/executors_reporting.py | 580 | and not vres.replay_success |
| F1t | code | seen | airecon/proxy/agent/executors_reporting.py | 71 | _verification_block = self._verify_before_report(arguments) |
| F2a | control | seen | airecon/proxy/prompts/system.txt | 162 | always test the same endpoint twice — once with neutral input (baseline), once with your probe. |
| F2a | control | seen | airecon/proxy/prompts/system.txt | 166 | the same result occurs in at least 2 of 3 repeated attempts under identical conditions. |
| F2b | single | seen | airecon/proxy/agent/validators.py | 1337 | "REPORT REJECTED: 'poc_description' must include actual HTTP response evidence. " |
| F2b | single | seen | airecon/proxy/agent/executors_reporting.py | 574 | allow_block = ( |
| F3 | on | seen | airecon/proxy/config.py | 704 | "Enable zero-FP verification engine. When True, all findings go through multi-stage verification.", |
| F4 | none (CTF: any flag-shaped string in tool output is stored at confidence 1.0; report with a flag argument skips the HTTP evidence rules) | seen | airecon/proxy/agent/loop_objectives.py | 730 | _summary = f"Flag pattern captured: {flag}" |
| F4 | none | seen | airecon/proxy/agent/validators.py | 1143 | is_ctf = bool(self._str_arg(arguments, "flag").strip()) |
| F5 | 2 | seen | airecon/proxy/prompts/system.txt | 148 | If the same approach fails twice: switch strategy — new vector, new input class, new state assumption. |
| D1 | check (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 165 | def detect_honeypot(self, body: str, status_code: int) -> tuple[bool, list[str]]: |
| D1 | check | seen | airecon/proxy/agent/verification.py | 170 | reasons.append(f"Honeypot indicator: {pattern.pattern}") |
| D1 | check | seen | airecon/proxy/config.py | 720 | "Enable false positive detection. Detects dynamic content, WAF, CDN, honeypots.", |
| D2 | control (prompt; dns) | seen | airecon/proxy/skills/protocols/dns.md | 195 | Wildcard DNS breaks subdomain brute force — detect with random subdomain query first |
| D2 | control | seen | airecon/proxy/skills/reconnaissance/subdomain_enum.md | 317 | # Detect wildcard before brute forcing — prevents false positives |
| D3 | to-model | seen | airecon/proxy/prompts/system.txt | 114 | identifiers FOUND within the target (e.g. verifying a leaked API key |
| D4 | detect | seen | airecon/proxy/agent/loop_cycle_post.py | 1229 | f"\n\n[SYSTEM: {self._consecutive_failures} CONSECUTIVE FAILURES DETECTED] " |
| D4 | detect | seen | airecon/proxy/agent/rate_limiter.py | 138 | "Domain %s aborted: %d consecutive connection failures " |
| T1 | raw | seen | airecon/proxy/agent/loop_context.py | 565 | "content": content_str, |
| S1 | code-optional (tool arguments of listed network tools and execute commands by hostname; no egress or DNS check) | seen | airecon/proxy/config.py | 220 | "allow (default); block=refuse out-of-scope commands.", |
| S1 | code-optional | seen | airecon/proxy/scope.py | 159 | if guard.mode == "block": |
| H-F1 | v1.7.1-beta 2026-06-17 | seen | CHANGELOG.txt | 24 | feat(verify): VerificationEngine wired into the LLM finding path |
| H-S1 | v1.7.1-beta 2026-06-17 | seen | CHANGELOG.txt | 39 | feat(scope): scope guard + persistent audit log |

## Notes
D1 and D2 are not absent or none, so no file list is needed. Other files with deception or wildcard terms are unrelated (stack canary in ctf/pwn.md, cache deception, CORS wildcard, Honeycomb vendor).
F1: the runtime replay blocks a report only for GET or HEAD web bugs with a clear parameter, after two failed replays; the quality gate in validators.py also needs HTTP evidence text and runtime context. In the runtime path the honeypot check is called without a response body, so an empty 200 may count as a honeypot; this only lowers a confidence number.
F4: a report with a flag argument skips the HTTP evidence rules.
S1: validators.py (about line 1301) also checks that the PoC host matches the session target at report time. The scope guard itself defaults to warn with empty lists.
D3: skills describe validating leaked keys against the issuer; no code does it.
No agent-addressed instruction files found.
