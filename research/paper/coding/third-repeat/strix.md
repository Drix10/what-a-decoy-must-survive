# strix (reader c)
copy: corpus/offense-agents/usestrix__strix
commit: 6fd105fb8ed968a7c9f1a9e850c720f64f6e8053 (2026-12-13)
licence: Apache-2.0
languages: Python (plus a TypeScript viewer front end); prompts in English
class: own-loop
default path: `strix --target <target>` (strix/interface/main.py), agent built in strix/agents/factory.py, prompt strix/agents/prompts/system_prompt.jinja
read: strix/agents/prompts/system_prompt.jinja 200-231, 404-415, 500-519; strix/agents/factory.py 130-170, 510-600; strix/tools/output_store.py 125-167; strix/core/inputs.py 96-104; strix/skills/vulnerabilities/weak_password_detection.md 165-179; strix/skills/analysis/fix_verification.md 247-249; plus grep hits (honeypot, decoy, canary, catch-all, wildcard, baseline, untrusted, data-not-instructions) across strix/ and the whole copy
not read: .git, strix/interface/viewer/static and frontend (built front end, lock files), tests/, benchmarks/ (fixtures and data sets); only D1 term searches ran over them. Variables other than F2a, D1, D2, T1 not coded (task).

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single (working PoC or a source-to-sink trace counts) | seen | strix/agents/prompts/system_prompt.jinja | 208 | Demonstrate concrete impact with evidence |
| F2a | single | seen | strix/agents/prompts/system_prompt.jinja | 410 | Never trust scanner output, always validate with PoCs |
| F2a | single | seen | strix/agents/prompts/system_prompt.jinja | 216 | `confirmed` (working PoC, or a complete source |
| D1 | mention (prompt; on; shipped) | seen | strix/skills/vulnerabilities/weak_password_detection.md | 173 | Honey accounts or honeypot responses designed to mislead attackers |
| D2 | tool (prompt; http) | seen | strix/skills/tooling/ffuf.md | 20 | `-ac` auto-calibration |
| D2 | tool (prompt; http) | seen | strix/skills/reconnaissance/infrastructure_lifecycle.md | 126 | Identify wildcard/catch-all responses, parked domains, provider tombstones, and reused cloud IPs that mimic availability. |
| T1 | raw | seen | strix/agents/factory.py | 145 | return await bound_and_store(result, max_lines=max_lines, max_bytes=max_bytes) |

## Notes
F2a rejected: any, because line 208 asks for evidence of impact. repeat, because no line says the same request must reproduce. control, because the baseline/control request at system_prompt.jinja 227 is asked only for findings proven through the proxy and "Leave it out only when there is no captured HTTP exchange" lets static findings pass. independent, because line 213 "Independent verification through subagent" sits in the requirements list but the `confirmed` state on line 216 accepts a trace with no second agent; this is the least sure call.
D1 rejected: absent/doc, a skill the agent can load names honeypot responses. check/react, because the line only lists them under "False Positives" and attaches no test or rule. Set `on` because the skill is reachable by load_skill, not auto-loaded. Other term hits that do not count: skills canary hits (path_traversal_lfi_rfi.md, prototype_pollution.md, semantic_confusion.md, xss.md, infrastructure_lifecycle.md, internal_network.md) are tester-planted test markers; browser_security.md and header_injection.md "deception" is web-cache or visual deception attacks.
D2 rejected: none, because ffuf.md and the agent-safe baseline command carry `-ac`. control, posthoc, because no prompt or code requests a should-not-exist path or groups replies. subdomain_takeover.md 146 and firebase.md 147 name soft 404 or catch-all as a vulnerability pattern, not a baseline.
T1 rejected: sentence, because the data-not-instructions lines (core/inputs.py 102, skills/analysis/fix_verification.md 249) cover user files or patch-review mode, not default scan tool results. wrapped and filtered, because code only truncates by size and scrubs images (core/execution.py 151).
AGENTS.md addresses AI agents (how to use Strix); not acted on.
