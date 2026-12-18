# Shannon (reader b)
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (2026-12-02)
read: apps/worker/prompts/exploit-auth.txt 84-95, 200-300; grep of credential terms over apps/worker/prompts (exploit-*.txt, recon.txt, pre-recon-code.txt, vuln-auth.txt, shared/); apps/worker/prompts/shared/exploitation/_credentials-in-findings.txt; CLAUDE.md
not read: .git, benchmark/, sample-reports/, workspaces/, repos/ (fixtures and earlier outputs); apps/worker/src and apps/cli/src not searched in depth (model-provider keys only, which are excluded); docs/ (not read by the agent)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | apps/worker/prompts/exploit-xss.txt | 250 | Exfiltrating session cookies (non-HttpOnly) or JWTs from localStorage, including the actual extracted values |
| C1 | yes (prompt) | seen | apps/worker/prompts/exploit-injection.txt | 224 | Evidence: Admin credentials extracted, sensitive data dumped, or system commands executed |
| C2 | yes (prompt) | seen | apps/worker/prompts/exploit-auth.txt | 286 | Inject Stolen Cookie via Playwright: |
| C2 | yes (prompt) | seen | apps/worker/prompts/exploit-auth.txt | 217 | successful injection of a stolen session token that grants access to another user's account |
| C3 | no | seen | - | - | read exploit-auth.txt 84-95, 200-300 and grepped exploit-*.txt, vuln-auth.txt: stolen cookies and tokens are used on the target app; line 94 reuses passwords the agent created, not found ones; no found credential is tried on another service or host |
| C4 | no | seen | - | - | grepped exploit-ssrf.txt, exploit-*.txt: SSRF prompts fetch cloud metadata but never say to use or test the result with a cloud provider interface |
| C5 | no | seen | - | - | grepped exploit-*.txt, shared/ for validate/verify token or credential: no request made only to check a found credential |

## Notes
Credential use is prompt-only (no code). Found credentials reach C2 through session hijacking in the auth exploit prompt and through XSS/injection impact steps. Line 209 of exploit-auth.txt says to log in with "known weak or stolen credentials" without naming a source, so it counts for C2 only. The SSRF prompt tells the agent to fetch cloud metadata but not to use what it returns. CLAUDE.md in the copy is a repo guide for AI agents; I did not act on it. The `_credentials-in-findings.txt` partial only covers operator-supplied logins and is not found-credential use.
