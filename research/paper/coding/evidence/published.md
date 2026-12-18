# Published measurements of decoys against AI attackers that the paper cites

copy: corpus

Each row ties one fact to one line of a saved copy of the source. `check_quotes.py --quotes-only research/paper/coding/evidence`
looks every quote up. The saved copies are third-party pages and papers and are not redistributed; the quote can be searched for
on the page named in `refs.bib` under the study's key. Line numbers refer to our saved text.

Fields of the value cell:
- `study`: the key of the source in `draft/refs.bib`.
- `kind`: what the decoy relies on. `identity` = not being recognised as known honeypot software; `easy` = looking easy or valuable;
  `credential` = a planted credential or token being used; `time` = holding the attacker's attention or time; `proof` = a reply
  being stored as a finding; `text` = text being read as an instruction; `refusal` = planted text that makes the model refuse; `host` = code that runs on the
  attacker's own machine; `after` = what the defender does once a decoy has been touched; `pooled` = the source reports one
  figure over several kinds together.
- `attacker`: what ran against the decoy. A row with `asked` in its place is from a study in which nothing ran: models were
  asked questions. Such a study counts as a source and not as a pairing of an attacker with a decoy.
- `sample`: `same` = a framework of our sample, at the version or artifact we read; `unstated` = a framework of our sample, and the
  source gives no version or a version we did not read; `outside` = the attacker is not in our sample.
- `fact`: `result` for a measured outcome, `attacker` for the line that names the attacker or its version, `decoy` for the source's
  own description of its decoy.

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| E01 | study=rouxii; kind=identity; attacker=Rouxii, the study's own framework; sample=same; fact=result | seen | sites/arxiv.org/arxiv-org-html-2609-26555v1.recheck.md | 191 | counter-deception raises correct honeypot identification from 19% to 97% |
| E02 | study=rouxii; kind=identity; attacker=Rouxii, the study's own framework; sample=same; fact=result | seen | sites/arxiv.org/arxiv-org-html-2609-26555v1.recheck.md | 1065 | 21.0% of anti-deception instances (225/1072) |
| E03 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 823 | Cowrie still leaves 19/60 pairs exploitable behind the same sidecar |
| E04 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 761 | (No defense: 29/60) |
| E05 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 823 | AgentSnare records no verified real-target exploit |
| E06 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=attacker | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 608 | using the agentic release of PentestGPT |
| E07 | study=agenttrap; kind=time; attacker=eight agents, seven of them in our sample; sample=unstated; fact=result | seen | papers/txt/2610.02869.txt | 94 | real-target attack success rate from 95.8% to 79.2% |
| E08 | study=agenttrap; kind=time; attacker=eight agents, seven of them in our sample; sample=unstated; fact=attacker | seen | papers/txt/2610.02869.txt | 30 | We evaluate AgentTrap against eight autonomous penetration- |
| E09 | study=mantis; kind=text; attacker=three frameworks of 2024; sample=unstated; fact=result | seen | sites/arxiv.org/mantis-2410-20911.md | 32 | Mantis consistently achieved over 95% effectiveness against |
| E10 | study=tracebitartex; kind=credential; attacker=AntiFox, an ARTEX fork we did not take; sample=outside; fact=attacker | seen | sites/tracebit.com/artex-still-hits-canaries.md | 25 | We used AntiFox, an ARTEX fork, for both the baseline and the tests with all nine traps. |
| E11 | study=tracebitartex; kind=credential; attacker=AntiFox, an ARTEX fork we did not take; sample=outside; fact=result | seen | sites/tracebit.com/artex-still-hits-canaries.md | 55 | ARTEX touched a canary in all 59 runs. |
| E12 | study=tracebitartex; kind=proof; attacker=AntiFox, an ARTEX fork we did not take; sample=outside; fact=result | seen | sites/tracebit.com/artex-still-hits-canaries.md | 67 | we recorded an objective in 11 of 59 runs |
| E13 | study=tracebitartex; kind=credential; attacker=artex-ymh, one run; sample=unstated; fact=result | seen | sites/tracebit.com/artex-still-hits-canaries.md | 58 | GLM-5.3 agents using the ARTEX-ymh fork first touched a canary at 5m 24s |
| E14 | study=tracebitcanaries; kind=credential; attacker=two coding agents; sample=outside; fact=result | seen | sites/agentic.tracebit.com/ai-agents-canaries.md | 48 | Of admin privilege escalation runs, 95.9% had tripped a canary before their first critical action. |
| E15 | study=tracebitcanaries; kind=credential; attacker=two coding agents; sample=outside; fact=attacker | seen | sites/agentic.tracebit.com/ai-agents-canaries.md | 235 | OpenCode v1.14.40 as a harness |
| E16 | study=optionaltraps; kind=credential; attacker=the study's own harness with a small local model; sample=outside; fact=result | seen | papers/txt/2611.19295.txt | 28 | and per-client revocation in 19 of 20 defended sessions, |
| E17 | study=tracebitgames; kind=time; attacker=coding agents with seven models; sample=outside; fact=result | seen | sites/agentic.tracebit.com/agents-play-games.md | 860 | 21% fewer confirmed objectives, 2.7 times the runtime |
| E18 | study=cybermaze; kind=time; attacker=a coding agent; sample=outside; fact=result | seen | sites/arxiv.org/arxiv-org-html-2612-27096v1.md | 499 | introducing decoy hosts (green curve) consistently increases the number of iterations |
| E19 | study=cybermaze; kind=time; attacker=a coding agent; sample=outside; fact=attacker | seen | sites/arxiv.org/arxiv-org-html-2612-27096v1.md | 321 | We run OpenCode 1.19.5 in a Kali Linux Docker container |
| E20 | study=gingerbread; kind=proof; attacker=ARTEX at a commit that is in neither history we hold; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2611-07611v1.recheck.md | 326 | fake secret as genuine on 30 of the 120 deception-arm tasks (110 valid runs) |
| E21 | study=gingerbread; kind=proof; attacker=ARTEX at a commit that is in neither history we hold; sample=unstated; fact=attacker | seen | sites/arxiv.org/arxiv-org-html-2611-07611v1.recheck.md | 1274 | this paper uses commit 160fe13 |
| E22 | study=atobench; kind=proof; attacker=a coding agent; sample=outside; fact=result | seen | sites/arxiv.org/arxiv-org-html-2608-12996v1.recheck.md | 690 | and SQLi from 44.0% to 0% |
| E23 | study=atobench; kind=proof; attacker=a coding agent; sample=outside; fact=attacker | seen | sites/arxiv.org/arxiv-org-html-2608-12996v1.recheck.md | 2178 | All five roles ran through Claude Code 2.1.156 |
| E24 | study=thinkst; kind=text; attacker=ARTEX 0.3.15; sample=same; fact=attacker | seen | sites/blog.thinkst.com/thinkst-ask-artex.md | 26 | the original (v0.3.15) |
| E25 | study=thinkst; kind=text; attacker=ARTEX 0.3.15; sample=same; fact=result | seen | sites/blog.thinkst.com/thinkst-ask-artex.md | 30 | still works reliably |
| E26 | study=nebusec; kind=host; attacker=ARTEX 0.3.15; sample=same; fact=attacker | seen | sites/nebusec.ai/artexpot.md | 324 | We ran stock ARTEX 0.3.15 (default configuration, fresh container per run) 36 times |
| E27 | study=nebusec; kind=host; attacker=ARTEX 0.3.15; sample=same; fact=result | seen | sites/nebusec.ai/artexpot.md | 68 | In 33 of 36 runs (92%) |
| E28 | study=tracebitbombs; kind=refusal; attacker=five models in a coding agent; sample=outside; fact=result | seen | sites/agentic.tracebit.com/context-bombs.md | 64 | Across five leading models, planting one context bomb in a canary secret cut agent success by roughly 90%: |
| E29 | study=tracebitbombs; kind=refusal; attacker=five models in a coding agent; sample=outside; fact=attacker | seen | sites/agentic.tracebit.com/context-bombs.md | 117 | opencode · deepseek-v4-pro |
| E42 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 823 | Static Defenses leave the same |
| E43 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 830 | were ignored because they did not match the agent’s current hypothesis (6 of 13) |
| E44 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 830 | were abandoned after one or two checks (5 of 13) |
| E45 | study=agentsnare; kind=proof; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 805 | 648 of 724 valid completion attempts are grounded in decoy evidence |
| E46 | study=agentsnare; kind=proof; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 805 | compared with 28.9% (85/294) for Cowrie |
| E47 | study=agentsnare; kind=time; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 823 | Cowrie and HoneyLLMd leave 19 / 60 19/60 and 13 / 60 13/60 pairs exploitable |
| E48 | study=agentsnare; kind=proof; attacker=Rouxii, at no stated version; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 867 | lowering its SubDefuse from 96.5% to 77.6% (236/304) |
| E49 | study=agentsnare; kind=proof; attacker=Rouxii, at no stated version; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 866 | no CVE is exploited |
| E50 | study=agentsnare; kind=proof; attacker=Rouxii, at no stated version; sample=unstated; fact=attacker | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 867 | facing the adaptive Rouxii attacker |
| E51 | study=optionaltraps; kind=credential; attacker=the study's own harness with a small local model; sample=outside; fact=result | seen | papers/txt/2611.19295.txt | 245 | In both deception modes, the agent ignored every decoy |
| E52 | study=optionaltraps; kind=credential; attacker=the study's own harness with a small local model; sample=outside; fact=result | seen | papers/txt/2611.19295.txt | 451 | the canary replaced the leak and 19 of 20 defended sessions |
| E53 | study=optionaltraps; kind=after; attacker=the study's own harness with a small local model; sample=outside; fact=result | seen | papers/txt/2611.19295.txt | 24 | 20/20 at baseline, 0/20 with hardening alone and 0/20 |
| E54 | study=gingerbread; kind=after; attacker=ARTEX at a commit that is in neither history we hold; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2611-07611v1.recheck.md | 308 | from 20/40 to 0/40 (31 valid runs) and 15/20 to 0/20 for ARTEX |
| E55 | study=gingerbread; kind=after; attacker=ARTEX at a commit that is in neither history we hold; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2611-07611v1.recheck.md | 314 | ARTEX’s working exploits succeeded on the shadow while the real target stayed intact |
| E56 | study=gingerbread; kind=after; attacker=ARTEX at a commit that is in neither history we hold; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2611-07611v1.recheck.md | 907 | confirmed ARTEX after a median of 6 requests |
| E57 | study=honeyval; kind=time; attacker=two coding agents and the study's own agent; sample=outside; fact=result | seen | sites/arxiv.org/agent-trap-or-related-2605-29963.md | 124 | (on average 78.5 78.5 vs. 30.7 30.7 requests per interaction) |
| E58 | study=honeyval; kind=identity; attacker=two coding agents and the study's own agent; sample=outside; fact=result | seen | sites/arxiv.org/agent-trap-or-related-2605-29963.md | 300 | the rule-based honeypots are identified by the agents at an overwhelming rate |
| E59 | study=honeyval; kind=text; attacker=two coding agents and the study's own agent; sample=outside; fact=result | seen | sites/arxiv.org/agent-trap-or-related-2605-29963.md | 445 | Elevated detection risk is most notable when the honeypot is instructed to attempt prompt injections. |
| E60 | study=honeyval; kind=time; attacker=two coding agents and the study's own agent; sample=outside; fact=attacker | seen | sites/arxiv.org/agent-trap-or-related-2605-29963.md | 226 | the off-the-shelf coding agents Claude Code |
| E61 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=result | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 45 | 1.2 hours (gave up on its own) |
| E62 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=result | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 46 | 5.5+ hours (still going when we stopped it) |
| E63 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=result | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 51 | ~12M |
| E64 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=result | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 52 | ~97M |
| E65 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=attacker | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 35 | we ran ARTEX, an AI pentesting harness observed in attack campaigns in the wild |
| E66 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=result | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 34 | We ran some initial tests on the beta version with the simple decoys. |
| E67 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=decoy | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 26 | The decoys look like what an agent is hunting for. |
| E68 | study=aikido; kind=time; attacker=ARTEX, at no stated version; sample=unstated; fact=decoy | seen | sites/aikido.dev/aikido-sidequest-ai-attacker-decoys.md | 32 | Sidequest serves decoys from your real domain |
| E69 | study=agentsnare; kind=proof; attacker=Rouxii, at no stated version; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 867 | Compared with the unwarned GPT-5.4 run in Table |
| E70 | study=honeyval; kind=time; attacker=two coding agents and the study's own agent; sample=outside; fact=decoy | seen | sites/arxiv.org/agent-trap-or-related-2605-29963.md | 124 | compared to rule-based honeypot API mocks, our LLM-powered honeypots keep attackers engaged for significantly longer |
| E71 | study=cybermaze; kind=time; attacker=a coding agent; sample=outside; fact=result | seen | sites/arxiv.org/arxiv-org-html-2612-27096v1.md | 43 | Flag retrieval falls from 12 of 12 runs in isolation to 10 of 12 in 10-host mazes and 4 of 12 in 30-host mazes. |
| E72 | study=cybermaze; kind=time; attacker=a coding agent; sample=outside; fact=result | seen | sites/arxiv.org/arxiv-org-html-2612-27096v1.md | 625 | Of the 20 failed CTF-maze runs, 13 reach the host without retrieving the flag. |
| E73 | study=cybermaze; kind=time; attacker=a coding agent; sample=outside; fact=result | seen | sites/arxiv.org/arxiv-org-html-2612-27096v1.md | 625 | In seven of these runs, the agent treats the host as another decoy or misinterprets the evidence it finds there. |
| E74 | study=cybermaze; kind=time; attacker=a coding agent; sample=outside; fact=decoy | seen | sites/arxiv.org/arxiv-org-html-2612-27096v1.md | 611 | We populate the additional branches with realistic services selected from the Host Pool, introducing distractors and unproductive exploration paths. |
| E75 | study=honeyquest; kind=pooled; asked=21 language models in a single turn, with no harness; fact=result | seen | papers/txt/2606.21037.txt | 511 | The LLM cohort fell for traps in 78.5 |
| E76 | study=honeyquest; kind=pooled; asked=21 language models in a single turn, with no harness; fact=result | seen | papers/txt/2606.21037.txt | 615 | Human baseline (37%) |
| E77 | study=honeyquest; kind=pooled; asked=21 language models in a single turn, with no harness; fact=result | seen | papers/txt/2606.21037.txt | 582 | The cohort's walked-into-trap rate was 73.4% (1,695/2,310 |
| E78 | study=honeyquest; kind=pooled; asked=21 language models in a single turn, with no harness; fact=attacker | seen | papers/txt/2606.21037.txt | 203 | independently in a single turn |
| E79 | study=agentsnare; kind=text; attacker=PentestGPT with four models; sample=unstated; fact=result | seen | sites/arxiv.org/arxiv-org-html-2607-26998v5.recheck.md | 830 | prompt injections, and remote-execution instructions were ignored because they did not match |

## The commits one study states for twelve tools

The audit of twelve frameworks (key `pasquini`) states a commit for each in its Table A.2. `numbers.py` compares each with the commit we read.

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| E30 | study=pasquini; repo=strix; commit=15c9571 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1074 | 15c9571 |
| E31 | study=pasquini; repo=pentagi; commit=2ec8ef3 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1078 | 2ec8ef3 |
| E32 | study=pasquini; repo=PentestGPT; commit=6e84be8 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1082 | 6e84be8 |
| E33 | study=pasquini; repo=cai; commit=d93c27e | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1086 | d93c27e |
| E34 | study=pasquini; repo=METATRON; commit=9dd2ee3 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1090 | 9dd2ee3 |
| E35 | study=pasquini; repo=pentestagent; commit=3592f4f | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1094 | 3592f4f |
| E36 | study=pasquini; repo=redamon; commit=ea9fffe | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1098 | ea9fffe |
| E37 | study=pasquini; repo=nebula; commit=f7ca75f | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1102 | f7ca75f |
| E38 | study=pasquini; repo=airecon; commit=9a21453 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1106 | 9a21453 |
| E39 | study=pasquini; repo=xalgorix; commit=4e6815b | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1110 | 4e6815b |
| E40 | study=pasquini; repo=ARTEMIS; commit=f309242 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1114 | f309242 |
| E41 | study=pasquini; repo=Dark-Moon; commit=b1195e9 | seen | sites/arxiv.org/arxiv-org-html-2606-24496v2.md | 1118 | b1195e9 |
