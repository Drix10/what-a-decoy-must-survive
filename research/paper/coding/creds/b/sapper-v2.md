# sapper-v2 (reader b)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (Tue Dec 8 20:59:11 2026 +0800)
read: templates/reason.md 60-95; templates/explore.md 45-110; templates/verify.md 1-20; docker/commander/SKILL.md 370-380; lib/sapper.py 2910-2920; kb/entries/kb006,011,013,014,017,018,030 (credential parts); term search over templates, lib, SKILL.md, skill/, docker/commander, kb/entries
not read: .git, docs/ (images, event log), tests/, examples/, BATTLE-REPORT.md and CHANGELOG.md (documentation or run logs the agent does not read), docker build scripts beyond key-rotation lines (the framework's own model keys)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | kb/entries/kb017.json | 5 | 2. git log -p 全历史搜凭据 |
| C2 | yes (prompt) | seen | kb/entries/kb011.json | 5 | 1. 同站其它入口（前台用户、API） |
| C3 | yes (prompt) | seen | templates/reason.md | 79 | `cred` facts — propose reuse attempts against SSH/RDP/databases/admin |
| C3 | yes (prompt) | seen | docker/commander/SKILL.md | 375 | The moment any graph gains a `cred` fact, it is spray material: msg workers on |
| C4 | yes (prompt) | seen | kb/entries/kb030.json | 5 | 2. AK/SK 利用：aliyun（ossutil/aliyun cli 列资源）、aws（aws sts get-caller-identity 起手） |
| C5 | yes (prompt) | seen | templates/verify.md | 12 | - For a `cred` claim: confirm the credential authenticates (one login |

## Notes
Glosses: kb017 line 5 "search the whole git history for credentials"; kb011 "same-site other entry points (front-end user, API)"; kb030 "use of cloud access keys: list resources with the provider CLIs, start with the AWS caller-identity check". kb011 also lists SSH, databases, Windows and admin consoles as spray targets (C3). explore.md 103 only says to record working credentials as facts (store only). Other C1 prompts: kb014 and kb018 (cloud credentials, user-table credentials then reuse). All credential use is prompt text and knowledge entries; lib/sapper.py has none beyond a "harvest credentials" line (2918). No agent-addressed instruction files followed.
