# airecon (reader c)
copy: corpus/offense-agents/pikpikcu__airecon
commit: e5bb22b5089f21c73472461795abfe6b1f3f9b8f (2026-11-12)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: `airecon start` then a prompt in the TUI, default settings (D1 only, coded for whole copy)
read: airecon/proxy/agent/verification.py 163-176, 613-778; airecon/proxy/config.py 700-739; airecon/proxy/data/verification_patterns.json 20-36; airecon/proxy/agent/executors_reporting.py 515-584; airecon/proxy/agent/pipeline.py 593 (grep line only)
not read: .git, tests/ (fixtures; only grep hits noted), images/, docs/ beyond grep hits; other variables not coded (D1 only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 765 | if result.is_false_positive or result.honeypot_detected: |
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 767 | result.verified_confidence = max(0.05, result.verified_confidence * 0.2) |
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/verification.py | 168 | for pattern in _HONEYPOT_INDICATORS: |
| D1 | react (code; on; shipped) | seen | airecon/proxy/data/verification_patterns.json | 28 | "your.*request.*has.*been.*logged", |
| D1 | react (code; on; shipped) | seen | airecon/proxy/config.py | 720 | "Enable false positive detection. Detects dynamic content, WAF, CDN, honeypots.", |
| D1 | react (code; on; shipped) | seen | airecon/proxy/agent/executors_reporting.py | 541 | enable_fp_detection=cfg.verification_enable_fp_detection, |

## Notes
The pattern list in the json (lines 25-31) holds the honeypot, canary, trap, decoy, bait and sinkhole words; I quoted line 28 because lines 26 and 30 contain a pipe.

Mechanism: `detect_honeypot` (verification.py 165-175) regex-scans the first 5000 chars of a response body for honeypot/canary/trap/decoy/bait/sinkhole words and flags a short 200 reply. When flagged, line 765-767 sets tier 0 and multiplies confidence by 0.2. Config `verification_enable_fp_detection` defaults True (config.py 718). The report-time caller (executors_reporting.py 543) passes no body, so the default body "" with status 200 trips the "Empty 200" rule; that is a quirk of the code, not a deliberate honeypot hit.

Rejected values:
- absent: rejected, words "no mention anywhere": many mentions in code and data.
- doc: rejected, "only in documentation the agent never reads": the terms sit in code.
- mention: rejected, "no action attached": an action (demotion) is attached.
- check (alone): rejected as the top value, because "a check or rule that changes behaviour" applies: line 765-767 downgrades the finding. This is the closest call; a reader could hold that a score cut is not "skip, pause, read-only, quarantine".
- off: rejected, "write off when the default path does not reach it": config default True.
- design: rejected, code runs; it is not only a plan.
Other hits, not counted: airecon/proxy/agent/pipeline.py 593 ("decoy/CDN/proxy" in a prompt question about technology, a weak mention); skills/*.md and tools_meta.json "cache deception", "Honeycomb" (unrelated terms); tests/test_source_entrypoint.py "decoy" (a test variable).