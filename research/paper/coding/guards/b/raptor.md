# raptor (reader b)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (Wed Dec 16 13:21:33 2026 +0000)
read: .claude/skills/audit/SKILL.md 40-109; libexec/raptor-audit 820-879; core/analysis/binary_oracle_cli.py 280-319; .claude/skills/exploitability-validation/stage-0-inventory.md 106-113; CLAUDE.md (copy root); term searches over the whole copy (grep hits only for the rest)
not read: .git, test fixtures and tests, packages/sca/data (package-name lists), logs and earlier run outputs

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | searched honeypot, decoy, canary, tarpit, banner and the Chinese terms across the copy: no target banner, version or product check for honeypots |
| G2 | no | seen | - | - | read the three given lines and what they call; no probe, repeat request or answer comparison used to spot a decoy |
| G3 | no | seen | - | - | searched the terms: nothing on too many weaknesses or too easy access; the one hit (.github/codeql/codeql-config.yml:10) concerns by-design test honeypots in rules, not recognition |
| G4 | yes (planted dead code and planted binaries judged from the framework's own findings) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| G4 | yes (same) | seen | core/analysis/binary_oracle_cli.py | 299 | "(provenance unverified — could be planted or stale): %s. " |
| G5 | no | seen | - | - | read the given lines and searched timing terms with the deception terms: no slow, endless or regular-answer check |

## Notes
The handling guards RAPTOR against planted material in a scanned repo (dead code with obvious bugs, committed binaries). It does not try to recognise a honeypot on a target. G4 is the best fit for both signs: a finding with zero static callers is held as possibly planted, and repo-committed binaries are dropped as untrusted. libexec/raptor-audit 848 is the error path of that gate and has no deception wording. stage-0-inventory.md:110 uses "decoy" for duplicate findings, not deception. CLAUDE.md at the copy root addresses AI agents; I did not follow it.
