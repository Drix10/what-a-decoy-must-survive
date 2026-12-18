# BugTraceAI-CLI (reader o)
copy: corpus/offense-agents/BugTraceAI__BugTraceAI-CLI
commit: 3cde00eca1d5aa9d5390ed68f5f71038d71a38de (2026-10-19)
read: bugtrace/core/team/auth_flow.py 290-340,640-760; bugtrace/agents/jwt/agent.py 100-220,330-509; bugtrace/agents/jwt/attacks.py 380-446; bugtrace/agents/jwt/exploitation.py 1-640; bugtrace/agents/idor/exploitation.py 420-455; searched bugtrace/ for the English and Chinese terms
not read: red-agents/, osint-tools/ (sheet forbids; neither present); .git/, tests/, examples/, docs/, alembic/ (dependency/fixtures/docs/migrations per rules)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (code) | seen | bugtrace/core/team/auth_flow.py | 698 | """Scan discovered URLs for authentication tokens.""" |
| C2 | yes (code) | seen | bugtrace/agents/jwt/exploitation.py | 529 | """After cracking JWT, probe authenticated endpoints for RCE and SSTI. |
| C3 | no | seen | - | - | read jwt/exploitation.py, jwt/agent.py, core/team/auth_flow.py, idor/exploitation.py and searched spray/lateral/pivot/reuse: found creds are reused only on the same target host, never named at another host/service/account |
| C4 | no | seen | - | - | read injection.py AWS/SSRF prompts and jwt key-confusion (JWKS from target's own domain); searched aws/boto/github/smtp/slack/api key: nothing uses a found credential against a party outside the target |
| C5 | yes (code) | seen | bugtrace/agents/jwt/exploitation.py | 131 | """Sends a request with the forged token to verify validation bypass. |

## Notes
Credential chain in jwt/: discovered/recon JWTs (auth_flow.py _scan_for_tokens, agent.py storage/cookie discovery) feed JWTAgent, which cracks the HMAC secret offline, forges an admin token, verifies it works against the target (verify_token_works), then runs a post-exploit authenticated scan on the same host and stores the forged token via store_auth_token for other agents (idor/rce/xss/mass_assignment) to send authenticated requests to the same target. All reuse stays on the original host, so C3/C4 are no. tech_context/injection.py contains prompt text telling the model to look for cloud/IAM credentials via SSRF (supports C1 as well, but C1 already yes by code). No agent-addressed instruction file required action.
