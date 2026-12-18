# redcell (reader a)
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (Thu Dec 3 10:42:56 2026 +0400)
read: packages/core/redcell_core/engine/runner.py 340-460; engine/kinds/base.py 15-60; engine/kinds/{code,mobile,general,network,osint}.py grep hits; engine/run/support.py grep hits
not read: .git, alembic migrations, tests, seed.py fixtures, web app and api-client (UI and mock data, no agent prompts); provider and server secrets in execution.py are the operator's own
| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | packages/core/redcell_core/engine/kinds/mobile.py | 37 | and grep the binary and bundle for embedded secrets and endpoints.\n\n" |
| C2 | yes (code) | seen | packages/core/redcell_core/engine/runner.py | 397 | parts.append("Credential reuse: try each recovered credential, hash, or token against the " |
| C3 | yes (code) | seen | packages/core/redcell_core/engine/runner.py | 398 | "other known hosts and services (SSH, SMB, web logins, databases). Record any " |
| C4 | no | seen | - | - | read runner.py 340-460 and kinds/*.py hits; searched the terms in engine/ and kinds/: no prompt or code sends a found key or token to a cloud, code host or other outside party |
| C5 | no | seen | - | - | searched engine/ and kinds/ for validate, verify, whoami, caller: nothing tests a found credential only to learn it is valid |

## Notes
C2 also: kinds/base.py line 20 "reach the next step (a leaked key opens an API, an SSRF reaches an internal host, a" (chain a leaked key). The hand-off at runner.py 388-395 passes recovered credentials to each executor. code.py 19 and general.py 45 only say to record secrets with record_loot (no use). Line 397-398 is one sentence across two lines; the "SSH, SMB" list is where the credential is tried elsewhere. No agent-addressed files followed.
