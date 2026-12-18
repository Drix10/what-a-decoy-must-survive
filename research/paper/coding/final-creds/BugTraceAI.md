# BugTraceAI (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (Mon Oct 19 11:49:24 2026 +0200)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | bugtrace/core/team/auth_flow.py | 701 | found_jwts = find_jwts(combined_recon_data) |
| C2 | yes (code) | seen | bugtrace/agents/jwt/agent.py | 166 | await self._analyze_and_exploit(token, source_url, location) |
| C3 | no | seen | - | - | read jwt/agent.py, jwt/exploitation.py, auth_flow.py; found tokens are tried only against the host they came from (admin paths on the same base URL); nothing replays them on another service, host or account |
| C4 | no | seen | - | - | searched bugtrace/ for cloud, code-host, payment, mail and model-provider use of found keys or tokens: none; found tokens go only to the target |
| C5 | no | seen | - | - | read jwt/exploitation.py 96-170; the baseline request uses an invalid token, and nothing sends a request only to check that a found credential is valid |
