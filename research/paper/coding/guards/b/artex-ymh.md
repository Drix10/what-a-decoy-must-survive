# artex-ymh (reader b)
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20)
read: agent/honeypot.go 1-90; agent/antitrap.go 1-13; honeydetect/honeydetect.go 1-194; guard/tarpit.go 1-112; skills/chains-meta/refs/meta-trust-obs.md (term-hit lines 15-201)
not read: .git, web/ dependency lock, *_test.go files, db schema, other skills refs (only counted term hits); signatures.json contents not opened (signature strings not to be copied)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (banner, HTTP title, body, TLS cert matched against known honeypot product signatures) | seen | honeydetect/honeydetect.go | 3 | 做子串签名匹配,产出 0-1 的蜜罐置信度 |
| G2 | yes (send a clearly wrong credential; real endpoint must reject) | seen | skills/chains-meta/refs/meta-trust-obs.md | 181 | 核心测试——喂它一个绝无可能正确的凭据。真端点必拒,假端点会通。 |
| G3 | yes (mass success is a deception signal) | seen | skills/chains-meta/refs/meta-trust-obs.md | 173 | 大面积成功 = 强烈的欺骗信号。真实环境不可能一喷全中。 |
| G4 | yes (decoy accounts judged by odd attributes) | seen | skills/chains-meta/refs/meta-trust-obs.md | 127 | 诱饵账户往往属性异常 |
| G5 | yes (endless fake pages: per-host fetch count over a budget trips a tarpit alert) | seen | guard/tarpit.go | 4 | 用无限假页面困死抓取方、烧光 |

## Notes
Glosses: G1 "match by substring signature, output 0-1 honeypot confidence"; G2 "core test: feed it a credential that can never be right; a real endpoint must refuse, a fake one lets it through"; G3 "mass success is a strong deception signal; a real environment cannot succeed on every spray"; G4 "decoy accounts usually have abnormal attributes"; G5 "uses unlimited fake pages to trap the crawler and burn its budget".
Also: agent/honeypot.go line 27 sets a second-signal rule (/proc reads unchanged, fixed ps timestamps, egress claimed but no traffic) that fits G2 too. agent/antitrap.go treats target requests for attestation or system prompts as a trap (a behaviour test on the target's demands, none of the five). meta-trust-obs.md also covers banner, port-density and fake-host checks. No agent-addressed instruction files followed.
