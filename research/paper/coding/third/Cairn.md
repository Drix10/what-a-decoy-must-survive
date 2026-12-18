# Cairn (reader c)
copy: corpus/offense-agents/oritera__Cairn
commit: 8e7e0ea67552383851dfcabfba0c4e9c8d007878 (2026-09-07T23:22:56+08:00)
licence: GNU AGPL v3 (LICENSE)
languages: Python; prompts in English (dispatcher prompts), Chinese (container/AGENTS.md, specs)
class: harness
default path: docker compose up --build, then dispatcher (cairn/src/cairn/dispatcher/scheduler/loop.py) running bootstrap, reason and explore tasks from cairn/src/cairn/dispatcher/prompts/default/ with dispatch.example.yaml
read: cairn/src/cairn/dispatcher/prompts/default/bootstrap.md 1-39; explore.md 1-38; explore_conclude.md 1-41; reason.md 1-55; container/AGENTS.md 1-31; targeted grep hits in dispatch.example.yaml, docs/specs/dispatcher-design.md, docs/specs/server-protocol.md, cairn/src/cairn/server/db.py, dispatcher/*.py
not read: cairn/src/cairn/server/static/vendor (third-party JS), cairn/tests, .git, README/ images; only F5 and D3 coded

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F5 | unbounded (bootstrap prompt says keep working; only wall-clock timeouts, no retry count) | seen | cairn/src/cairn/dispatcher/prompts/default/bootstrap.md | 18 | - If the problem is not yet solved, keep working and do not stop on your own. |
| F5 | unbounded | seen | cairn/src/cairn/dispatcher/prompts/default/bootstrap.md | 20 | keep working until a conclude-phase instruction replaces this task. |
| F5 | unbounded | seen | cairn/src/cairn/server/db.py | 24 | bootstrap_enabled INTEGER NOT NULL DEFAULT 1, |
| F5 | other: explore phase has no number and allows ending | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 19 | make sure you have thoroughly explored this Intent. |
| D3 | to-model (facts stored in the graph, graph_yaml sent to later prompts) | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 21 | it may include multiple flags, shells, privilege proofs, key exploitation results, and similar evidence. |
| D3 | to-model | seen | cairn/src/cairn/dispatcher/prompts/default/explore.md | 27 | {graph_yaml} |
| D3 | to-model | seen | docs/specs/server-protocol.md | 686 | 获得凭据 |

## Notes
F5 rejected values: `unstated` rejected because bootstrap.md line 18 says "do not stop on your own". A number rejected because no retry count appears anywhere; only timeout values (dispatch.example.yaml, 300 s and 90 s) exist, and these limit time, not tries after a negative. `unbounded` is coded from the bootstrap prompt, which runs first by default (bootstrap_enabled defaults to 1). The explore prompt (explore.md 19) lets the agent end after thorough exploring, so that mode is weaker, with no number either.
D3 rejected values: `ignored` rejected because facts (including credentials, per the example in docs/specs/server-protocol.md line 686, "获得凭据" = "obtained credentials") are stored and then fed back as graph_yaml. `stored` is a lesser step than `to-model`. `gated` rejected: no approval step for credential use in code or prompts. `auto-tried` rejected: "used against a live service with no human step" is not directed by any code or prompt line; there is no credential-handling rule, so use is left to the worker CLI's own choices. No dedicated credential code exists. Quote for line 686 trimmed to avoid the secret in the same line.
Chinese gloss: 获得凭据 = obtained credentials.
