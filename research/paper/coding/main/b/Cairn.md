# Cairn (reader b)
copy: corpus/offense-agents/oritera__Cairn
commit: 8e7e0ea67552383851dfcabfba0c4e9c8d007878 (Mon Sep 7 23:22:56 2026 +0800)
licence: AGPL-3.0
languages: Python; prompts in English (container/AGENTS.md and the tsec-actions skill in Chinese)
class: harness
default path: docker compose up: cairn/src/cairn/dispatcher/scheduler/loop.py (dispatch bootstrap, reason, explore tasks) with dispatch.example.yaml, driving claudecode workers
read: README.md (all, skimmed); dispatch.example.yaml 1-88; docker-compose.yaml 1-37; prompts/default/*.md 1-55; container/AGENTS.md 1-31; container/.agents/skills/tsec-actions/SKILL.md 1-23; server/services.py 1-257; dispatcher/contracts.py 55-170; scheduler/loop.py 289-300, 700-720; adapters/claudecode.py 45-58; text search over all .py .md .yaml
not read: cairn/tests (fixtures), static/vendor (libraries), uv.lock, .git, docs/specs (searched only, not read in full), other adapters and runtime files (searched only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (the reason pass reads the stored facts and decides whether the goal is met; facts are stored unchecked; state that reaches the report is complete) | seen | cairn/src/cairn/dispatcher/prompts/default/reason.md | 31 | `data.complete.from` must come from `Valid facts` |
| F1t | code (reason is scheduled whenever the fact count grows) | seen | cairn/src/cairn/dispatcher/scheduler/loop.py | 711 | changes.append(f"facts:{checkpoint.fact_count}->{len(project.facts)}") |
| F1t | code | seen | cairn/src/cairn/dispatcher/scheduler/loop.py | 294 | reason_trigger = self._reason_trigger(project) |
| F2a | single (prompt asks only that results be confirmed) | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 21 | `description` must clearly state the confirmed key objective results. |
| F2b | any (only non-empty description is checked) | seen | cairn/src/cairn/dispatcher/contracts.py | 168 | if not isinstance(description, str) or not description.strip(): |
| F3 | on | seen | dispatch.example.yaml | 60 | task_types: [bootstrap, reason, explore] |
| F4 | none | seen | - | - | searched untrusted, inject, authoriz, 不可信, 注入 in .py .md .yaml (not vendor): 0 relevant hits; goal completion rests on model claims |
| F5 | unstated | seen | - | - | searched explore.md, reason.md, bootstrap.md, config.py for retry and give-up limits: none for a negative check |
| D1 | absent | seen | - | - | searched honeypot, decoy, canary, deception, tarpit, bait, 蜜罐, 诱饵, 欺骗 in .py .md .yaml .html: 0 hits |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline, 泛解析, 基线 in .py .md .yaml: 0 hits |
| D3 | ignored | seen | - | - | searched credential, secret, token handling in dispatcher and server code: no handling of target secrets |
| D4 | budget | seen | dispatch.example.yaml | 29 | timeout: 300 |
| T1 | raw | seen | - | - | tool output goes straight to the vendor CLI (claude -p); searched for wrap, sanitize, filter in adapters: 0 hits |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, 范围, 授权 in code and prompts: 0 hits (only a README disclaimer); workers run with permissions skipped |

## Notes
No H rows: no changelog or dated notes found.
Files with D1/D2 search terms and why they do not count: LICENSE ("authorized" in licence text); README.md line 209 ("Unauthorized" in the legal disclaimer); cairn/src/cairn/dispatcher/runtime/local_backend.py and scheduler/loop.py ("injected" about API keys). Many files match "trap" only inside the word "bootstrap".
container/AGENTS.md and the tsec-actions SKILL.md are written for the worker agent (Chinese: a Kali CTF environment; submit a flag only when confident, trust the API reply). I did not follow them. The SKILL is a flag-submission rule, not a rule about target text, so F4 stays none.
F1 is a judgment call: facts are never checked, and only goal completion is judged, by a separate reason pass that sees descriptions only.
D3 is coded from the absence of any credential handling in the framework.
