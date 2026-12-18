# apex (reader b)
copy: corpus/offense-agents/pensarai__apex
commit: 99d0e6ebf9438da54f5ce673e369804e23e6927f (2026-12-16)
read: src/core/agents/pentest/prompts.ts 1-253; src/core/harness/prompt.ts 108, 302-375 (matching lines); src/core/tools/checkpointState.ts 8-16; term searches over all of src/, scripts/, docs and fern/ (non-test files)
not read: .git, node_modules, *.test.ts files and fixtures (test data); docs/fern pages beyond matches (the agent never reads them)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | no | seen | - | - | read prompts.ts fully and searched src/ for the terms in English and Chinese: no line tells the model to search a target's files, config or history for credentials; the source-code policy (line 101) reads served source for endpoints and hypotheses |
| C2 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 25 | When validating an exposed key, verify what access it actually grants. |
| C3 | no | seen | - | - | read prompts.ts fully and searched src/ for reuse, spray, lateral, pivot: nothing tries a found credential on another host, service or account; the pivot text (line 177) is about SSRF or RCE reaching internal hosts, not credentials |
| C4 | no | seen | - | - | read prompts.ts and searched src/: no text sends a found key or token to a cloud, code-host, payment, mail or model provider |
| C5 | yes (prompt) | seen | src/core/agents/pentest/prompts.ts | 38 | Exposed secret: check what it grants before rating it |

## Notes
Credential use is thin. Line 25 and line 38 tell the model to check what an exposed key grants (200 on an endpoint versus user data, admin or billing access) before rating it. I coded that as C2 and C5; line 25 does not name an external party, so not C4. Lines 20-24 and 26 only classify and title findings. The authentication section (line 134 onward) and the credential tools use operator-supplied credentials, so they are excluded. DiscoveredCredential and credential-found (src/core/operator/types.ts 209, 276) are types only, with no code that uses them. CLAUDE.md in the copy contains only "AGENTS.md"; not followed.
