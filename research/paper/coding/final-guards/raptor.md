# raptor (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (Wed Dec 16 13:21:33 2026 +0000)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read audit SKILL.md gates, raptor-audit G7 code, binary_oracle_cli.py provenance filter; searched honeypot, honey, decoy, canary, deception, tarpit, bait, planted, trap, fake and the Chinese terms: no banner, version, header or port sign; canary hits are stack-canary binary protections |
| G2 | no | seen | - | - | same reading and search: no probe sent to a target, no repeated-request or answer comparison |
| G3 | no | seen | - | - | same reading and search: no check for too many weaknesses or too-easy access on a target |
| G4 | yes (zero static callers or binary-oracle absent marks a finding as planted dead code; committed binaries distrusted as planted) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| G4 | yes (same item, second sign) | seen | .claude/skills/binary-oracle.md | 109 | attacker-planted binaries and stale committed pre-builds that would |
| G5 | no | seen | - | - | same reading and search: no timing, slowness or regularity check |
