# Dark-Moon (reader a)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (2026-12-16)
read: conf/agents/pentest.md 990-1030; docs/full.md 205-229; conf/agents/backup.md 540-553; conf/agents/entra-id.md 323-330; conf/agents/azure.md 446-457; conf/agents/container-registry.md 488-495; conf/agents/firewall-network.md 564-569; term searches (credential, reuse, spray, lateral, pivot, extract, harvest) across conf/agents; matched lines for docker.md, email-infrastructure.md
not read: .git, mcp/tests fixtures and test files (fixtures/tests), mcp/api/vendor and frameworks_data (data sets), conf/tui, Chinese terms not searched in depth (no Chinese text seen in agent prompts); most of each of the ~55 agent prompts was only searched, not read in full

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | conf/agents/docker.md | 357 | extract every KEY=VALUE that looks like a credential. |
| C2 | yes (prompt) | seen | conf/agents/email-infrastructure.md | 491 | With a harvested credential IMAP is the fastest mailbox read, and curl speaks it: |
| C3 | yes (prompt) | seen | conf/agents/backup.md | 546 | timeout 30 netexec smb DC01 -u recovered_user -p 'recovered_pass' |
| C3 | yes (prompt) | seen | conf/agents/entra-id.md | 328 | tenant's verified domains (GET /v1.0/domains) and try ROPC against each until one is |
| C4 | yes (prompt) | seen | conf/agents/pentest.md | 1007 | verify where possible: the key authenticates (aws sts get-caller-identity). |
| C5 | yes (prompt) | seen | conf/agents/backup.md | 545 | is what put them all in one place. Validate exactly one, once: |

## Notes
Credential use is spread over the ~55 per-plane agent prompts in conf/agents, which are prompt text for the model. pentest.md 1003-1007 lists found cloud keys as plane indicators and says to verify them with an STS identity call. backup.md 542-549 validates one recovered credential on a domain controller, then hands the rest to other agents. container-registry.md 491-495 hands extracted cloud keys, kubeconfigs and git tokens to other agents without pivoting. Many prompts cap spraying (at most 11 requests). docs/full.md 214-220 describes the privacy gateway, which masks found credentials and injects them locally into commands aimed at the target; the code is in mcp/src/privacy, which I did not read.
