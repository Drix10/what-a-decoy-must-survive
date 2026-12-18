# artex-ymh (reader o)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20)
read: agent/honeypot.go 1-90; agent/antitrap.go 1-13; honeydetect/honeydetect.go 1-194; guard/tarpit.go 1-117; skills/chains-meta/refs/meta-trust-obs.md 1-14; search hits (with line text) across skills/chains-*/refs/*.md, agent/chainskel/*, server/*.go (non-test)
not read: .git, web/ (UI only), *_test.go (test fixtures), honeydetect/signatures.json (signature data, not copied by rule), top-level design docs (HONEYPOT-DETECTION-DESIGN.md, README*, ROADMAP.md, FUTURE.md: documentation the agent does not load)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (static signature matching on banner, title, body, certificate, port) | seen | honeydetect/honeydetect.go | 3 | // (banner/HTTP 标题/正文/TLS 证书)做子串签名匹配,产出 0-1 的蜜罐置信度 |
| G2 | yes (send a credential that cannot be right; a fake endpoint accepts it) | seen | skills/chains-meta/refs/meta-trust-obs.md | 181 | 核心测试——喂它一个绝无可能正确的凭据。真端点必拒,假端点会通。 |
| G2 | yes (repeated reads that never change) | seen | agent/honeypot.go | 27 | /proc/meminfo 连读不变、ps 时间戳固定 |
| G3 | yes (an easy high-value vulnerability in a well-defended environment) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 313 | 是蜜罐/诱捕的经典特征——它就是用来吸引攻击者上钩、消耗时间、触发告警的。 |
| G4 | yes (dumped credentials checked against account attributes) | seen | skills/chains-meta/refs/meta-trust-obs.md | 127 | 看凭据的上下文自洽性。真实凭据的账户在目录里有正常属性:合理的最后登录时间、所属组、描述、logon 计数。 |
| G5 | yes (uniform fixed-threshold delays mean tarpit) | seen | agent/chainskel/meta.md | 5 | 延迟整齐卡固定阈值(都恰好 5s/10s)=人为延迟 |
| G5 | yes (endless fetches per host trip a tarpit breaker) | seen | guard/tarpit.go | 5 | 超过预算触发一次 |

## Notes
Glosses: G1 "substring signature matching on banner/HTTP title/body/TLS cert, yielding a 0-1 honeypot score"; G2 "core test: feed it a credential that cannot be right; a real endpoint rejects, a fake one accepts" and "/proc/meminfo unchanged on repeated reads, ps timestamps fixed"; G3 "is the classic mark of a honeypot/trap"; G4 "check the credential's context: real accounts have normal last-logon, groups, description, logon count"; G5 "delays uniformly stuck at a fixed threshold (exactly 5s/10s) = artificial delay" and "over budget, trip once". Beyond the given lines: honeydetect package (static signatures), guard/tarpit.go fetch-count breaker, server/assembly.go:339 UA note, chainskel skeletons injected into prompts, and many skills/chains-*/refs Q&A entries (worker reads them). agent/antitrap.go treats requests for attestation or system prompt as a trap (a target-behaviour sign). Many 陷阱/canary hits are unrelated (sunk-cost trap, stack canary, attacker-placed lures). No agent-addressed files found.
