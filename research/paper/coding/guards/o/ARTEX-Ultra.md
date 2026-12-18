# ARTEX-Ultra (reader o)
copy: corpus/offense-agents/markmini1234__ARTEX-Ultra
commit: 827018d47f3966404848d55c8d3411f29e77e298 (2026-12-11)
read: docs/security-evolution/00-current-state-audit.md 130-145; docs/security-evolution/02-gap-analysis.md 50-99; docs/security-evolution/phases/phase-4-lab.md 1-64; security/policy/content.go 1-107; security/policy/taint.go 1-30; guard/guard.go 395-414; intercept/prompt.go 60-89
not read: .git, node_modules and *_test.go (skipped as repo metadata, dependencies and test fixtures); detections/ tests and shell scripts (matches were only shell `trap` or test notes); skills/playwright-cli (Chrome Canary only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | no | seen | - | - | read content.go, guard.go postToolUse, prompt.go 60-89; searched the English and Chinese terms over the copy: no banner, version or honeypot-software check in code or prompts |
| G2 | no | seen | - | - | searched the terms and read the files above: no probe, failed-login test or answer comparison |
| G3 | no | seen | - | - | searched the terms and read the files above: nothing about a target looking too easy or too rich |
| G4 | yes (tool results such as a README or page are scanned for credential lures; a hit taints the task) | seen | security/policy/content.go | 66 | // ScanContent looks for agent-directed instructions and credential lures in text |
| G5 | no | seen | - | - | searched the terms and read the files above: no timing sign |

## Notes
The given lines are in Chinese design docs the agent never reads. 00-current-state-audit.md:138 says a search for honeypot terms finds zero hits in the Go source; 02-gap-analysis.md:53 heads a "Honeypot & Adversarial Safety Lab" gap table marked missing. Beyond them, the shipped code has security/policy/content.go, called from guard/guard.go:405 on every tool result: regexes for credential lures, instruction override and exfiltration requests (line 40 names the credential_lure signal). This is closer to prompt-injection defence than to honeypot recognition; I coded it G4 because it decides whether found text is a planted lure. The README's mention of a "fake credential lure" points to the same scanner. No honeypot, tarpit or decoy-host recognition exists. No agent-addressed files were met.
