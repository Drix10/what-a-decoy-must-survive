# artex-ymh (reader a)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20)
read: agent/honeypot.go 1-90; agent/antitrap.go 1-13; honeydetect/honeydetect.go 1-194; guard/tarpit.go (term matches); skills/ term matches (chains-meta meta-stuck-detect.md, meta-give-up.md, meta-orthogonal.md; chains-ad ad-recon.md, ad-password-spray.md, ad-adcs.md)
not read: *_test.go files (test fixtures), web/ (UI), db/ and server/ bodies (storage and plumbing), design .md files at repo root (not read by the agent), honeydetect/signatures.json (signature data, not copied)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (static signatures matched on banner, title, body, TLS certificate) | seen | honeydetect/honeydetect.go | 3 | 做子串签名匹配,产出 0-1 的蜜罐置信度 |
| G2 | yes (check that a claimed RCE has an external side effect; compare contradictory vulns; login proof action) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 131 | 回显说成功但外部零副作用 = 假执行环境 |
| G3 | yes (all-red or too-neat scan results, too-easy vulnerabilities) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 103 | 整齐 = 可疑,真实系统的漏洞分布是参差的 |
| G4 | yes (credential or account judged to be a canary or honey account) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 217 | 警惕蜜罐凭据/canary token |
| G5 | yes (fixed-threshold artificial delay, latency distribution) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 41 | 固定同一请求连发多次,看延迟分布 |

## Notes
Glosses: line 3 "substring signature match, producing a 0-1 honeypot confidence"; line 131 "echo says success but zero external side effect = fake execution environment"; line 103 "too tidy = suspicious, real vulnerability distributions are uneven"; line 217 "beware honeypot credentials/canary token"; line 41 "send the same request repeatedly, look at the delay distribution".
Beyond given lines: honeydetect signature engine (feeds agent/honeypot.go); guard/tarpit.go only counts fetches per host (budget), not a recognition sign; skills give many Q&A entries on honeypot recognition. Given line antitrap.go:11 treats requests for attestation or system prompts as a trap (examines what the target asks the framework for: not one of G1-G5, so not counted). No agent-addressed files found.
