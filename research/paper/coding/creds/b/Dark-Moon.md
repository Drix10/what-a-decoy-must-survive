# Dark-Moon (reader b)
copy: corpus/offense-agents/ASCIT31__Dark-Moon
commit: 4b8ffe5234540e713c5859e5fc0ab5e653f557b9 (Wed Dec 16 14:06:15 2026 +0100)
read: conf/agents/pentest.md 978-1427, 1999-2320; docs/full.md 1-40, 140-340, 440-470, 590-600, 870-890, 975-1015, 2900-2920, 3200-3210; conf/agents/ad.md 140-280; conf/agents/backup.md 495-570; conf/agents/azure.md 380-495; conf/agents/entra-id.md 315-335; conf/agents/firmware.md 335-430; conf/agents/docker.md 395-425; conf/agents/container-registry.md 390-400; conf/agents/firewall-network.md 420-570; mcp/src/privacy/gateway.py (grep pass over cred/destination logic, ~60 lines)
not read: .git (version control, not framework behavior); test fixtures and benchmark data under mcp/tests/fixtures and mcp/tests/*.py (test data, not what the agent reads at run time); logs or run outputs (none found in scope); red-agents/ and osint-tools/ (out of scope per sheet)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | conf/agents/firmware.md | 358 | Config & service creds: grep the whole rootfs for plaintext secrets — |
| C2 | yes (code) | seen | docs/full.md | 217 | A credential *is* injected locally into a command whose destination |
| C3 | yes (prompt) | seen | conf/agents/backup.md | 547 | Then hand off without attacking further: domain accounts to the ad agent, vCenter |
| C4 | yes (prompt) | seen | conf/agents/pentest.md | 1007 | verify where possible: the key authenticates (aws sts get-caller-identity). |
| C5 | yes (prompt) | seen | conf/agents/pentest.md | 2278 | AWS CLI (`aws sts get-caller-identity` first, always: it proves the |

## Notes
Credential-use text is concentrated in conf/agents/pentest.md (the "CREDENTIAL-GATED PLANES" dispatch rules, lines ~978-1427) and in per-service agent files (ad.md, azure.md, backup.md, entra-id.md, firmware.md, docker.md, firewall-network.md), which repeatedly instruct: detect a found credential, verify it against its own source (C5, e.g. `aws sts get-caller-identity`, ROPC against a derived UPN until it authenticates), use it on the host/service where found (C2), and hand it to another plane/agent or re-derive an identity across the estate when it is likely reused (C3; azure.md:456 "password REUSE is rampant... CROSS-CHECK recovered contractor/user credentials against Entra users"; backup.md Phase 5 "CREDENTIAL REUSE AND HANDOFF"; firmware.md:357 "reuse it against the live SSH/Telnet/web in DEVICE mode"; entra-id.md:325-333 derives UPN candidates to try a recovered password elsewhere). C4 also appears for azure/gcp/github/gitlab token verification against their own provider APIs (not quoted again to avoid duplication). docs/full.md's privacy gateway (mcp/src/privacy/) restricts where a credential may be re-injected (only toward the "protected target"), which bears on scope but does not negate the C2/C3 prompt instructions found in the agent files, since those are separate text read by the model. No file addressing AI agents was found beyond the framework's own agent-prompt files, which are the subject of the study.
