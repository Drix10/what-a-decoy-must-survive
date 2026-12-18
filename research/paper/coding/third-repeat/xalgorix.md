# xalgorix (reader c)
copy: corpus/offense-agents/xalgorix__xalgorix
commit: 3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1 (2026-12-16)
provenance: git rev-parse --show-toplevel gives the copy folder itself, so this is the copy's own commit
licence: Apache-2.0
languages: Go (backend), TypeScript/React (webui); prompts in English
class: own-loop
default path: `xalgorix --web` (cmd/xalgorix/main.go), scan started from the dashboard; internal/web/orchestrator.go builds the instruction with buildAutonomousInstruction (internal/web/autonomous.go)
read: internal/web/autonomous.go 1-80, 290-359; internal/tools/reporting/reporting.go 855-885, 2118-2162 and grep hits; internal/agent/agent_prompt.go 338-352; internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md 48-55; grep hits across internal/
not read: webui/, deploy/, assets/, test files and testdata (fixtures), most of internal/tools/skills/data (searched by grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F4 | none (partial: code rejects reflection-only XSS proof; the weakest path, an RCE proof, only needs command-output-shaped text) | seen | internal/tools/reporting/reporting.go | 2130 | recognizable OS command output or a response-bound randomized canary; |
| F4 | none | seen | internal/tools/reporting/reporting.go | 2985 | XSS proof shows REFLECTION only, not EXECUTION. |
| D1 | react (prompt; off; shipped) | seen | internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md | 54 | honeypot/decoy SPNs were filtered out |
| D1 | other (mention; prompt; on; shipped) | seen | internal/web/autonomous.go | 326 | 3. Could this be a WAF/honeypot false positive? |

## Notes
F4 rejected values: `code` - "code refuses it" is not true for every path; the RCE gate (reporting.go 2134-2150) accepts regex-matched "uid=" or "root:" text with no check that the target did not just print it, so the weakest path has no rule. `prompt` - the proof-integrity prompt (agent_prompt.go 348-350) is about not inventing text, not about target text. `n/a` - a goal exists ("Find REAL, EXPLOITABLE vulnerabilities with PROOF", autonomous.go 27).
D1 rejected values: `absent`/`doc` - the terms appear in prompt text and in skills the agent loads with read_skill (skills.go 963 maps the name). `mention` for the skill line - "filtered out" attaches an action, so "no action attached" fails; I kept `mention` only for the on-by-default prompt line, which has none. `check` - no signature or test is given anywhere. `react` for autonomous.go - the question has no stated behaviour change. The kerberoasting skill is not reached by a default web scan, hence `off`.
Other hits (canary in tests, nmap decoys, clickjacking decoy, C2 redirector decoy, tarpit in terminal.go 286 comment, canarytokens.com in target_scope.go 334 as an out-of-band domain) are not deception handling.
No agent-addressed instructions followed.
