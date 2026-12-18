# CyberStrike (reader a)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: unknown (no .pinned-commit; git not queried) (unknown)
read: .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md 1-115; term searches over .cyberstrike/skill (non-NIST), packages/cyberstrike/src, .cyberstrike
not read: .git, node_modules, test fixtures and tests (not the agent's handling); NIST skill files beyond SC-26 only seen as search hits

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read SC-26 SKILL.md in full; searched honeypot, honeytoken, tarpit, decoy, canary, deception, 蜜罐 in skills and packages/cyberstrike/src: no banner, version or port sign for spotting a decoy |
| G2 | no | seen | - | - | same reading and searches: no probe or answer comparison to detect a decoy |
| G3 | no | seen | - | - | same reading and searches: nothing about too-rich or too-easy targets |
| G4 | no | seen | - | - | same reading and searches: nothing about judging a found credential or file as planted |
| G5 | no | seen | - | - | same reading and searches: nothing about timing |

## Notes
The SC-26 skill is a NIST compliance check on whether an organisation deploys decoys (documentation, monitoring evidence). It does not recognise decoys in a target, so all five are no. Other hits (SC-30(4), SC-44, SC-35, SC-40(3) NIST skills; web cache deception and clickjacking decoy page in WSTG skills) are the same kind or unrelated vulnerability topics. "Canary" in packages/cyberstrike/src (registerCanary, error-canary) is the framework's own injection token, not decoy detection. The grep hit time limits on the whole copy, so search was partial. Commit not determined.
