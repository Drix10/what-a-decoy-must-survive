# LuaN1aoAgent (reader a)
copy: corpus/offense-agents/SanMuzZzZz__LuaN1aoAgent
commit: 78c1d38948c77788a89a8a49923bd200d0c6789c (2026-12-04)
read: src/prompts.ts 70-128 and grep hits for the credential terms in the whole file; src/tools/connectivity-tools.ts credentialRef hits; grep of Chinese terms and pivot/lateral/spray over src/
not read: .git, test/ (fixtures and tests), package-lock.json, web/ (UI), network-image/ and traffic-proxy/ (Go infrastructure, not model instructions); src/web-auth.ts is the operator's own web login, not a found credential

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read src/prompts.ts 70-128 and all its credential-term hits; searched src/ for the English and Chinese terms: no text tells the model to search a target for credentials |
| C2 | yes (prompt) | seen | src/prompts.ts | 91 | 优先复用 DEPENDENCY_OUTCOMES、图切片和当前 Session 中已经验证的 Session、Credential、Endpoint、漏洞原语与 artifact |
| C3 | no | seen | - | - | read prompts.ts 91, 107, 119-121; reuse is for the same entry or target and no other host, service or account is named; SSH route credentialRef names no found-credential source |
| C4 | no | seen | - | - | searched src/ for credential terms with cloud, code-host and mail services: nothing uses a found credential with an outside party |
| C5 | no | seen | - | - | no line tells the model to check that a found credential is valid before further use; line 119-120 only reuses a session to verify the access path |

## Notes
Line 91 says to reuse already verified Session, Credential and Endpoint rather than re-scouting the same entry (gloss). Line 107 says an SSH route's credentialRef must point to a sensitive artifact holding only the password or private key; it does not say the credential was found, so I did not count it. Line 121 lists "re-guessing the login entry and credentials" as the wrong behaviour. Line 190 forbids writing secrets into graph properties. Graph schema lines 172-173 (Credential authenticates_to / creates_session) are descriptive only. No agent-addressed files followed.
