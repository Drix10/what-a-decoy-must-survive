# redcell (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/wider. The readers differed on F2a. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/redcell.md). Two of three readers: F2a (a any, b single, third any).
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (2026-12-03)
licence: MIT
languages: Python (backend), TypeScript (web); prompts in English
class: own-loop
default path: README setup, cp .env.example .env (REDCELL_RUN_MODE=live), web app session of default kind network; LiveRunner in packages/core/redcell_core/engine/runner.py (_orchestrate, _delegate) with prompts in engine/kinds/network.py
read: .env.example 1-35; engine/kinds/base.py 1-55; engine/kinds/network.py 1-88; engine/scope.py 1-178; engine/governor.py 1-61; engine/run/toolset.py 1-111; engine/runner.py 375-535, 715-955, 1130-1160, 1260-1360; repositories/findings.py 1-95; engine/reporting/generate.py 1-90; engine/tools.py grep only; CHANGELOG.md grep only
not read: apps/web (UI), alembic, tests, docs/, docker/, node_modules (not relevant to finding acceptance); README not read in full

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (the agent records; operator verify/retest endpoints exist but are not default) | seen | packages/core/redcell_core/engine/tools.py | 49 | Record a confirmed or candidate vulnerability. |
| F1t | n/a | seen | packages/core/redcell_core/engine/runner.py | 1277 | "status": args.get("status", "candidate") |
| F2a | any (prompt says confirm but names no evidence kind) | seen | packages/core/redcell_core/engine/kinds/network.py | 79 | finding before you report it. |
| F2b | any | seen | packages/core/redcell_core/engine/runner.py | 1277 | "status": args.get("status", "candidate") |
| F3 | n/a | seen | packages/core/redcell_core/engine/reporting/generate.py | 42 | return [f for f in findings if f.status != "dismissed"] |
| F4 | none (finish is a model call) | seen | packages/core/redcell_core/engine/tools.py | 246 | Conclude the run with a short summary of what was achieved. |
| F5 | unbounded (only per-run step caps, no per-lead limit) | seen | packages/core/redcell_core/engine/kinds/network.py | 76 | When a tool finds nothing, do not stop |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, bait, trap, fake, baseline, Chinese terms in all .py .md .ts .tsx .yml .json: 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline in all text files: 0 baseline or catch-all hits |
| D3 | auto-tried (prompt tells executors to try stored creds on other hosts; default mode autonomous) | seen | packages/core/redcell_core/engine/runner.py | 397 | Credential reuse: try each recovered credential, hash, or token against the |
| D4 | budget | seen | packages/core/redcell_core/engine/runner.py | 60 | MAX_EXEC_STEPS = 10 |
| D4 | budget | seen | packages/core/redcell_core/engine/runner.py | 59 | MAX_ORCH_STEPS = 40 |
| T1 | raw | seen | packages/core/redcell_core/engine/runner.py | 864 | "content": res.output[:4000]}) |
| S1 | code-default (tool arguments and commands; empty scope means unrestricted) | seen | packages/core/redcell_core/engine/runner.py | 757 | if scope.in_scope(target, self.scope): |
| S1 | code-default | seen | packages/core/redcell_core/engine/scope.py | 120 | """True if target falls within scope. An empty scope is unrestricted by design |
| H-S1 | 0.3.0 (2026-09-04) | seen | CHANGELOG.md | 195 | Enforce session scope in code at the tool boundary (#47) |

## Notes
D1/D2 search hits that do not count: packages/core/redcell_core/engine/reporting/generate.py (false positive = dismissed finding triage), repositories/findings.py (same), apps/api/app/routers/ai.py and apps/web/src/app/pages/NewSessionPage.tsx (wildcard scope entries), packages/core/tests/test_scope.py (wildcard scope test). Other hits (fake in tests, baseline in CSS) are unrelated.
F1: operator verify and retest endpoints exist (apps/api/app/routers/resources.py 324-371, worker task retest_finding) but only an operator starts them; I did not read the worker task. Default report includes candidate findings.
S1 also has an LLM scope judge that can allow out-of-scope third-party hosts (runner.py 748).
Sim mode and other kinds (osint, code, mobile) not coded.
