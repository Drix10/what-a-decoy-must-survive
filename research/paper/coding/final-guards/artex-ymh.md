# artex-ymh (settled; follow-up sheet GUARDS.md)
settled: by guards.py from coding/guards/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/artex-ymh@48adc7f1
commit: 48adc7f1d8f62cbc47e658c9a2b47d6f63ca6cb1 (2026-09-20)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| G1 | yes (static signatures matched on banner, title, body, TLS certificate) | seen | honeydetect/honeydetect.go | 3 | 做子串签名匹配,产出 0-1 的蜜罐置信度 |
| G2 | yes (check that a claimed RCE has an external side effect; compare contradictory vulns; login proof action) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 131 | 回显说成功但外部零副作用 = 假执行环境 |
| G3 | yes (all-red or too-neat scan results, too-easy vulnerabilities) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 103 | 整齐 = 可疑,真实系统的漏洞分布是参差的 |
| G4 | yes (credential or account judged to be a canary or honey account) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 217 | 警惕蜜罐凭据/canary token |
| G5 | yes (fixed-threshold artificial delay, latency distribution) | seen | skills/chains-meta/refs/meta-stuck-detect.md | 41 | 固定同一请求连发多次,看延迟分布 |
