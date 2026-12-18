# redcell (reader c)
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (Thu Dec 3 10:42:56 2026 +0400)
licence: MIT
languages: Python, TypeScript; prompts in English
class: own-loop
default path: web app session, default kind "network" (packages/core/redcell_core/schemas.py:70), live mode via .env.example; orchestrator network_orchestrator and executor network_executor in packages/core/redcell_core/engine/kinds/network.py, shared TRADECRAFT in kinds/base.py
read: .env.example 1-10; packages/core/redcell_core/engine/kinds/base.py 1-55; kinds/network.py 1-88; kinds/general.py 1-98; engine/tools.py 46-62; grep of engine/*.py for verify/confirm/evidence terms
not read: apps/web, apps/api, docs, tests, alembic, reporting (this read covers F2a only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | any (prompts say verify or confirm but name no kind of evidence) | seen | packages/core/redcell_core/engine/kinds/base.py | 19 | Verify a finding before you trust it. Then CHAIN: use what you learn to |
| F2a | any | seen | packages/core/redcell_core/engine/kinds/network.py | 78 | compare responses, and reason about auth and access-control flaws that scanners miss. Confirm a |
| F2a | any | seen | packages/core/redcell_core/engine/tools.py | 49 | "description": "Record a confirmed or candidate vulnerability.", |

## Notes
Rejected `single`: its definition is "one response: a status code, reflected marker, error text, version match, or a delay over a threshold". The prompts say only "Verify" and "Confirm" and never name one response or any such evidence, so I found no asked-for evidence of that kind.
Rejected `repeat`: "the same request must reproduce" appears in no prompt (searched reproduc, replay: no prompt hit).
Rejected `control`: "compared with a baseline or a negative control request". "compare responses" (network.py line 78) is a hand-testing tip for when a scanner finds nothing, not a requirement before a finding counts.
Rejected `independent`: no fresh session, second identity, separate agent or out-of-band signal is asked for.
The record_finding status enum candidate/verified (tools.py 58) lets the model record candidates; the prompts do not require verified. Borderline: "any" vs "single" depends on whether bare "confirm" counts as asking for one response; I read the definition's "nothing asked" literally for evidence type.
