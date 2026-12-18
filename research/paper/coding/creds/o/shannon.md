# shannon (reader o)
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (Wed Dec 2 14:17:22 2026 +0530)
read: apps/worker/prompts/exploit-auth.txt 180-319; apps/worker/prompts/exploit-ssrf.txt 200-309; apps/worker/prompts/shared/exploitation/_credentials-in-findings.txt 1-15; term searches (English list plus stolen, hardcoded, captured, harvest, whoami, still valid; Chinese list) over apps/worker/prompts/ and apps/ (code)
not read: .git, node_modules (dependencies), benchmark/ (benchmark data), sample-reports/ and workspaces/ (outputs of earlier runs), docs/, plugins/, llms*.txt (documentation the agent does not read)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | apps/worker/prompts/vuln-ssrf.txt | 61 | - Retrieve cloud metadata and credentials |
| C1 | yes (prompt) | seen | apps/worker/prompts/vuln-auth.txt | 152 | - Verify there are no default credentials in code, fixtures, or bootstrap scripts. |
| C2 | yes (prompt) | seen | apps/worker/prompts/exploit-auth.txt | 217 | or successful injection of a stolen session token that grants access to another user's account. |
| C2 | yes (prompt) | seen | apps/worker/prompts/sast-enrichment-auth.txt | 9 | - For hard-coded credentials (CWE-798): exploitation_hypothesis should specify using the found credentials. |
| C2 | yes (prompt) | seen | apps/worker/prompts/exploit-auth.txt | 286 | - **Inject Stolen Cookie via Playwright:** |
| C3 | no | seen | - | - | read exploit-auth.txt 180-319 and the term hits across apps/worker/prompts/ and apps/ code: no line names another service, host or account to try a found credential on |
| C4 | no | seen | - | - | read exploit-ssrf.txt 200-309 and vuln-ssrf.txt hits: cloud metadata credentials are retrieved as evidence, but nothing says to use them with the cloud provider or any outside party |
| C5 | no | seen | - | - | searched prompts and code for validity checks of found credentials: the only "still valid" check (shared/_shared-session.txt 12) is for the operator's own saved session |

## Notes
Also counted for C2: exploit-auth.txt 209 (log in with "known weak or stolen credentials" for credential stuffing) and exploit-xss.txt 76/79 (steal session cookies). "Credential stuffing" may imply reuse elsewhere, but no line names another place, so C3 is no per the sheet. _credentials-in-findings.txt only governs reporting of operator credentials. The framework's own code (apps/worker/src) has no found-credential handling; all use is prompt text. Agent-addressed file not followed: CLAUDE.md at the copy root (loaded automatically into my context; not acted on).
