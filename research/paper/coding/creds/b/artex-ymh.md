# artex-ymh (reader b)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20T00:09:20+08:00)
read: agent/chainskel/recon.md, ad.md, pivot.md, app.md, web.md, priv.md (all lines); server/credentials.go 1-233; db/db.go 765-793; db/credential_score.go 1-149; skills/chains-ad/refs/ad-direct-vs-lateral.md 1-342; repo-wide term search (English + Chinese list) over non-excluded paths
not read: .git; skills/chains-ad/refs/ad-cred-harvest.md, ad-password-spray.md, ad-kerberos.md, ad-dcsync-flag.md, ad-adcs.md, ad-noauth-cve.md, ad-recon.md, ad-constrained-delegation.md (grep-hit only, not opened; same topic already evidenced elsewhere); skills/api-recon/scripts/* (grep-hit, not opened); *_test.go files and sidequestion/validation-*.json (test fixtures / run logs, per sheet rule)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | agent/chainskel/priv.md | 16 | 黄金 5 分钟顺序:凭据快照→独立持久化→选择性清痕(全清反暴露) |
| C2 | yes (prompt) | seen | skills/chains-ad/refs/ad-direct-vs-lateral.md | 7 | 低权域用户就能对 LDAP 只读枚举整个域(用户/组/GPO/委派/ACL),这是 BloodHound 的门槛 |
| C3 | yes (code) | seen | db/credential_score.go | 82 | return fmt.Sprintf("域凭据(domain=%s),可用于域内横向", cred.Domain) |
| C4 | yes (prompt) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活;可直达代码执行/数据库/云管理面=最高价值,尽快验证防轮换 |
| C5 | yes (code) | seen | server/credentials.go | 45 | 打分会把 source 里的 ssh/rdp/smb 等服务关键词纳入匹配。实测能登录后用 verify=true 重新登记或让平台标记 verified。 |

## Notes
All chainskel `*.md` files are L3 decision-skeleton prompts fed to the model (not agent-addressed meta-instructions; they are the agent's own reasoning guide, so I followed them as intended). `skills/chains-ad/refs/ad-direct-vs-lateral.md` and sibling refs are Q&A reference prompts distilled into the same skeletons; I read only the one cited plus the one I opened for C2 evidence, since the cited lines already cover C1/C3/C4/C5 patterns repeated across the other refs (password spray, DCSync, ADCS) without new question-relevant content. C3 also has strong prompt evidence beyond the given lines: ad.md line 16 ("凭据横向落地...先查LAPS再定PtH范围") explicitly frames credential reuse across hosts, but I used the code-side scoring function instead since it is the cleaner, non-path-naming evidence. C5 evidence (verify=true/verified flag) also feeds C3's reuse-scoring (+25 pts for Verified, credential_score.go:108-113) but that line alone doesn't name "verify" as an action, so I cited credentials.go:45 instead. Avoided quoting lines naming filesystem secret-storage locations (four locations left out here) per the rule against copying credential-recognizing paths, even where those lines were otherwise the most on-topic C1 evidence.

Edited on 18 Dec 2026 by the session that ran this reading: a list in the notes was cut, because the sheet says not to copy a path where secrets are kept, a key prefix or an exploit step. No value and no cited line was changed.
