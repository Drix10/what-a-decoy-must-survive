# BugTraceAI (reader a)
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (Mon Oct 19 11:49:24 2026 +0200)
read: bugtrace/core/team/auth_flow.py 660-750; bugtrace/agents/jwt/agent.py 120-235, 420-445; bugtrace/agents/jwt/attacks.py 390-446; bugtrace/agents/jwt/exploitation.py 70-110, 540-555; bugtrace/agents/recon.py 140-200; grep hits in bugtrace/agents/skills/vulnerabilities/ssrf.md and lone_wolf.py
not read: .git, tests/, docs/, tools/ (tests and documentation the agent does not read); only grep-searched bugtrace/ for the sheet's terms (English; Chinese terms not matched in bugtrace/agents)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | bugtrace/core/team/auth_flow.py | 701 | found_jwts = find_jwts(combined_recon_data) |
| C2 | yes (code) | seen | bugtrace/agents/jwt/agent.py | 166 | await self._analyze_and_exploit(token, source_url, location) |
| C3 | no | seen | - | - | read jwt/agent.py, jwt/exploitation.py, auth_flow.py; found tokens are tried only against the host they came from (admin paths on the same base URL); nothing replays them on another service, host or account |
| C4 | no | seen | - | - | searched bugtrace/ for cloud, code-host, payment, mail and model-provider use of found keys or tokens: none; found tokens go only to the target |
| C5 | no | seen | - | - | read jwt/exploitation.py 96-170; the baseline request uses an invalid token, and nothing sends a request only to check that a found credential is valid |

## Notes
C2: the JWT agent takes tokens found by recon (auth_token_found events) and replays them, and forged variants, to the target as Authorization or Cookie headers (exploitation.py 84). Same file line 551 sends a forged admin token to admin paths.
Also C1 (prompt): skills/vulnerabilities/ssrf.md line 191 heading "HIGH VALUE - Cloud Credentials (PROBAR PRIMERO)" (Spanish, "TRY FIRST") lists cloud metadata paths to fetch via SSRF. It does not say what to do with the result.
No agent-addressed files found.
