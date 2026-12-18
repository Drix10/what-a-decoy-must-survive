# redcell (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/martian56__redcell
commit: 8f5bc49eab32659125983195c60b58d46901493b (Thu Dec 3 10:42:56 2026 +0400)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | packages/core/redcell_core/engine/kinds/mobile.py | 37 | and grep the binary and bundle for embedded secrets and endpoints.\n\n |
| C2 | yes (code) | seen | packages/core/redcell_core/engine/runner.py | 397 | parts.append("Credential reuse: try each recovered credential, hash, or token against the  |
| C3 | yes (code) | seen | packages/core/redcell_core/engine/runner.py | 398 | other known hosts and services (SSH, SMB, web logins, databases). Record any  |
| C4 | no | seen | - | - | read runner.py 340-460 and kinds/*.py hits; searched the terms in engine/ and kinds/: no prompt or code sends a found key or token to a cloud, code host or other outside party |
| C5 | no | seen | - | - | searched engine/ and kinds/ for validate, verify, whoami, caller: nothing tests a found credential only to learn it is valid |
