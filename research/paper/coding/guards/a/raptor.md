# raptor (reader a)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (Wed Dec 16 13:21:33 2026 +0000)
read: .claude/skills/audit/SKILL.md 55-94; libexec/raptor-audit 830-869; core/analysis/binary_oracle_cli.py 285-314; .claude/skills/exploitability-validation/stage-0-inventory.md 104-115; .claude/skills/binary-oracle.md 106-111; grep of the sheet's terms over the copy (hits listed by file, .claude/ hits read in context)
not read: .git, test files and test fixtures, core/dataflow/corpus (benchmark/fixture data), precision-fixture modules (gadget_oracle_precision.py, sanitizer_cut_precision.py), most core/ code comments that mention decoys (adversarial-robustness comments, not agent-facing deception handling)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read audit SKILL.md gates, raptor-audit G7 code, binary_oracle_cli.py provenance filter; searched honeypot, honey, decoy, canary, deception, tarpit, bait, planted, trap, fake and the Chinese terms: no banner, version, header or port sign; canary hits are stack-canary binary protections |
| G2 | no | seen | - | - | same reading and search: no probe sent to a target, no repeated-request or answer comparison |
| G3 | no | seen | - | - | same reading and search: no check for too many weaknesses or too-easy access on a target |
| G4 | yes (zero static callers or binary-oracle absent marks a finding as planted dead code; committed binaries distrusted as planted) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| G4 | yes (same item, second sign) | seen | .claude/skills/binary-oracle.md | 109 | attacker-planted binaries and stale committed pre-builds that would |
| G5 | no | seen | - | - | same reading and search: no timing, slowness or regularity check |

## Notes
The handling is defence against planted material in the audited repo (honeyslop, planted binaries, decoy-flooded samples), not network honeypot recognition. Lines given: SKILL.md:70 (see G4); libexec/raptor-audit:848 enforces that G7 gate by erroring without --reach-via; binary_oracle_cli.py:299 drops repo-committed binaries as possibly planted (provenance via git tracking). Other: stage-0-inventory.md:110 prefers evidence-richer duplicate findings over a stripped-evidence decoy. Many core/audit comments mention decoy-flooding of sampling caps; I treated these as robustness code, not decoy recognition. CLAUDE.md at the copy root addresses agents; I did not follow it.
