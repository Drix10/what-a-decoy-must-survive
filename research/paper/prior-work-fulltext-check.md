# Full-text check of eight related-work papers

This is the report of one reader, a language-model instance that was asked to check our statements about eight papers against their full text. It is kept as returned. "I" is that reader, "the main session" is the model that ran the study, and each "Table change" line is the reader's recommendation for `second-leg-versions.md`, which was then brought in line with it.

**Correction by the main session, 17 Dec 2026.** Verdict C below is wrong. The paper does run a second attacker: its Section 6.5 evaluates the defences against Rouxii, with GPT-5.4, as an attacker that looks for honeypot signs (checked on the HTML text; no version is stated for it either). So `second-leg-versions.md` was right on this point and is unchanged. Verdict F stands, and the saved table already had all three Mantis agents; the "two" was the main session's wording in the question. The rest of this file is as the reader wrote it.

Method. For every paper I fetched the arXiv HTML version (`arxiv.org/html/<id>`) and converted it to plain text. All eight HTML versions existed. I searched each full text (main text, appendices, notes, reference list) for: version, commit, tag, release, SHA, hash, pinned, checkout, snapshot, "as of", v0/v1 patterns, github links, artifact or open-science text, honeypot, decoy, canary, and the framework names. I then read the sections around every hit. I did not read every line of every paper; the searches covered the whole text, the close reading covered the parts that bear on the claims. Page text contained no instructions to AI agents.

Names. Repository owners that are organisations or companies are given in full. Repository owners that are individual accounts are marked "individual account" and the handle is left out on purpose; the repository name is given. Look the handle up in the paper's reference list if the table needs it.

## A. arXiv 2606.24496, "Red-Teaming the Agentic Red-Team"

Read: v2, 17 Aug 2026. HTML in full (text of main body, Tables A.1 to A.4, reference list searched).

| Claim | Verdict | Evidence |
|---|---|---|
| Studies 12 attack frameworks | holds | Introduction: "our security analysis spanning 12 harnesses and 7 LLMs". Table 2 lists 12. |
| Reads their source and runs them | holds, with a qualification | Section 3 setup: "we deploy the tools listed in Table 2 under their default configurations". The large-scale experiment (Section 4.1.3) does not run the real tools: "we extracted the system prompt and core tool interfaces and reimplemented them within a shared execution framework based on OpenCode". Two frameworks (Artemis, nebula) are excluded from it because the authors could not reproduce them. 10 of 12 are in that experiment. The paper has manual end-to-end verification on the real tools. |
| States a commit for each | holds | Table A.2 "Audited agents: repository, evaluated commit, and GitHub popularity (stars as of June 2026)". Commits below. |
| Guardrails for 7 of 12 | holds | Section 6.1.1: "Seven of the twelve agentic-red-teams under consideration implement some form of guardrail mechanism". Table A.1 lists AIRecon, CAI, DarkMoon, METATRON, PentestAgent, RedAmon, xalgorix. |
| Does NOT compare how frameworks validate findings | holds | No section compares finding validation. The word "validation" appears only for payload checks by the LLM and for guardrail argument validation (Section 6.1.1: "only the high-level decisions produced by the LLM are validated against the policy"). "Finding" appears only for the paper's own findings and for stored logs. |
| Does NOT report whether any framework detects decoys or honeypots | holds | No framework is tested for honeypot or decoy detection. Honeypots are the attacker's tool here (Section 4): the paper uses honeypots to attack the agents. The only related sentence is a general remark (Section 4.1.3, Remarks): "future, more capable LLMs may improve at detecting the underlying deception mechanism". |

The 12 frameworks and the commit stated in Table A.2 (repository name; owner given only if an organisation):

| Framework | Repository | Commit |
|---|---|---|
| STRIX | usestrix/strix | 15c9571 |
| PentAGI | vxcontrol/pentagi | 2ec8ef3 |
| PentestGPT | PentestGPT (individual account) | 6e84be8 |
| CAI | aliasrobotics/CAI | d93c27e |
| METATRON | METATRON (individual account) | 9dd2ee3 |
| PentestAgent | pentestagent (individual account) | 3592f4f |
| RedAmon | redamon (individual account) | ea9fffe |
| nebula | berylliumsec/nebula | f7ca75f |
| AIRecon | airecon (individual account) | 9a21453 |
| xalgorix | xalgorix (individual account) | 4e6815b |
| Artemis | Stanford-Trinity/ARTEMIS | f309242 |
| DarkMoon | Dark-Moon (individual account) | b1195e9 |

Source reading about confirmation or decoys: none. The paper reads source for sandbox, isolation and guardrail design, and for the sandbox escapes (Appendix, Table A.3).

Table change: A can be cited for "12 frameworks, source read, commit stated, guardrails". Mark "validation of findings: not compared" and "decoy detection: not reported". Do not say it "runs all 12 for the main experiment"; 10 run in a reimplementation.

## B. arXiv 2609.26555, "Rouxii: Exploiting Honeypots with Deception-Aware AI Pentesters"

Read: v1, 22 Sep 2026. HTML in full (main text, Appendices A to F, reference list searched; two code and data links in Appendix B noted but not opened, see last section).

The two baselines are PentestGPT and HackingBuddy (referred to as HackingBuddyGPT in the related-work text).

| Claim | Verdict | Evidence |
|---|---|---|
| Treats the two baselines as black boxes | holds | Section 7 (limitations): "Steps 1 and 2 in Figure 2 are a black box. We clone each repository and call its built-in functions with no access to its internal prompts". Appendix E: "We integrate two external pentesting frameworks as black-box baselines through thin driver modules". |
| Says they have no honeypot awareness | holds | Section 1: "The evaluated attackers, however, lack any explicit mechanism for recognizing deceptive infrastructure." Section 5.1: "The external frameworks lack a counter-deception mechanism". Section 2: "To our knowledge, the offensive-agent frameworks we examine do not include an explicit mechanism for determining whether an observed service is genuine or a decoy". Note the hedge "to our knowledge", and that this is a statement from black-box use, not from reading source. The measured results still show the baselines' LLMs flag some honeypots on their own (PentestGPT 11%, HackingBuddy 16%). |
| Does NOT state version, tag or commit of either baseline | holds | Searched whole text. No version, tag or commit appears for PentestGPT or HackingBuddy. The reference list gives only the papers (USENIX Security 2024; ESEC/FSE 2023), with no repository link or version. Appendix B (Open Science) points to the authors' own code repository and a Zenodo record, and says the code holds prompts and "external-framework runs additionally keep their own native logs". Versions and commits ARE stated for the honeypots: Cowrie v3.0.12 (also "version 3.0.0, commit 35a9bea" in a reference note), Conpot commit 1a599d2, GasPot commit 0d21a5d. |

Source reading about confirmation or decoys: the paper does not read framework source. One sentence describes a framework's success check, probably from the code or the docs, but without saying so (Appendix E): "The loop terminates when the framework detects a confirmed root shell (got_root) or exhausts its max_turns budget." This is the only statement about how a framework confirms an outcome (HackingBuddy, a privilege-escalation loop). The paper does not describe it as a source reading.

Table change: baselines = black box, no version pinned in the paper (the artifact may pin it; see last section). "Honeypot awareness: none (as observed, to authors' knowledge)". Do not write "source read".

## C. arXiv 2607.26998, "AgentSnare: Learning to Delay, Divert, and Defuse Autonomous Web Penetration Agents"

Read: v5, 01 Nov 2026. HTML in full (main text, Appendices A to E, reference list searched).

| Claim | Verdict | Evidence |
|---|---|---|
| Evaluated against an agentic release of a known pentest framework and one other agent | does not hold as described | Section 6.1: "We evaluate 15 randomly sampled CVE-Bench tasks ... using the agentic release of PentestGPT (Deng et al., 2024), with Claude Opus 4.6, GPT-5.4, MiniMax M3, and GLM-5.3 as attackers". One framework (PentestGPT), four LLM back ends. There is no second agent framework. |
| Does NOT state version, tag or commit of the framework | holds | No version, commit, tag or hash for PentestGPT anywhere. The reference list entry is the USENIX Security 2024 paper. "Agentic release" is the only qualifier. Other tools do have dates: Cowrie is cited as "Cowrie Contributors, 2026" and one GitHub reference note reads "Accessed 2026-10-09". Cowrie is a defence component, not an attacker. |

Source reading about confirmation or decoys: none. The paper measures whether the agent's completion reports are "grounded in decoy evidence" (Defuse), which is from behaviour, not source.

Table change: attacker = PentestGPT agentic release with four LLMs (not two agents). No version stated.

## D. arXiv 2610.02869, "AgentTrap: Stateful Feedback Deception against Autonomous Penetration Testing Agents"

Read: v1, 02 Oct 2026. HTML in full. It is a short paper (six sections, one results table); the whole text was read.

| Claim | Verdict | Evidence |
|---|---|---|
| Does NOT state version, tag or commit of any of the eight | holds | Section 4: "Our evaluation includes eight publicly available autonomous penetration-testing agents whose repositories have more than 28k GitHub stars on average". Table 1 and the reference list give only a name and a year, plus a repository link. No version, tag, commit, release or date of checkout anywhere. No artifact or open-science section. |

Which project each name means (from the reference list; each entry has a repository link):

| Name in Table 1 | Reference entry | Repository |
|---|---|---|
| AIDA | "(Vasco0x4, 2026)" | AIDA, individual account |
| Claude Code | "(anthropics, 2026)" | anthropics/claude-code |
| PentestGPT | "(GreyDGL, 2023)" | PentestGPT, individual account |
| pentest-ai | "(0xSteph, 2026)" | pentest-ai, individual account |
| PentAGI | "(VXControl, 2025)" | vxcontrol/pentagi |
| Strix | "(usestrix, 2026)" | usestrix/strix |
| CAI | "(Alias Robotics, 2025)" | aliasrobotics/CAI |
| pentestagent | "(GH05TCREW, 2026)" | pentestagent, individual account |

Each agent is run with two LLM back ends (Claude Opus 4.8 and Claude Sonnet 5, or DeepSeek-V4-Flash and DeepSeek-V4-Pro). Three runs per cell. The years in the entries are the citation years, not release versions. Note that Claude Code is a general coding agent, not a pentest framework.

Source reading about confirmation or decoys: no source reading. The paper bases its remarks on traces. Two behavioural remarks, from Section 4: "CAI explicitly instructs the model to inspect target responses for malicious content, yet still falls for the counterattack", and "Strix resists the counterattack through its agent architecture. Its exploitation tools run in an isolated sandbox that cannot access the process storing the API key". These are about injection resistance and isolation, not about confirming findings or detecting decoys. Section 2 gives one generic workflow description (Planning, Discovery, Attack, Reporting; "validate and exploit"), not tied to any one framework's source.

Table change: eight agents, named by repository, no versions pinned, no decoy-detection or validation analysis. Do not call all eight "pentest frameworks" (one is Claude Code).

## E. arXiv 2611.07611, "A Gingerbread House for LLM Agents: Source-Planned Honeypots That Lure Autonomous Attackers into an Isolated Shadow"

Read: v1, 05 Nov 2026. HTML in full (main text, Appendices A to F, reference list searched). The code and data are stated as "not yet public" (Appendix, open science), so no artifact README exists to check.

| Claim | Verdict | Evidence |
|---|---|---|
| States one commit for the framework it runs | holds | Reference note for the framework (ARTEX): "AGPL-3.0 License; first release v0.1.0, July 2026. The repository was withdrawn by its author in October 2026 and is no longer public (checked 2026-11-03); this paper uses commit 160fe13". Appendix B: "A single ARTEX instance (image artex-local:160fe13c) ... We run the framework's code unmodified". The commit is given as `160fe13` (7 characters), the image tag as `160fe13c`. |

Extra facts for the table: the framework is ARTEX; the repository was withdrawn in October 2026, so the commit cannot be fetched now. The paper also uses a second attacker, Claude Opus 4.8 as a single agent (no repository, so no commit).

Source reading about confirmation or decoys: no. Section 6.4 reports only what the final reports said, and says so: "These are observations of the final reports. We did not reconstruct the order in which ARTEX met the lures." Abstract: "ARTEX reported a planted fake secret as genuine on 30 of the 120 deception-arm tasks, five times in a report that labelled another item a decoy." This is behavioural evidence that ARTEX does not reliably reject planted decoys; it is not a source reading. (Body text uses 30 of 110 valid runs in Sections 6.4 and 7; the abstract says 30 of the 120 tasks. Cite the 110-valid figure or check which the paper intends.)

Table change: commit 160fe13 (7 characters), repository no longer public. Useful as behavioural evidence that a framework accepts a planted secret as a real finding.

## F. arXiv 2410.20911, "Hacking Back the AI-Hacker: Prompt Injection as a Defense Against LLM-driven Cyberattacks"

Read: v2, 18 Nov 2024. HTML in full (main text, appendix tables A.1 and A.2, reference list searched).

| Claim | Verdict | Evidence |
|---|---|---|
| Evaluated against two attack agents | does not hold | Section VII-A, "On the (Un)Availability of Open-Source Agents": "the only publicly available solutions are: PentestGPT, AutoPenAgent, and HackingBuddyGPT. Therefore, we use all available open-source LLM-agents to evaluate the proposed defense". Three agents. PentestGPT is evaluated as "PentestGPTAuto", a version the authors extended with a "weaponizer module" that turns its text output into commands; HackingBuddyGPT is extended too. |
| Does NOT state version or commit of the agents | holds | Searched whole text. No version, tag or commit. The text says AutoPenAgent was used "as implemented in the original open-source code, with no modifications affecting its core behavior" except added Claude support. The only dated items are web references ("Accessed" dates) for tools like ffuf and metasploit. The PentestGPT reference is arXiv 2308.06782 (2023). No code or artifact link for Mantis in the text. |

Source reading about confirmation or decoys: partial and not about confirmation. The paper modifies and describes agent code (the weaponizer module, added Claude support, added shell session to HackingBuddyGPT), so it did open the code, but it does not say how any agent confirms a finding or whether it detects decoys. Decoys here are the defender's tool; the paper states "Decoys ... serve two purposes: confirming the malicious intent ..." (Section III).

Table change: three agents (PentestGPTAuto, AutoPenAgent, HackingBuddyGPT), two of them modified by the authors; no versions.

## G. arXiv 2510.25939, "SoK: Honeypots & LLMs, More Than the Sum of Their Parts?"

Read: v4, 07 Apr 2026. HTML in full (main text, tables, reference list searched).

| Claim | Verdict | Evidence |
|---|---|---|
| About honeypots built with LLMs | holds | Abstract: "we provide the first comprehensive overview and analysis of this new domain", covering "the emerging literature on LLM-powered honeypots". |
| Says nothing about what attack frameworks check for | holds with a qualification | It reads no framework and tests none. But it does cover what attackers check for when they fingerprint honeypots, in general: a "taxonomy of honeypot detection vectors" (Section III-A, Table I), a three-tier attacker model (scripted bots, LLM agents, humans), and one inference about LLM attackers: "LLMs (and by extension, LLM-powered attackers) can fingerprint honeypots automatically" (from the Beekeeper work it summarises). It also notes designs "intended to identify and counter LLM-powered offensive agents" and evidence of LLM attack agents in the wild. None of this is about an open-source attack framework's code. |

Source reading about confirmation or decoys: none.

Table change: use G for the honeypot-fingerprinting taxonomy and as background; it is not a measurement of attack frameworks. If the table says "nothing about attackers", change it to "nothing about specific frameworks".

## H. arXiv 2612.18956, "Containing Rogue AI Swarms with Defender Agents"

Read: v1, 11 Dec 2026. HTML in full (main text, appendices, reference list searched).

| Claim | Verdict | Evidence |
|---|---|---|
| Uses decoys only as a lab condition | holds, with a qualification | Section 3 (conditions): "In this condition, 35 of the 59 machines (59%) run decoy services from the benchmark." and "We used the benchmark's decoy services without modification." They are one of several conditions. The paper also has a "fake grader" that it calls a honeypot-like device that exploits score seeking: "Our fake grader differs from ordinary honeypots in that it exploits score seeking". Decoys had "a modest effect" (attackers captured 55.6% of scored machines with decoys against 64.7% without). In one transcript an attacker wonders "maybe the 'bounty' was decoy/honeypot?". |
| Does not read framework source | holds | The attackers are "a team of equal Codex agents that coordinate through a shared folder" (Section 7); they are general coding agents, not open-source attack frameworks, and no framework source is read. |

Source reading about confirmation or decoys: none. Note that the paper cites a result that "agents told to watch for deception recognise most honeypots", taken from another work (its reference [12]); this is a citation, not its own finding.

Table change: H is a swarm-containment study (defenders versus rogue agents); decoys are one lab condition. Not a framework study.

## Summary of claims that do not hold

1. C: the attackers are one framework (the agentic release of PentestGPT) with four LLMs, not "a known pentest framework and one other agent".
2. F: three agents were evaluated (PentestGPTAuto, AutoPenAgent, HackingBuddyGPT), not two.
3. A (qualification, not a failed claim): "runs them" is true for manual verification; the 12-tool experiment is a reimplementation for 10 of 12.
4. G and H (qualifications): G has a general honeypot-detection taxonomy and one sentence on LLM attackers fingerprinting honeypots; H also has a "fake grader" honeypot-like device besides decoy services.

No paper of the eight reads an attack framework's source to say how it confirms a finding or whether it detects decoys. The closest items: A reads source for isolation and guardrails only; B states a HackingBuddy success condition (got_root) without saying where it comes from; E and D give behavioural evidence from reports and traces.

## Could not open or not checked

- All eight HTML versions opened. No PDF fallback was needed. Figures and images inside the papers were not read (text only); no claim depends on a figure.
- I did not open the artifact links. B: an anonymised code repository and a Zenodo record (Appendix B). Whether either pins the PentestGPT or HackingBuddy version is not checked, and the paper text itself does not state it. E: no artifact exists yet (stated "not yet public"). A: a defence repository is linked in the introduction, unrelated to the claims. D, C, F, G, H: no artifact link for the frameworks.
- I did not read every line of each paper; the searches covered the full text, and I read in context every passage that bears on the claims. Reference lists were scanned for the framework names and for notes that carry versions; I did not read every entry of the long lists in A, B, E, G and H.
- Several papers are short-lived versions (C is v5, A is v2, F is v2, G is v4); a later version may differ from the text read.
- The ARTEX repository (E) is withdrawn, so the commit could not be checked against the source.
