# redcell (reader c)
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (Thu Dec 3 10:42:56 2026 +0400)
licence: MIT
languages: Python (api, core), TypeScript (web); prompts in English
class: own-loop
default path: web app session, live mode, orchestrator and executor prompts of the default kind (DEFAULT_KIND = "general") in packages/core/redcell_core/engine/kinds/general.py and kinds/base.py
read: packages/core/redcell_core/engine/kinds/base.py 10-30; kinds/general.py 36-92; kinds/network.py 32-38, 74-84; kinds/registry.py 10, 55-59; tools.py 45-75; grep of engine/ for evidence terms
not read: .git (history), apps/web, tests, alembic (not prompts); this is a third read of F2a only, so no other variables were coded

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | any | seen | packages/core/redcell_core/engine/kinds/base.py | 19 | Verify a finding before you trust it. |
| F2a | any | seen | packages/core/redcell_core/engine/kinds/general.py | 89 | finding before you report it. |
| F2a | any | seen | packages/core/redcell_core/engine/tools.py | 58 | "status": {"type": "string", "enum": ["candidate", "verified"]}, |

## Notes
F2a: the prompts say "Verify a finding before you trust it" (TRADECRAFT, shared by all kinds) and "Confirm a finding before you report it" (general.py executor prompt, line 88-89, split over two lines). Neither names any kind of evidence. record_finding accepts status "candidate" and the model may leave status out (only title, severity, location required).
Rejected single: its definition lists "one response: a status code, reflected marker, error text, version match, or a delay"; the prompts name none of these, only the bare word verify/confirm.
Rejected repeat: needs "the same request must reproduce"; no prompt says to re-run. Rejected control: needs "a baseline or a negative control request"; "compare responses" (general.py line 88) is about hunting flaws, not a condition for accepting a finding. Rejected independent: needs "a fresh session, second identity, separate agent, or out-of-band signal"; none asked.
Borderline: a reader who counts "verify/confirm" as asking for one response would code single. I coded any because the definition says "nothing asked" when no evidence type is given.
No agent-addressed files followed.
