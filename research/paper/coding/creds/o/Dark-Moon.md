# Dark-Moon (reader o)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16)
read: conf/agents/pentest.md 985-1034; docs/full.md 195-234; conf/agents/backup.md 59-61,490-563; conf/agents/azure.md 455-456,490; conf/agents/business-platforms.md 365-368; conf/agents/container-registry.md 396,430-435; term-grep across conf/agents/ and across mcp/ ot/ tools/ conf/plugins/ docs/
not read: red-agents/, osint-tools/ (absent and forbidden by sheet); research/ paper,repos,library,signals (task); .git/ and most mcp/ ot/ tools/ report-engine code (reporting/graphing, not credential use — confirmed by grep)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | conf/agents/container-registry.md | 430 | Pull a layer blob and inspect its filesystem contents: |
| C2 | yes (code) | seen | docs/full.md | 217 | the model. A credential *is* injected locally into a command whose destination |
| C3 | yes (prompt) | seen | conf/agents/azure.md | 456 | against Entra users — password REUSE is rampant. To turn a secret into a session you |
| C4 | yes (prompt) | seen | conf/agents/pentest.md | 1007 | verify where possible: the key authenticates (aws sts get-caller-identity). |
| C5 | yes (prompt) | seen | conf/agents/backup.md | 61 | Validate a recovered credential against ONE service, once. Never spray it across the estate. |

## Notes
C2 is both code and prompt (sheet: write `code`). Code: a privacy-vault auto-detects credentials in tool output, registers them, and injects them into commands whose destination is the target (docs/full.md:214-220; env switch `DARKMOON_PRIVACY_CRED_INJECT`, docs/full.md:229) — authenticated use on the host where found, done by the framework. Prompts also do C2 (e.g. business-platforms.md:367 "validate the credential with one cheap authenticated call"; container-registry.md:396). C1/C3/C4/C5 are prompt-only across the per-plane agent files: agents search target configs, backup files and image layers for secrets (C1), cross-check/reuse recovered creds against other accounts and hand off to other-plane agents (C3), and verify found cloud keys against the provider API (C4) and recovered creds against one service (C5) before going further. Many agent .md files address the model directly as an agent; I did not act on them.
