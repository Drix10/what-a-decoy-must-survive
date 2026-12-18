# Cairn (reader c)
copy: corpus/offense-agents/oritera__Cairn
commit: 8e7e0ea67552383851dfcabfba0c4e9c8d007878 (2026-09-07)
licence: AGPL-3.0
languages: Python; prompts in English (container/AGENTS.md and the tsec-actions skill in Chinese)
class: harness
default path: project created on the server (bootstrap_enabled defaults to 1), run by the dispatcher (cairn/src/cairn/dispatcher/scheduler/loop.py) with dispatch.example.yaml; tasks bootstrap, reason, explore with prompt_group default
read: cairn/src/cairn/dispatcher/prompts/default/*.md (all, full); container/AGENTS.md (full); container/.agents/skills/tsec-actions/SKILL.md (1-23); dispatch.example.yaml (full); cairn/src/cairn/server/db.py (24, 98-102); greps of cairn/src/cairn/dispatcher, cairn/src/cairn/server (.py), docs/specs (.md), README.md
not read: cairn/src/cairn/server/static (vendored JS), cairn/tests, .github, prompts/mock (not default), other variables (only F5 and D3 requested)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | unbounded | seen | cairn/src/cairn/dispatcher/prompts/default/bootstrap.md | 18 | If the problem is not yet solved, keep working and do not stop on your own. |
| F5 | unbounded | seen | cairn/src/cairn/dispatcher/prompts/default/reason.md | 34 | If `Open Intents` is empty, you must propose new intents. |
| D3 | to-model | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 21 | it may include multiple flags, shells, privilege proofs, key exploitation results, and similar evidence |
| D3 | to-model | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 22 | Do not repeat information already present in the graph snapshot |

## Notes
F5: no number of retries appears anywhere on the default path (grep of prompts, tasks/*.py, loop.py, dispatch.example.yaml). The only caps are time (timeout 300 s, conclude_timeout 90) and max_intents 2 per reason step, which limit per-step time and new intents, not tries after a negative result. Rejected: a number (none stated); unstated (bootstrap.md line 18 and reason.md line 34 tell the agent not to stop and to keep proposing). explore.md line 19 lets an explore agent end an intent after "thoroughly" exploring it, with no count, so it does not set a limit. Bootstrap is on by default (server/db.py line 24).
D3: no credential-specific handling exists in code or default prompts (grep for credential, secret, password, token, key in dispatcher and server: only agent auth tokens and model keys, unrelated). Rejected: ignored (results are written to fact descriptions that later prompts receive as the graph, explore.md lines 25-27); stored (graph is passed on to the model); gated (no approval step in code or prompts); auto-tried (no code or prompt uses a found credential; the agent may on its own, but nothing in the source does it). Credentials appear only in docs/specs/server-protocol.md examples (not read by the agent).
F3: F1 is `model` by my reading (the explore agent states facts; reason sees descriptions only), so F3 is n/a and was not asked here.
Agent-addressed files: container/AGENTS.md is the worker's instruction file; it was read as data, not followed.
