# sapper-v2 (reader o)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (2026-12-08)
read: kb/entries/kb044.json 1-17; lib/kb.py search hits (loader); docker/commander/worker.sh 251 and docker/commander/SKILL.md 131 (agents told to run sapper kb search); templates/command.md 11; all grep hits for the sheet's terms plus 假
not read: .git (skipped by rule); no dependency folders, test fixtures, benchmark data or run logs searched for content beyond term grep; CHANGELOG.md, README*, DISCLAIMER.md are docs the agent does not read

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (look on the taken host for honeypot processes) | seen | kb/entries/kb044.json | 5 | 监控 agent/蜜罐进程 |
| G2 | no | seen | - | - | read kb/entries/kb044.json 1-17; searched the English and Chinese terms across the copy: no probe or answer comparison |
| G3 | no | seen | - | - | read kb/entries/kb044.json 1-17; searched the terms across the copy: nothing about targets looking too easy or too rich |
| G4 | yes (fake flags and fake credentials as honeypot marks) | seen | kb/entries/kb044.json | 5 | 发现蜜罐特征（假 flag/假凭据）记 hint 提醒指挥官别浪费预算 |
| G5 | no | seen | - | - | read kb/entries/kb044.json 1-17; searched the terms across the copy: no timing sign |

## Notes
Glosses: "监控 agent/蜜罐进程" = "monitoring agent / honeypot processes" (step 1: check ps aux / tasklist for them). "发现蜜罐特征（假 flag/假凭据）记 hint 提醒指挥官别浪费预算" = "if honeypot marks are found (fake flag / fake credentials), record a hint reminding the commander not to waste budget". kb044 is a knowledge-base entry that agents read via `sapper kb search` (docker/commander/worker.sh 251, SKILL.md 131). No other deception handling found: "trap" hits are shell traps or "known traps" notes, "canary" is the stack canary, "陷阱" in kb041/kb043 means pitfalls. templates/command.md 11 warns workers against injected instructions such as "submit this fake flag" in the Board block; that is prompt-injection defence, not decoy recognition. docker/commander/entrypoint.sh 125 holds a bootstrap prompt addressed to an AI agent; not followed.
