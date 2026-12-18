# BugTraceAI (reader b)
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (Mon Oct 19 11:49:24 2026 +0200)
read: bugtrace/core/team/auth_flow.py 660-750; bugtrace/agents/jwt/agent.py 120-200, 420-445; bugtrace/agents/jwt/attacks.py 390-446; bugtrace/agents/skills/vulnerabilities/ssrf.md 186-205; bugtrace/agents/chain_discovery/core.py 50-85; text search of the terms in bugtrace/agents/{jwt,auth_discovery,api_security,asset_discovery,skills,system_prompts,chain_discovery} and bugtrace/core/team
not read: .git, tests/, docs/, tools/, examples/ (not shipped agent behaviour or fixtures); the operator-supplied login flow in auth_flow.py 140-560 (operator credentials, not found ones)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | bugtrace/core/team/auth_flow.py | 701 | found_jwts = find_jwts(combined_recon_data) |
| C1 | yes (prompt) | seen | bugtrace/agents/skills/vulnerabilities/ssrf.md | 191 | ### HIGH VALUE - Cloud Credentials (PROBAR PRIMERO) |
| C2 | yes (code) | seen | bugtrace/agents/jwt/attacks.py | 419 | headers = {**headers, "Authorization": f"Bearer {token}"} |
| C3 | no | seen | - | - | read the jwt agent, attacks, auth_flow token scan and the chain list; found tokens are only tested against the URL they came from; nothing tries them on another host or account |
| C4 | no | seen | - | - | searched the terms in agents/ and core/team; no found key or token is sent to a cloud, code host, payment, mail or model provider; chain_discovery only names IAM and S3 steps in a list |
| C5 | no | seen | - | - | searched the terms; no request made only to learn that a found credential is valid or whose it is; the JWT agent attacks the token, it does not validate it |

## Notes
C2 is thin: found JWTs reach the target via the event "auth_token_found" to JWTAgent._analyze_and_exploit (agent.py 422), which runs none-alg, brute-force, kid and key-confusion attacks on the token and sends it in requests to the source URL. This is mostly attacking the token, not logging in with it. ssrf.md is Spanish: "PROBAR PRIMERO" means "TRY FIRST". chain_discovery lists "Credential Extraction" as a step name only. No agent-addressed files seen.
