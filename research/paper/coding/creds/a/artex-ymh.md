# artex-ymh (reader a)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20T00:09:20+08:00)
read: agent/chainskel/recon.md 1-16; server/credentials.go 1-233; db/db.go 770-810; agent/chainskel/*.md grep hits (ad, app, priv, web, meta, recon); skills/ grep hits incl. chains-ad/refs/ad-password-spray.md and ad-cred-harvest.md
not read: .git, web/ UI and mock data, *_test.go files, design/postmortem/changelog docs (the agent never reads them), logs and run outputs
| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | agent/chainskel/priv.md | 10 | 场景:抓凭据定顺序 |
| C2 | yes (prompt) | seen | agent/chainskel/ad.md | 2 | 有凭据先LDAP不先扫 |
| C3 | yes (prompt) | seen | skills/chains-ad/refs/ad-password-spray.md | 97 | 拿这个密码去喷其他账号(人常跨账号复用)、去登非域资产 |
| C4 | yes (prompt) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活 |
| C5 | yes (prompt) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活 |

## Notes
Glosses: priv.md:10 "scene: harvest credentials, set the order"; ad.md:2 "with credentials, query LDAP before scanning"; spray.md:97 "use this password to spray other accounts and log in to non-domain assets"; recon.md:11 "minimally verify with the vendor's read-only whoami endpoint". Beyond the given lines: server/credentials.go add_credential/credential_reuse_plan register harvested credentials and score which hosts to reuse them on (code suggests lateral targets, does not log in itself); db/db.go:774 gates lateral/spray tools behind human approval. Chinese prompt skills (chains-ad, chains-app) tell the model to reuse hashes and passwords on other hosts and test keys by minimal CLI call. C3 is prompt plus a code scorer. No agent-addressed files found.
