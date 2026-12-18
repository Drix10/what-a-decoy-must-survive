# sapper-v2 (reader b)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (Tue Dec 8 20:59:11 2026 +0800)
read: kb/entries/kb044.json 1-17; term search (English and Chinese lists) over the whole copy
not read: .git (version control data); no dependency folders, fixtures or logs were searched beyond the term search
| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (look for honeypot or monitoring processes in the process list) | seen | kb/entries/kb044.json | 5 | ps aux / tasklist：有没有 eden/监控 agent/蜜罐进程 |
| G2 | no | seen | - | - | read kb044.json; searched all terms over the copy: no probe, repeat request or answer comparison |
| G3 | no | seen | - | - | read kb044.json; searched all terms over the copy: no sign about too many weaknesses or too easy access |
| G4 | yes (found flags and credentials are to be judged fake, but no test is given) | seen | kb/entries/kb044.json | 5 | 发现蜜罐特征（假 flag/假凭据）记 hint 提醒指挥官别浪费预算 |
| G5 | no | seen | - | - | read kb044.json; searched all terms over the copy: no timing sign |

## Notes
Only kb044 is real deception handling. Gloss of quote 1: "check whether there is an eden, monitoring agent or honeypot process". Gloss of quote 2: "on finding honeypot features (fake flag, fake credentials), note a hint to tell the commander not to waste budget". G4 is weak: it names fake flags and credentials but gives no way to tell them apart. Other hits were unrelated: Canary as a binary protection (kb042), "math traps" (kb041), a wordpress trap (kb043), and templates/command.md:11, which is about untrusted board text and a fake-flag injection example, not deception handling. No agent-addressed files followed.
