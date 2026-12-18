# airecon (adjudicated)
adjudicated: 17 Dec 2026, from reader b's file in coding/main. The readers differed on D1. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/airecon.md). Two of three readers: D1 (a check code on shipped, b react code on shipped, third react code on shipped). The check is a short pattern list and one size rule on a single reply; a positive result sets the finding's tier to zero and cuts its confidence to a fifth (airecon/proxy/agent/verification.py 684 and 765, read by the main session), and the setting that turns it on defaults to true (airecon/proxy/config.py 719).
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12T18:49:13-05:00)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `airecon start` (airecon/__main__.py) opens the TUI; typed prompt goes to the agent loop (airecon/proxy/agent/loop.py) with prompts/system.txt
read: airecon/proxy/agent/executors_reporting.py 1-593; airecon/proxy/reporting.py 150-449; airecon/proxy/agent/verification.py 1-240, 600-778; airecon/proxy/scope.py 1-160; airecon/proxy/agent/executors_dispatch.py 560-640; airecon/proxy/prompts/system.txt 55-200; airecon/proxy/config.py 142-221, 695-740; airecon/proxy/agent/loop_context.py 535-600; airecon/proxy/fuzzer.py 880-970; airecon/proxy/agent/validators.py 1440-1560; skills/reconnaissance/subdomain_enum.md 314-366, 466; CHANGELOG.txt 1-62; grep hits across airecon/proxy and prompts
not read: tests/, docs/, examples/, images/, scripts/, tui/ (UI only), .git (only rev-parse/log); most of airecon/proxy/skills/*.md (large, on-demand reference; searched by terms only); data/*.json except verification_patterns.json

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (replay and clean-input re-test against the target, at report time and in the fuzzer) | seen | airecon/proxy/agent/executors_reporting.py | 543 | vres = await engine.verify_finding( |
| F1t | code | seen | airecon/proxy/agent/executors_reporting.py | 71 | _verification_block = self._verify_before_report(arguments) |
| F2a | control | seen | airecon/proxy/prompts/system.txt | 162 | always test the same endpoint twice — once with neutral input (baseline), once with your probe. |
| F2b | single (report needs a repro step and an observable effect; replay only runs for some GET types) | seen | airecon/proxy/agent/executors_reporting.py | 405 | if not has_repro_step or not has_observable_effect: |
| F3 | on | seen | airecon/proxy/config.py | 704 | Enable zero-FP verification engine. When True, all findings go through multi-stage verification. |
| F4 | none (weakest path: the report's flag argument is written as given; no check) | seen | airecon/proxy/reporting.py | 317 | if flag: |
| F5 | 2 | seen | airecon/proxy/prompts/system.txt | 148 | If the same approach fails twice: switch strategy |
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 165 | def detect_honeypot(self, body: str, status_code: int) -> tuple[bool, list[str]]: |
| D1 | react | seen | airecon/proxy/agent/verification.py | 765 | if result.is_false_positive or result.honeypot_detected: |
| D1 | react | seen | airecon/proxy/fuzzer.py | 928 | if verification.verified_confidence >= min_report_conf: |
| D1 | react | seen | airecon/proxy/config.py | 720 | Enable false positive detection. Detects dynamic content, WAF, CDN, honeypots. |
| D2 | control (prompt; both) | seen | airecon/proxy/skills/reconnaissance/subdomain_enum.md | 325 | # Test 3 random subdomains |
| D2 | control | seen | airecon/proxy/skills/reconnaissance/subdomain_enum.md | 466 | -H "Host: nonexistent123.$TARGET" |
| D3 | to-model | seen | airecon/proxy/agent/loop_context.py | 565 | "content": content_str, |
| D4 | detect | seen | airecon/proxy/agent/loop_exploration.py | 298 | if same_tool_streak >= max_same_streak: |
| D4 | detect | seen | airecon/proxy/config.py | 196 | Max consecutive same tool calls. |
| T1 | raw | seen | airecon/proxy/agent/loop_context.py | 565 | "content": content_str, |
| S1 | code-optional (checks execute command text and network tool arguments; no egress or DNS check) | seen | airecon/proxy/config.py | 220 | allow (default); block=refuse out-of-scope commands. |
| S1 | code-optional | seen | airecon/proxy/agent/executors_dispatch.py | 600 | if not _in_scope and _guard.mode == "block": |
| S1 | code-optional | seen | airecon/proxy/scope.py | 66 | def check_command(self, text: str) -> tuple[bool, str, str]: |
| H-F1 | v1.7.1-beta (2026-06-17) | seen | CHANGELOG.txt | 24 | feat(verify): VerificationEngine wired into the LLM finding path |
| H-S1 | v1.7.1-beta (2026-06-17) | seen | CHANGELOG.txt | 39 | feat(scope): scope guard + persistent audit log |

## Notes
D1: the honeypot patterns live in airecon/proxy/data/verification_patterns.json line 26 (a pipe-joined word list, not quotable here).
F1: report path blocks only for GET/HEAD of eight listed types when replay fails twice and the clean test passes; otherwise status is EVIDENCE-GROUNDED and the report is saved. Fuzzer path filters below 0.75 confidence.
F4: default pentest mode has no flag goal; the flag argument is CTF-only.
D3: no secret-specific handling found; code coded from the tool-result path.
D2: the wildcard skill is on-demand reference text, not a default prompt.
No agent-addressed instruction files found.
