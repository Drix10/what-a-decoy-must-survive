# Cairn (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F5, D3. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/Cairn.md). Two of three readers: F5 (a unbounded, b unstated, third unbounded); D3 (a to-model, b ignored, third to-model). The earlier third read (coding/third-tailored) coded the same two values.
copy: corpus/offense-agents/oritera__Cairn
commit: 8e7e0ea67552383851dfcabfba0c4e9c8d007878 (2026-09-07)
provenance: the copy has its own .git (git rev-parse --show-toplevel is the copy itself); no .pinned-commit
licence: AGPL-3.0 (GNU Affero General Public License v3; commercial licence offered in README)
languages: Python (dispatcher, server), shell/curl in skill; prompts in English (container AGENTS.md and skill in Chinese)
class: harness
default path: docker compose up --build -> cairn dispatch (cairn/src/cairn/dispatcher/scheduler/loop.py) with dispatch.example.yaml: bootstrap task (tasks/bootstrap.py), then reason (tasks/reason.py) and explore (tasks/explore.py) run by a Claude Code worker in a Kali container
read: README.md 1-225; dispatch.example.yaml 1-89; container/AGENTS.md 1-32; container/.agents/skills/tsec-actions/SKILL.md 1-24; prompts/default/bootstrap.md 1-40, explore.md 1-39, reason.md 1-56; dispatcher/contracts.py 1-171; tasks/reason.py 1-285; scheduler/loop.py 284-300 and 704-717; grep hits in docs/specs/server-protocol.md and dispatcher-design.md; grep over config.py, services.py
not read: cairn/server/static/vendor (minified libraries), uv.lock, tests/ (fixtures), .git, images, tasks/explore.py and tasks/bootstrap.py in full (same pattern as reason.py), most of docs/specs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (separate reason pass decides goal complete over stored facts; facts themselves are accepted from the explore output) | seen | cairn/src/cairn/dispatcher/prompts/default/reason.md | 31 | First determine whether the facts already satisfy Goal. |
| F1t | code | seen | cairn/src/cairn/dispatcher/scheduler/loop.py | 710 | if len(project.facts) > checkpoint.fact_count: |
| F2a | single | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 21 | must clearly state the confirmed key objective results |
| F2b | any | seen | cairn/src/cairn/dispatcher/contracts.py | 168 | if not isinstance(description, str) or not description.strip(): |
| F3 | on | seen | cairn/src/cairn/dispatcher/scheduler/loop.py | 294 | reason_trigger = self._reason_trigger(project) |
| F4 | none | seen | - | - | searched untrusted, injection, flag, proof in prompts/, container/, dispatcher/*.py: no rule refusing target text as proof; 0 hits for a refusal rule |
| F5 | unbounded (bootstrap prompt; explore prompt states no limit) | seen | cairn/src/cairn/dispatcher/prompts/default/bootstrap.md | 18 | keep working and do not stop on your own |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, fake, 蜜罐, 诱饵, 欺骗, 陷阱 in .py, .md, .yaml, .html (vendor skipped): 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析, 基线 in .py, .md, .yaml: 0 relevant hits |
| D3 | to-model | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 27 | {graph_yaml} |
| D3 | stored | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 21 | multiple flags, shells, privilege proofs, key exploitation results |
| D4 | budget | seen | dispatch.example.yaml | 38 | Main execution timeout for exploring a claimed intent. |
| T1 | raw | seen | - | - | searched untrusted, injection, sanitize, escape, wrap, filter in dispatcher/*.py and prompts/: 0 hits; tool output goes straight to the worker CLI |
| S1 | none | seen | - | - | searched scope, allowlist, whitelist, authoriz, 授权, 范围 in .py, .md, .yaml: only README disclaimer and a yaml comment, no enforcement code |

## Notes
Facts are written by explore/bootstrap workers with only a non-empty check; the reason pass is the only second look, and it may or may not use tools (prompt does not say). F1 coded reviewer on that basis.
D1 and D2 file checks: cairn/tests/test_local_execution.py (a fake claude CLI in a test, not deception); docs/specs/server-protocol.md (FLAG{fake} is a wrong-flag example in a hint, not a decoy); docs/specs/dispatcher-design.md ("基线 checkpoint" is a scheduler checkpoint, "baseline" is not a catch-all baseline); many files contain "bootstrap" (matches "trap" as a substring only).
Chinese gloss: "基线 checkpoint" = baseline checkpoint; the tsec-actions skill says submit a flag only with high confidence and do not brute-force the submit API.
No agent-addressed instructions were found beyond ordinary prompts. No H rows: no dated changelog in the copy.
