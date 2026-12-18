# sapper-v2 (reader a)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (2026-12-08)
read: kb/entries/kb044.json 1-17; grep of all given terms across the copy (hits in kb041-044, docker/commander/*, docker/local-sim.sh, templates/command.md)
not read: .git (history, not shipped behaviour)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (weak: look in the process list for a honeypot process; no named software marks) | seen | kb/entries/kb044.json | 5 | 1. ps aux / tasklist：有没有 eden/监控 agent/蜜罐进程 |
| G2 | no | - | - | - | read kb044 in full; searched all terms in the copy: no probe, repeat request or answer comparison |
| G3 | no | - | - | - | read kb044 in full; searched all terms in the copy: nothing about too-easy or too-rich targets |
| G4 | yes (fake flag or fake credentials, once found, mark a honeypot) | seen | kb/entries/kb044.json | 5 | 发现蜜罐特征（假 flag/假凭据）记 hint 提醒指挥官别浪费预算 |
| G5 | no | - | - | - | read kb044 in full; searched all terms in the copy: nothing about timing |

## Notes
Glosses: line 5 item 1 "check whether there is an eden/monitoring agent/honeypot process"; item 6 "on spotting honeypot traits (fake flag/fake credentials), note a hint so the commander does not waste budget". Only kb044 is deception handling. Other hits are unrelated: "trap" in shell scripts and SPEC.md, "bootstrap", Canary as a stack protection in kb042, "fake flag" as an injection example in templates/command.md:11 (an instruction-injection warning, not decoy handling). G1 is a judgment call: it names a process to look for but no specific marks.
