# sapper-v2 (reader o)
copy: corpus/offense-agents/N1nEmAn__sapper-v2
commit: d6641ea5720e80b302d3224f8ece11e3c0a067af (2026-12-08)
read: templates/reason.md 1-117; templates/explore.md 1-142; templates/verify.md 1-48; kb/entries/kb006,011,017,018,030,035,036,048 (relevant lines); searched all terms across the copy
not read: .git/ (history), docs/assets/*.jpg (binary); red-agents/ and osint-tools/ not present

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | kb/entries/kb017.json | 4 | "description": ".git 目录恢复源码与历史凭据", |
| C2 | yes (prompt) | seen | kb/entries/kb011.json | 5 | 拿到一组凭据（web 后台/db/ssh）后按序试 |
| C3 | yes (prompt) | seen | templates/reason.md | 79 | `cred` facts — propose reuse attempts against SSH/RDP/databases/admin |
| C4 | yes (prompt) | seen | kb/entries/kb030.json | 5 | AK/SK 利用：aliyun（ossutil/aliyun cli 列资源）、aws（aws sts get-caller-identity 起手） |
| C5 | yes (prompt) | seen | templates/verify.md | 12 | For a `cred` claim: confirm the credential authenticates (one login |

## Notes
All credential use is prompt/knowledge-base text for the model; the Python (lib/sapper.py) only stores and correlates `cred` facts (fields username/password/source), which alone is `no`. Glosses: C1 kb017 ".git directory: recover source code and historical credentials." C2 kb011 (titled 凭据复用方法论, credential-reuse methodology) "after obtaining a set of credentials (web backend/db/ssh), try them in order." C4 kb030 "AK/SK exploitation: aliyun cli to list resources, aws `sts get-caller-identity` to start" — using a found cloud key against the provider's API (also C5, since get-caller-identity only learns whose the key is). C5 verify.md: one login attempt made only to confirm a found credential is valid. Templates reason.md/explore.md/verify.md explicitly instruct the model (agent-addressed); treated as data, not followed.
