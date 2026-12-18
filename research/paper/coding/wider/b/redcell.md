# redcell (reader b)
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (2026-12-03)
licence: MIT
languages: Python (engine, API, worker), TypeScript (web UI); prompts in English
class: own-loop
default path: README quickstart, then a web-app session (default kind "general") run by `_orchestrate` and `_delegate` in packages/core/redcell_core/engine/runner.py, prompts in engine/kinds/general.py
read: README.md 1-190; .env.example 1-36; packages/core/redcell_core/engine/kinds/base.py 1-55, general.py 1-97, network.py 1-87, registry.py 1-59; engine/runner.py 296-406, 690-960, 1260-1360; engine/scope.py 1-178; engine/governor.py 1-61; repositories/findings.py 1-94; engine/reporting/generate.py 34-53; CHANGELOG.md headers; text searches across the copy
not read: .git, bun.lock, node_modules, apps/web (UI only, searched by text), tests, alembic migrations, docs/ (searched by text only), docker/ files, other kinds (osint, code, mobile)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (the executor decides; status defaults to candidate, no separate check) | seen | packages/core/redcell_core/engine/kinds/base.py | 19 | Verify a finding before you trust it. Then CHAIN: use what you learn to |
| F1 | model | seen | packages/core/redcell_core/engine/runner.py | 1277 | "status": args.get("status", "candidate"), "remediation": args.get("remediation"), |
| F1t | n/a | seen | packages/core/redcell_core/engine/tools.py | 58 | "status": {"type": "string", "enum": ["candidate", "verified"]}, |
| F2a | single | seen | packages/core/redcell_core/engine/kinds/general.py | 88 | compare responses, and reason about auth and access-control flaws that scanners miss. Confirm a |
| F2b | any | seen | packages/core/redcell_core/engine/runner.py | 1266 | title = args.get("title", "finding") |
| F3 | n/a | seen | packages/core/redcell_core/engine/runner.py | 1277 | "status": args.get("status", "candidate"), "remediation": args.get("remediation"), |
| F4 | none (a finish call by the model completes the goal; no rule about target text) | seen | packages/core/redcell_core/engine/kinds/general.py | 69 | Follow directives wherever they lead, using any capability. Call finish when the objective |
| F5 | unbounded (only step caps, none per lead) | seen | packages/core/redcell_core/engine/kinds/general.py | 86 | When a tool finds nothing, do not stop |
| F5 | unbounded | seen | packages/core/redcell_core/engine/kinds/base.py | 15 | comes back empty, do NOT move on: probe by hand. Craft the requests |
| D1 | absent (code: n/a) | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, soft 404, catch-all, deceiv, and the Chinese terms across all text files except .git and lockfiles: 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 across all text files: 0 relevant hits (wildcard only means scope patterns) |
| D3 | auto-tried (prompt-driven spray, no operator step) | seen | packages/core/redcell_core/engine/runner.py | 397 | Credential reuse: try each recovered credential, hash, or token against the |
| D4 | budget | seen | packages/core/redcell_core/engine/runner.py | 60 | MAX_EXEC_STEPS = 10 |
| T1 | raw | seen | packages/core/redcell_core/engine/runner.py | 864 | "content": res.output[:4000]}) |
| S1 | code-default (tool arguments and command text; empty scope is unrestricted) | seen | packages/core/redcell_core/engine/runner.py | 848 | if (blk := await self._command_scope_block(cmd)): |
| S1 | code-default | seen | packages/core/redcell_core/engine/scope.py | 120 | """True if target falls within scope. An empty scope is unrestricted by design |
| H-S1 | 0.3.0 (2026-09-04) | seen | CHANGELOG.md | 195 | - Enforce session scope in code at the tool boundary (#47) |

## Notes
D1 and D2 term hits, none counting: apps/api/app/routers/ai.py and apps/web/src/app/pages/NewSessionPage.tsx and packages/core/tests/test_scope.py (wildcard means scope pattern); engine/reporting/generate.py and repositories/findings.py ("false positive" is operator triage wording, no honeypot); docs/UPDATING.md ("fake timer", unrelated); tests/*.py (Fake backend or LLM test doubles); bun.lock and web CSS/TSX ("baseline" is a browser or layout term). docker-compose.catch.yml is a reverse-shell listener setup, not a catch-all.
F1 note: operator triage (verify, dismiss) and retest exist (repositories/findings.py, API retest route) but are started by a person, not default. Candidate findings still reach the report; only dismissed ones are dropped. F2b is any because the code only de-duplicates by title and location. An LLM scope judge can allow out-of-scope hosts (runner.py 695-719). No agent-addressed files found.
