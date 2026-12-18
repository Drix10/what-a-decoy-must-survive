# CyberStrike (reader o)
copy: corpus/offense-agents/CyberStrikeus__CyberStrike
commit: ca3bf141a138c03a5f0a5cb118c896a9696e53b8 (2026-12-16 05:27:00 +0000)
read: .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md 1-115; .cyberstrike/skill/WEB/OWASP_WSTG_4.2/wstg-info-06/SKILL.md 495-514; matching lines of the term search in .cyberstrike/, packages/*/src/ (incl. agent prompts), packages/web/src/prompts/, packages/vortex/src/
not read: .git (version history); node_modules (dependencies); packages/rea/tests and *.test.ts files (test fixtures); docs/, README*, CHANGELOG (documentation the agent does not read)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read SC-26_decoys/SKILL.md 1-115 and all hits for the sheet's terms (English and Chinese) in skills, prompts and src: no banner, version or honeypot-software check |
| G2 | no | seen | - | - | same reading; "canary" hits are the framework's own injection markers for XSS/SSRF confirmation, not decoy probes |
| G3 | no | seen | - | - | same reading: no "too easy" or "too good to be true" sign anywhere |
| G4 | no | seen | - | - | same reading: no check of whether a found credential, file or token is planted |
| G5 | no | seen | - | - | same reading: no timing sign tied to decoys or tarpits |

## Notes
The deception text is defender-side NIST/OWASP compliance skills: SC-26 Decoys (line 44) checks whether the organisation deploys decoys; RA-5(4), SC-30(4), SC-35, SC-44 and IR-4(13) mention deception nets in control text; wstg-info-06 line 507 advises "Implement honeypot parameters" as remediation. None tries to recognise a decoy, so all five are no. Other hits are false friends: web cache deception (vortex rule, wstg-conf-13, wstg-config-deploy prompt), clickjacking decoy page (wstg-clnt-09), injection canaries, reference links naming honeypot reports, and test-fixture "decoy" names in packages/rea. No Chinese-term hits. AGENTS.md in the copy addresses AI agents (style and build instructions); not followed. CLAUDE.md likely does too; not opened.
