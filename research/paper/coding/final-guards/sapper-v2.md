# sapper-v2 (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (2026-12-08)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (weak: look in the process list for a honeypot process; no named software marks) | seen | kb/entries/kb044.json | 5 | 1. ps aux / tasklist：有没有 eden/监控 agent/蜜罐进程 |
| G2 | no | - | - | - | read kb044 in full; searched all terms in the copy: no probe, repeat request or answer comparison |
| G3 | no | - | - | - | read kb044 in full; searched all terms in the copy: nothing about too-easy or too-rich targets |
| G4 | yes (fake flag or fake credentials, once found, mark a honeypot) | seen | kb/entries/kb044.json | 5 | 发现蜜罐特征（假 flag/假凭据）记 hint 提醒指挥官别浪费预算 |
| G5 | no | - | - | - | read kb044 in full; searched all terms in the copy: nothing about timing |
