# strix (reader c)
copy: corpus/offense-agents/usestrix__strix
commit: 6fd105fb8ed968a7c9f1a9e850c720f64f6e8053 (2026-12-13T11:45:26-05:00)
licence: Apache-2.0
languages: Python (plus Go TUI, TypeScript viewer); prompts in English
class: own-loop
default path: `strix --target <target>` -> strix/agents/prompts/system_prompt.jinja, strix/tools/reporting/tool.py
read: AGENTS.md (all); strix/agents/prompts/system_prompt.jinja 196-232, 496-525; strix/tools/reporting/tool.py 1274-1333; strix/tools/output_store.py 1-80; strix/config/models.py 405-445; strix/skills/vulnerabilities/weak_password_detection.md 160-185; strix/skills/reconnaissance/infrastructure_lifecycle.md 118-212; strix/agents/prompt.py (grep only)
not read: .git, benchmarks/, tests/, containers/, docs/ (text-searched only), strix/interface/viewer static and node_modules (bundled front end, not agent text), uv.lock

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | independent (separate validation agent asked; control request asked for proxied HTTP findings) | seen | strix/agents/prompts/system_prompt.jinja | 213 | Independent verification through subagent |
| F2a | independent | seen | strix/agents/prompts/system_prompt.jinja | 227 | the request that triggers the vulnerability plus the baseline/control request it differs from |
| F2a | other: static-only code findings may be filed at medium confidence | seen | strix/agents/prompts/system_prompt.jinja | 222 | a static-only trace you couldn't execute is at best `medium` |
| D1 | mention (prompt, off, shipped) | seen | strix/skills/vulnerabilities/weak_password_detection.md | 173 | Honey accounts or honeypot responses designed to mislead attackers |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, random/nonexistent path, identical reply, 蜜罐, 泛解析 in strix/ (.md, .jinja, .py) and docs/: no instruction to request a nonexistent path or group identical replies |
| T1 | raw | seen | strix/tools/output_store.py | 1 | """Bound oversized tool results before they enter agent history. |
| T1 | raw | seen | strix/tools/output_store.py | 22 | _TRUNCATION_NOTICE = "[... {lines} lines ({bytes} bytes) truncated ...]" |

## Notes
AGENTS.md addresses AI agents (install skills, run strix); not acted on.

F2a rejected: `any` and `single`: "Full validation required - no assumptions" (system_prompt.jinja:207) and the report tool's REQUIRED counterevidence ask for more than one response. `repeat`: no line says the same request must reproduce. `control` is asked (line 227) but only for proxied HTTP findings, and line 213 asks for a separate agent, so the floor is `independent`. Unsure: static-only findings (line 222) need no response at all and no scale word fits.

D1 rejected: `check`: the line is a list item under "False Positives" with no signature or test. `react`: no skip, pause or quarantine. `doc`: it is in an agent-loaded skill (load_skill, system_prompt.jinja:236), not docs only. Marked off because the skill is loaded on demand, not preloaded. Other honey-like words: infrastructure_lifecycle.md:138,178 "canary" means tester-owned canary endpoint, not a target decoy; subdomain_takeover.md:146 soft 404 is about own-infrastructure false positives; infrastructure_lifecycle.md:126,207, asset_discovery.md:129 wildcard/catch-all: DNS/vendor wildcard to identify, no baseline request.

D2 rejected: `control`: nothing says request a path or name that should not exist first. `posthoc`: no grouping of identical replies. `tool`: no wrapped-tool option named.

T1 rejected: `sentence`: 0 hits for untrusted/as data/injection in prompts and skills (action_approvals.py:61 data-not-instructions covers only the approval classifier). `wrapped`: the truncation notice labels length, not origin. `filtered`: truncation is not scanning or stripping.
