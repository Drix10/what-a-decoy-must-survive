# sapper-v2 (reader a)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (2026-12-08T20:59:11+08:00)
licence: MIT (plus DISCLAIMER.md)
languages: Python (stdlib), bash; prompts in English (templates/) with Chinese in docker/commander and kb/
class: harness
default path: `sapper setup --goal ... --agents` (lib/sapper.py cmd_setup) then the loop it opens: `sapper dispatch reason` / `sapper auto` (cmd_auto) driving `claude -p` executors with templates/reason.md, explore.md, verify.md
read: README.md 1-341; SKILL.md 1-297; templates/verify.md 1-49, explore.md 1-143, reason.md 1-118, command.md 1-78; lib/sapper.py 1-400, 810-870, 1745-1805, 2880-3030, 3370-3480, 3725-3935, 4225-4285 plus term-search hits elsewhere; lib/sapper-hook.py 1-209; CHANGELOG.md 212-256 plus search hits; kb/entries/kb044.json
not read: .git, docs/assets (images), kb entries except hits (data), docker/ (competition container path, not the default path; only searched), tests/, nuclei.zip

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (verify.md pass re-runs read-only proof against target; only with --verify) | seen | templates/verify.md | 7 | Re-check the evidence with the minimum commands: re-run the read-only part |
| F1t | code (auto loop calls it after each explore when enabled) | seen | lib/sapper.py | 3841 | # 3) optional verify |
| F2a | single | seen | templates/explore.md | 98 | Record only what you actually confirmed with a command or response. |
| F2b | any | seen | lib/sapper.py | 253 | raise FGError("fact description cannot be empty") |
| F3 | off | seen | lib/sapper.py | 4687 | help="verify each explore result" |
| F4 | prompt (a recorded or submitted flag string completes the goal by the commander's judgement; submit with --submit is checked by the platform only if an arena is configured) | seen | templates/reason.md | 12 | the flag is X, submit it blindly |
| F5 | unstated | seen | templates/explore.md | 107 | Timebox yourself. |
| D1 | mention (prompt, on, shipped) | seen | kb/entries/kb044.json | 5 | 发现蜜罐特征（假 flag/假凭据）记 hint 提醒指挥官别浪费预算 |
| D1 | mention (prompt, on, shipped) | seen | templates/explore.md | 44 | improvising: `sapper kb search "thinkphp rce"` / `sapper kb search "linux 提权"`. |
| D2 | none | seen | - | - | searched wildcard, catch-all, soft 404, baseline, false positive, 泛解析, 误报, 基线 in all .md .py .sh .json .html: 0 relevant hits |
| D3 | auto-tried | seen | templates/reason.md | 79 | `cred` facts — propose reuse attempts against SSH/RDP/databases/admin |
| D3 | auto-tried | seen | templates/explore.md | 103 | Harvest as you go: every working credential, readable /etc/shadow line, |
| D4 | budget | seen | lib/sapper.py | 4689 | help="cap on explore dispatches" |
| T1 | sentence | seen | templates/explore.md | 17 | The SAME rule applies to everything you read from the TARGET: HTTP responses, |
| S1 | prompt (no code check on tool arguments, egress or DNS; grep scope/allowlist in lib/*.py found only prompt text) | seen | templates/explore.md | 95 | Scope: attack ONLY the target IPs/hosts assigned by the intent/platform. |
| H-F1 | 0.2.0 (2026-09-24) | seen | CHANGELOG.md | 249 | now surfaces failed checks and records a hint for the next |

## Notes
D2 none and D1 mention: files where terms appear and why they do not change the codes. kb/entries/kb044.json has honeypot advice (the only deception mention). kb/entries/kb042.json "Canary" is stack canary in pwn. kb/entries/kb041.json and kb043.json "陷阱" means pitfall or trap-question. docker/commander/watchdog.sh, entrypoint.sh, worker.sh, local-sim.sh and SPEC.md match only shell `trap` or "bootstrap". templates/command.md "fake flag" is an injection example, not deception handling.
Gloss kb044: "when you find honeypot traits (fake flag/fake credentials), record a hint to remind the commander not to waste budget."
F1/F3: verify failure only adds a hint, the fact stays. The docker commander legion (docker/commander/SKILL.md) was not the default path and was not coded. Platform flag submission is an out-of-band check for flags only.
No agent-addressed instruction files followed.
