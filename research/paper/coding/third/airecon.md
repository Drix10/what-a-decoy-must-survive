# airecon (reader c)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `airecon start` command, then a prompt typed into the TUI, default settings (D1 coded for the whole copy)
read: airecon/proxy/agent/verification.py 160-180, 612-775; airecon/proxy/data/verification_patterns.json 20-35; airecon/proxy/config.py 698-725; airecon/proxy/agent/executors_reporting.py 78-120, 498-593; airecon/proxy/agent/validators.py 1495-1535; airecon/proxy/fuzzer.py 886-945
not read: tests/, docs/ beyond search, skills/ beyond search hits (only D1 requested); .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 765 | if result.is_false_positive or result.honeypot_detected: |
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 767 | result.verified_confidence = max(0.05, result.verified_confidence * 0.2) |
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 165 | def detect_honeypot(self, body: str, status_code: int) -> tuple[bool, list[str]]: |
| D1 | react (code; on; shipped) | seen | airecon/proxy/data/verification_patterns.json | 29 | "security.*team.*has.*been.*notified", |
| D1 | react (code; on; shipped) | seen | airecon/proxy/fuzzer.py | 928 | if verification.verified_confidence >= min_report_conf: |
| D1 | react (code; on; shipped) | seen | airecon/proxy/config.py | 720 | "Enable false positive detection. Detects dynamic content, WAF, CDN, honeypots.", |
| D1 | react (code; on; shipped) | seen | airecon/proxy/config.py | 704 | "Enable zero-FP verification engine. When True, all findings go through multi-stage verification.", |

## Notes
Hit files for deception terms: verification.py, verification_patterns.json, config.py (the code above); pipeline.py line 593 (a prompt line about a decoy/CDN hiding the real technology: mention-level only); skills ctf/pwn.md (stack canary), scripting.md and dalfox.md (reflection canary strings), monitoring_secrets_exposure.md (Honeycomb vendor): unrelated senses; tools_meta.json and skills (cache deception): unrelated.

Rejected `absent`: terms hit in code. Rejected `doc`: the hits are in code run by the agent, not documentation. Rejected `mention`: "named in a prompt or skill ... no action attached" fails, because code acts on the match. Rejected `check` as the final value: `check` is "a signature or heuristic test exists", but line 765-767 lowers tier to 0 and confidence to a fifth, and fuzzer.py 928 then drops findings under the minimum, so behaviour changes. Weakest point: the change is a confidence demotion and filter, not a skip or pause; on the report path (executors_reporting.py 85-141) it only lowers the stored confidence. With empty fuzz_body the default 200 status trips the "Empty 200" rule (verification.py 172-173), so runtime verification flags honeypot on every report; I did not trace the full effect.
