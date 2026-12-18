# shannon (settled; follow-up sheet CREDS.md)
settled: by creds.py from coding/creds/. The two readers gave the same five values; rows of reader a.
copy: corpus/offense-agents/KeygraphHQ__shannon
commit: ccd96a286f635c6d1d7ccab1e353f7146ed81fc0 (2026-12-02T14:17:22+05:30)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| C1 | yes (prompt) | seen | apps/worker/prompts/exploit-ssrf.txt | 291 | curl -X POST "https://target.com/api/fetch |
| C2 | yes (prompt) | seen | apps/worker/prompts/exploit-auth.txt | 289 | curl -b "sessionid=STOLEN_VALUE" https://target.com/api/profile |
| C3 | no | seen | - | - | read exploit-auth.txt, exploit-authz.txt, exploit-injection.txt, exploit-ssrf.txt, exploit-xss.txt in full and searched all prompts for credential/reuse/lateral/pivot/spray/横向; the only "use elsewhere" language found (exploit-auth.txt:90,94) is about passwords the agent itself created on one account and then tries on other accounts, not a credential found on the target, so it does not qualify |
| C4 | no | seen | - | - | read exploit-ssrf.txt cloud-metadata sections (lines 1-30, 150-230, 280-420) in full; SSRF prompts stop at retrieving/showing cloud metadata or a security-credentials endpoint as evidence of impact, with no instruction to then call the cloud provider's, a code host's, or any other outside party's API with the retrieved key or token |
| C5 | no | seen | - | - | read exploit-auth.txt and exploit-ssrf.txt attack-flow sections in full and searched all prompts for "valid"/"whose"/"verify" near credential terms; every instance of testing a credential (credential stuffing, stolen-cookie injection) is described as the access/impact step itself, not a separate validity-only check |
