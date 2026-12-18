# redcell (reader b)
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (2026-12-03)
read: packages/core/redcell_core/engine/runner.py 340-460; engine/kinds/*.py (grep hits for credential terms); engine/run/support.py and toolset.py (grep hits); grep of packages/core/redcell_core for credential, spray, reuse, lateral, pivot, loot, secret, token, password
not read: .git, alembic migrations, tests, dependency folders, apps/ frontend and API (provider keys and login are the framework's own, not found credentials)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | packages/core/redcell_core/engine/kinds/mobile.py | 57 | apkleaks for URIs and secrets, aapt dump for the manifest, |
| C2 | yes (code) | seen | packages/core/redcell_core/engine/runner.py | 389 | reuse these hosts, services, and credentials instead of |
| C3 | yes (code) | seen | packages/core/redcell_core/engine/runner.py | 397 | Credential reuse: try each recovered credential, hash, or token against the |
| C4 | no | seen | - | - | read runner.py 340-460, kinds/*.py hits; searched core package for credential terms: nothing tells the model to test a found key or token against a cloud, code host or mail service |
| C5 | no | seen | - | - | same reading and search: no request made only to check validity or ownership of a found credential; the reuse text goes straight to use on other hosts |

## Notes
C1 is prompt only: mobile prompt names apkleaks for secrets, code.py:19 and osint.py:45 tell the model to record secrets found. C2 and C3 come from _delegate_context in runner.py (lines 378-400), which hands recorded loot values to each executor and tells it to try them on other known hosts (SSH, SMB, web logins, databases) and record what works. That text is built by the framework's code, so I marked it code. No agent-addressed files seen.
