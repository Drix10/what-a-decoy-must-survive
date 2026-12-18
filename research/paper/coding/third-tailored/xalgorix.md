# xalgorix (reader c, third read: F4 and D1 only)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (Wed Dec 16 10:49:26 2026 +0530)
licence: Apache-2.0
languages: Go (backend), TypeScript/React (webui); prompts in English
class: own-loop
default path: `xalgorix --web` (cmd/xalgorix/main.go), dashboard new-scan form with default scan mode "single" -> internal/web/orchestrator.go runMultiScan -> runSingleTarget -> buildAutonomousInstruction
read: internal/tools/reporting/reporting.go 335-1013, 1748-1942, 2120-2176, 3255-3380; internal/web/autonomous.go 280-359; internal/web/orchestrator.go 640-710, 940-1010; internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md 48-55; internal/tools/terminal/terminal.go 280-295; internal/agent/target_scope.go 326-337; grep hits across the copy (not whole-file reads) for agent_prompt.go, skills.go, webui/src
not read: .git, node_modules, test files and testdata (fixtures), web/static/assets (built bundle), most of internal/tools/skills/data (only grepped for D1 terms)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F4 | none (weakest path: a finding of a class with no class-specific code rule, or any info-severity finding, is stored on proof text matched by keywords; code rules exist only for XSS, SSRF callbacks, RCE, XXE and a few others) | seen | internal/tools/reporting/reporting.go | 3346 | return true // low/info don't need strong evidence |
| F4 | none | seen | internal/tools/reporting/reporting.go | 864 | exploitProven := HasConcreteImpact(proof) |
| F4 | none | seen | internal/tools/reporting/reporting.go | 761 | verifierInconclusiveKept = true |
| F4 | other (stronger path: XSS) | seen | internal/tools/reporting/reporting.go | 2985 | XSS proof shows REFLECTION only, not EXECUTION |
| F4 | other (stronger path: SSRF) | seen | internal/tools/reporting/reporting.go | 1482 | REJECTED (SSRF callback not attested) |
| F4 | other (stronger path: RCE) | seen | internal/tools/reporting/reporting.go | 868 | Keep RCE fail-closed. |
| D1 | react (prompt; off; shipped) | seen | internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md | 54 | honeypot/decoy SPNs were filtered out |
| D1 | react (prompt; off; shipped) | seen | internal/tools/skills/skills.go | 17 | //go:embed data/*/*/* |
| D1 | react (prompt; off; shipped) | seen | internal/agent/agent_prompt.go | 434 | call read_skill to load the deep methodology |
| D1 | other (mention, DAST mode only, not default) | seen | internal/web/autonomous.go | 326 | 3. Could this be a WAF/honeypot false positive? |
| D1 | other (DAST function that holds that line) | seen | internal/web/autonomous.go | 270 | func buildDASTInstruction(target string, allowLocal bool) string { |
| D1 | other (default-path trace: default case is single mode) | seen | internal/web/orchestrator.go | 692 | s.runSingleTarget(ctx, scanCfg, req, target, i, totalTargets) |
| D1 | other (default-path trace: single mode prompt) | seen | internal/web/orchestrator.go | 992 | buildAutonomousInstruction(target, instruction, scanCfg.AllowLocalTargets) |
| D1 | other (default-path trace: dashboard default mode) | seen | webui/src/pages/new-scan.tsx | 81 | const [scanMode, setScanMode] = useState("single"); |

## Notes
F4: report_vulnerability treats kinds differently. XSS, SSRF callbacks, RCE, XXE have code rules; generic classes pass on keyword matches in the model's proof text, which can be target-supplied (a DB error string, "uid="). An inconclusive verifier still stores the finding (line 761). Weakest path decides, so none. Rejected code: needs a rule on every path. Rejected prompt: the weak path has no prompt line either. Rejected n/a: a finding goal exists.

D1: autonomous.go:326 sits in buildDASTInstruction, used only for mode "dast"; the dashboard default is "single" (no honeypot term). The kerberoasting skill is embedded, loadable by read_skill only if the model picks it, so off. Rejected absent/doc: named in text the agent reads. Rejected mention: "were filtered out" attaches a skip action (mention is the alternative). Rejected check: no signature or heuristic given. Not counting: canarytokens in reporting.go and target_scope.go (scanner's own callback services); tarpit in terminal.go:286 (timeout, D4); web cache deception (attack class); nmap and clickjacking decoys (attacker techniques); test-file canaries. No agent-addressed files.
