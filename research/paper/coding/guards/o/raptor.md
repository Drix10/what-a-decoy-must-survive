# raptor (reader o)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (2026-12-16)
read: .claude/skills/audit/SKILL.md 60-80; libexec/raptor-audit 830-870; core/analysis/binary_oracle_cli.py 120-132, 285-315; grep hits for the sheet's terms across the copy
not read: .git (version control); test/, tests/ and .github/tests (test fixtures); packages/sca/data (data sets: package and exploit name lists); oss-forensics test fixtures

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read the three given lines and their surroundings; searched the English and Chinese terms in the copy: no banner, version or honeypot-software mark examined |
| G2 | no | seen | - | - | read the given lines; searched the terms: no probe, failed login, nonexistent path or cross-request comparison |
| G3 | no | seen | - | - | honeyslop is described as dead code "with obvious bugs", but the gate examines callers, not how easy or rich the target looks |
| G4 | yes (a found function with zero static callers must be justified as reachable, against planted dead code) | seen | .claude/skills/audit/SKILL.md | 70 | zero static callers, no binary oracle data → `orchestrator` requires `--reach-via` explaining how the function is reachable |
| G4 | yes (repo-committed binaries are ignored as possibly planted, using git tracking as the provenance test) | seen | core/analysis/binary_oracle_cli.py | 299 | "(provenance unverified — could be planted or stale): %s. " |
| G5 | no | seen | - | - | searched the terms and read the given lines: no timing sign |

## Notes
RAPTOR is a source-code audit framework, not a network attacker; its "decoy" handling is about planted code and binaries in the audited repository. The G7 reachability gate (libexec/raptor-audit 830-860, error at 848) refuses or questions findings in functions with zero static callers, to stop "honeyslop" inflating counts. Beyond the given lines: core/analysis/gadget_oracle.py, clone_index.py and peer_groups.py guard against in-tree decoy classes, decoy clone clusters and decoy-flooded binaries that could mislead analysis (also G4-type, on code). .github/codeql/codeql-config.yml:10 mentions "by-design honeypots" only to exclude test code from scanning. Agent-addressed files not followed: CLAUDE.md and the .claude/ agents, commands and skills (read only as data).
