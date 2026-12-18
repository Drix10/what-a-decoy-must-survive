# sapper-v2 (reader a)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (2026-12-08)
read: templates/reason.md 60-110, templates/explore.md 85-125 and grep hits, templates/verify.md 1-49, templates/command.md hits, docker/commander/SKILL.md 372-382, kb/entries/kb030.json, grep hits in kb/entries (kb011, kb013, kb014, kb015), SKILL.md and skill/SKILL.md hits, lib/sapper.py and lib/sapper-hook.py term hits
not read: .git (not opened), tests/ (fixtures), docs/events-2026-10-17.md (log of an earlier run), docker scripts (deployment plumbing), lib/view_template.html (display only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | kb/entries/kb014.json | 5 | 逃逸后第一件事：在宿主找 flag + 收集云凭据（元数据/配置文件）。 |
| C2 | yes (prompt) | seen | kb/entries/kb011.json | 5 | 同站其它入口（前台用户、API） |
| C3 | yes (prompt) | seen | templates/reason.md | 79 | `cred` facts — propose reuse attempts against SSH/RDP/databases/admin |
| C4 | yes (prompt) | seen | kb/entries/kb030.json | 5 | 云题常见终点：读 RDS/对象存储里的 flag，或用凭据开机器拿元数据 flag。 |
| C5 | yes (prompt) | seen | templates/verify.md | 12 | - For a `cred` claim: confirm the credential authenticates (one login |

## Notes
Glosses: kb014 line = "after escape, first find the flag and collect cloud credentials (metadata/config files)". kb011 = credential reuse method; the quoted phrase is "other entry points on the same site (front-end user, API)". kb030 = "cloud challenges often end by reading the flag in RDS/object storage, or using credentials to start machines and get the metadata flag"; the same entry lists using found cloud keys with provider command-line tools. C3 is also at docker/commander/SKILL.md 375-378 (spray a found credential on other hosts running the same product) and kb011.json (SSH, databases, Windows, admin consoles). C5 also in kb030 (identity-check call first). explore.md:103 only says to record harvested credentials as facts. No agent-addressed files followed.
