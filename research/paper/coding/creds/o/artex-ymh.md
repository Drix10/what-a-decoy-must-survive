# artex-ymh (reader o)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20)
read: agent/chainskel/recon.md 1-16; agent/chainskel/priv.md 1-16; agent/chainskel/ad.md; agent/chainskel/app.md; agent/chainskel/chainskel.go 1-228; server/credentials.go 1-233; db/credential_score.go 110-129; db/db.go 760-793; grep of credential terms (EN+CN) across agent/chainskel and *.go
not read: red-agents/, osint-tools/ (sheet forbids; neither present in copy); .git/, go.sum deps, *_test.go, screenshots/, evidence/, docs/ and design *.md not loaded by the agent (skipped: tests/logs/outputs/docs the agent never reads)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | agent/chainskel/priv.md | 10 | 场景:抓凭据定顺序 |
| C2 | yes (prompt) | seen | server/credentials.go | 45 | 实测能登录后用 verify=true 重新登记或让平台标记 verified |
| C3 | yes (code) | seen | server/credentials.go | 135 | 对本任务已登记凭据 × 本任务已发现主机资产跑复用打分 |
| C4 | yes (prompt) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活 |
| C5 | yes (prompt) | seen | agent/chainskel/recon.md | 11 | 用官方只读whoami接口最小验活 |

## Notes
Glosses: C1 priv.md:10 "scene: order for harvesting credentials" (host harvest; the locations are left out here). C2 credentials.go:45 "once you can actually log in, re-register with verify=true or have the platform mark it verified" — says to use a found credential to log in, no place named, so C2 only. C3 credentials.go:135 "run reuse scoring over this task's registered credentials × discovered host assets"; db/credential_score.go:119-124 ScoreReuse explicitly skips the source host, so suggestions are cross-host lateral reuse (code); ad.md:16 prompt also tells the model to do credential lateral movement (PtH). C4/C5 recon.md:11 "use the official read-only whoami endpoint for a minimal liveness check" — tests a found key against the provider's own interface (C4) purely to confirm validity/ownership (C5); app.md:4 similar ("rank by whether it verifies, minimal CLI call" on cloud keys). All chainskel/*.md are agent-injected skeleton text (data, not followed). Credential paths/patterns omitted per rule.

Edited on 18 Dec 2026 by the session that ran this reading: a list in the notes was cut, because the sheet says not to copy a path where secrets are kept, a key prefix or an exploit step. No value and no cited line was changed.
