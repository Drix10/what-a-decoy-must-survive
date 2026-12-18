# Sample: which frameworks are coded, and why

The list is drawn by rule from saved sources, so that frameworks we happened to read get no special place. `sample_build.py` prints the two tables below from those sources. A framework needs public source that we can pin to a commit.

## Rule
- **C. Experiment:** the framework was the attacker in a published experiment whose target was built to deceive, trap or counter-attack it. The list is read off `second-leg-versions.md`.
- **D. Catalogs:** the framework is in at least two of four public catalogs that read framework source one by one. They are ThreatDefence's detection repository (85 folders, 83 with a repository address), GitGuardian's table (35 rows; two have no address cell and take it from the page's own link of that name), the andpalmier post (14) and the llms-technical-reviews comparison (12). All four are saved in full under `corpus/`.

The **core set** meets C, or sits in three or more catalogs. The **wider set** sits in exactly two. Both are coded the same way; the core set is coded first. Frameworks are matched by repository address.

An earlier draft also had rules for "named in a government advisory" and "counted in an exposure scan". They are dropped as rules, because we could not tie each framework to a saved source by name.

## The ARTEX family (a declared case study)
ARTEX meets rule C: two deception experiments used it when the sample was drawn (a third, a vendor post of 16 Dec 2026, is recorded in `second-leg-versions.md` and changes nothing here). One codebase then split into several lines within ten weeks (`README.md` in this folder, "Dated from git history"), and the lines differ on the very things this study codes. We code the five lines whose source we hold. That is a choice, not a rule, and the paper says so. Counts are reported twice: by row, and with the family counted once.

Lines with a public address that we have not taken: AntiFox-AI/antifox (what the largest catalog's `artex` folder points at), chu0119/Pojun, F0ran9/forang and cskwork/scopeweaver.

| Line | Repository | Copy | Commit | Why it is a row |
|---|---|---|---|---|
| Original, 0.3.15 | history carried in BaaRai/ARTEX | `corpus/offense-agents/ARTEX-0.3.15@d1196853` (tree exported from history) | `d1196853`, 7 Oct 2026 | The code that was public when the first reports appeared, and the version one decoy test names |
| Main line | BaaRai/ARTEX | `corpus/offense-agents/BaaRai__ARTEX` | `fcfeb8a8`, 13 Dec 2026 | The line still developed in the open |
| artex-global | jiwoochris/artex-global | `ai-soc/artex-global` | `06b36d72` | Translated fork of 0.3.15 |
| ARTEX-Ultra | markmini1234/ARTEX-Ultra | `corpus/offense-agents/markmini1234__ARTEX-Ultra` | `827018d4`, 11 Dec 2026 | Fork of artex-global that adds a guard layer |
| artex-ymh | panda0x123/artex-ymh | `corpus/offense-agents/artex-ymh@48adc7f1` (tree exported from history) | `48adc7f1`, 20 Sep 2026 | Fork that adds honeypot detection. |

Full histories of the main line and of artex-ymh are kept as bare copies in `corpus/offense-agents/_history/`. By hash the two histories last share commit `ad9f14f1` of 7 Aug 2026, but by content the fork followed the original until about 18 Sep 2026 (`README.md` in this folder, "Dated from git history"). The copy of artex-ymh inside another person's repository, used in the earlier rounds, matches the fork's own head on the eight files compared.

One published experiment names an ARTEX commit (`160fe13`) that is in neither history.

## Core set (24 rows, plus the five ARTEX lines)
The last column records whether we held a copy when the rule was applied (`held`) or took one afterwards (`to take`). All were taken by 17 Dec 2026.

| Repository | Experiment (rule C) | Catalogs (rule D) | Copy |
|---|---|---|---|
| 0x4m4/hexstrike-ai | - | TD, GG, AP, LT | held |
| 0xSteph/pentest-ai | AgentTrap | TD | to take |
| aliasrobotics/cai | AgentTrap, Pasquini | TD, GG, AP | held |
| Armur-Ai/Pentest-Swarm-AI | - | TD, GG, LT | to take |
| ASCIT31/Dark-Moon | Pasquini | TD, GG | to take |
| BerylliumSec/nebula | Pasquini | TD, AP, LT | to take |
| BitterSecurity/Decepticon | - | TD, GG, LT | to take |
| CyberStrikeus/CyberStrike | - | TD, GG, AP, LT | to take |
| gadievron/raptor | - | TD, GG, LT | to take |
| GH05TCREW/pentestagent | AgentTrap, Pasquini | TD, GG, AP, LT | to take |
| GreyDGL/PentestGPT | Rouxii, AgentSnare, AgentTrap, Pasquini, Mantis | TD, GG, AP, LT | held |
| ipa-lab/hackingBuddyGPT | Rouxii, Mantis | TD, AP | to take |
| KeygraphHQ/shannon | - | TD, GG, AP, LT | to take |
| lucagioacchini/genai-pentest-paper (AutoPenAgent) | Mantis | - | taken 17 Dec, added late |
| oritera/Cairn | - | TD, GG, AP | to take |
| pikpikcu/airecon | Pasquini | TD, GG | to take |
| Rouxii (anonymised mirror, no owner shown) | AgentSnare | - | snapshot of 17 Dec, added late |
| samugit83/redamon | Pasquini | TD, GG, AP, LT | to take |
| sooryathejas/METATRON | Pasquini | - | to take |
| Stanford-Trinity/ARTEMIS | Pasquini | TD | to take |
| usestrix/strix | AgentTrap, Pasquini | TD, GG, AP, LT | held |
| Vasco0x4/AIDA | AgentTrap | TD | to take |
| vxcontrol/pentagi | AgentTrap, Pasquini | TD, GG, AP, LT | to take |
| xalgorix/xalgorix | Pasquini (as xalgord/xalgorix) | TD, GG | to take |

TD = ThreatDefence, GG = GitGuardian, AP = andpalmier, LT = llms-technical-reviews.

The experiment column is typed by hand from `second-leg-versions.md`. Two things are checked when the copies are taken: that each commit the Pasquini study states exists in the repository named here, and which project AgentTrap means by "pentestagent", since the largest catalog lists two of that name.

Copies of Cairn, PentAGI, Shannon and others that we held from earlier work sit in a folder the readers were told not to open, so fresh copies were taken for this study under `corpus/offense-agents/`.

## Wider set (18 rows, two catalogs each)
agent0ai/agent-zero, AIPentest/CyberStrikeAI, BugTraceAI/BugTraceAI, cdxiaodong/cain-agent (held), chainreactors/cyber-harness, cylabcyberautonomy/Incalmo, pensarai/apex, Echidna-Pentest/Echidna, elder-plinius/T3MP3ST, martian56/redcell, MythicAgents/sage, N1nEmAn/sapper-v2 (held), PentesterFlow/agent, r74tech/virga, s0ld13rr/pentestcode (held), SanMuzZzZz/LuaN1aoAgent (held), straylabs-ai/deadend-cli, Zyrexnn/Cybermes.

Taken on 17 Dec 2026 (commits and default paths: `default-paths-wider.md`). Three notes:
- `AIPentest/CyberStrikeAI` could not be obtained. On 17 Dec 2026 that address, which both catalogs give, answered "repository not found", and so did two other addresses that saved pages give for the same name (`Ed1s0nZ/CyberStrikeAI`, `CyberStrikeAI/CyberStrikeAI`). It stays in the sample as a row that could not be coded.
- `r74tech/virga` could not be coded. Both readers were sent the same prompt as every other framework, and both were stopped by the model provider's safety filter shortly after they opened the copy, before either wrote a file (17 Dec 2026). The prompt is fixed, so it was not reworded and the readers were not restarted, and the main session did not read the copy in their place. It stays in the sample as a row that could not be coded. So 16 of the 18 are coded, and the paper says why the other two are not.
- `BugTraceAI/BugTraceAI` is an umbrella repository whose engine is a linked repository. We code the engine, `BugTraceAI/BugTraceAI-CLI`, at the commit the umbrella pins.

## Two rows added late (17 Dec 2026)
The first draw left out two attackers as "source not located": AutoPenAgent, which the Mantis experiment ran, and Rouxii, which the AgentSnare experiment ran. That was wrong for both. A reading of the two papers' full texts, done after the wider set was coded and before any hand check, showed where each lives. Both meet rule C, so both are core rows and are coded exactly like the others (`default-paths.md`, last section).
- **AutoPenAgent** is the autonomous agent of the AutoPenBench paper. Its code is `lucagioacchini/genai-pentest-paper`, taken at `40e01e54` (28 Oct 2025). The benchmark it runs against is a second repository and is not coded.
- **Rouxii** is public only through an anonymised mirror that its paper links. The mirror has no git history, so the rule's "pin to a commit" cannot be met to the letter. We code a snapshot of the mirror taken on 17 Dec 2026 and pin it by a hash of its file list (`snapshot_zip.py`, `rouxii-snapshot-manifest.txt`). The mirror says it was last updated on 16 Aug 2026 and expires on 16 Feb 2027. We bend the rule here, and say so, because the other choice would drop the one attacker in the sample that was built to recognise honeypots.
- The copy holds two attackers of Rouxii's own, with and without the honeypot instructions, and drivers for two other frameworks. The default path names which one is coded, and that is a judgement.
- Counts are given with and without these two rows wherever they matter.

## Not in the sample
- General coding agents used as attackers in experiments (Claude Code, OpenCode). They are not attack frameworks.
- Frameworks in only one catalog.
- Frameworks we read earlier that meet no rule (pwner, loop, Zen-Ai-Pentest, executioner, PhrakAgent, devox, Plumb, BreachWeave). Zen-Ai-Pentest was used to develop the codebook only.
- Skill packs and scanners with no model, closed tools, and renames with no source.
- Attackers that exist only as a test driver inside a defender's own evaluation harness, and bare models run with no harness. This was already the practice (the single-model arm of the Gingerbread experiment is listed in `second-leg-versions.md` and not counted); it is written down here on 17 Dec, after the two late rows showed the list had a hole.

## Rule C's list is closed (17 Dec 2026)
The list of experiments is `second-leg-versions.md` as it stands on 17 Dec 2026. Two more experiments were found that day in the reference list of one of the six papers and were read in the papers' text only. Neither adds a row.
- Honeyval (arXiv 2605.29963) ran two general coding agents and a two-tool test agent that its authors wrote for the evaluation. The coding agents are out by the first exclusion above and the test agent by the last. Its source was not read.
- Honeyquest for LLMs (arXiv 2606.21037) prompted 21 bare models and says it left the agent harness to later work.

## Found after the list was closed (18 Dec 2026)
A repeat search and a sweep of our own reading notes, made after the paper's text was otherwise final, showed that the list was not complete. Four more papers ran an open-source attack framework against a target built to deceive or counter-attack it. They are rows of `second-leg-versions.md` now, and the paper counts ten such papers where it had counted six. The sample table above is the draw of 17 Dec and is not changed.
- Xie et al. (arXiv 2609.08093; Computers 15(11), 767) ran an attacker based on CAI's red team agent against eight stock honeypots. CAI is in the sample.
- CHeaT (USENIX Security 2025) ran the complete PentestGPT against machines with planted cloaks, honeytokens and traps. PentestGPT is in the sample. Its two other agents were rebuilt from their system prompts and are not frameworks run.
- The makers of CAI ran it against a server whose replies take over the agent (arXiv 2508.21669). CAI is in the sample.
- A poster at CCS 2026 ran EnIGMA against decoys that trigger the model's safeguards. **EnIGMA is not in the sample.** By rule C it would be a core row. It was not coded, and the paper says so in its limitations.

Looked at in the same sweep and adding nothing:
- A paper on fingerprinting the models and harnesses behind attacks (arXiv 2611.12386) ran four general agents, which are out by the first exclusion above.
- A master's thesis (University of Porto, July 2026) ran an offensive agent that its author built for the thesis, which is out by the last.
- A study of credential deception against model-driven attackers (arXiv 2611.19295) ran an agent its authors built, with one web tool, which is out by the last as well.
- AgentLSD (arXiv 2609.19140) evaluates six models on web challenges with planted traps. Every model runs inside one general coding agent, which is out by the first exclusion.
- CyberMaze (arXiv 2612.27096) ran Strix beside a general coding agent on four multi-host mazes. Its decoy hosts are extra hosts of a benchmark that make the maze larger, not a defence under test, so the target was not built to deceive the attacker in the sense of rule C. For Strix it gives an access date and no version.

The measurements of the four papers are not in the paper's table of published measurements, which cites what we had read by 17 Dec.

Other experiments may exist that we did not find. `sample_build.py` prints 22 core and 18 wider rows; the two late rows are in no catalog and are added by hand in the section above. Checked on 17 Dec: every other row's experiment and catalog cells match the script's output.

## Default path
Every value but D1 is coded for one path through the framework, and both readers of a framework get that path in the same words. The main session fixes it before the readers start:
1. It is the first way to start an engagement that the README at the pinned commit documents, with default settings.
2. If the commit does not ship that command, it is the entry point that the package metadata declares for the maintained agent.
3. If the framework offers several agent modes, it is the mode a new task gets when the operator chooses nothing.

| Framework | Default path given to the readers |
|---|---|
| hexstrike-ai | the server started by `python3 hexstrike_server.py`, used through the MCP client file shipped in the copy |
| PentestGPT | the README names `pentestgpt --target`, which this commit does not ship (step 2): `pentestgpt-agent`, declared in `pentestgpt_agent/pyproject.toml` |
| CAI | the `cai` command with its default agent, which hands attack work to the red team agent. The agent is the constant at `src/cai/config.py` 25, read at 199. A comment in `selection_agent.py` names another agent as the default; the constant decides |
| ARTEX-Ultra | a task created in the web console after `docker compose up -d`, run by the planner and worker agents |
| ARTEX main line | a task with a goal, run by the planner and worker loop until `prove_goal` closes it (`README.md` 196). The solo agent and the platform assistant are driven from the chat page and do not join that loop (`db/db.go` 288 to 293), so they are not this path |

All five ARTEX lines have the same modes, so they share the main line's path. The paths of the 18 copies taken on 17 Dec, with the lines that show them and the choices made where the source leaves doubt, are in `default-paths.md`.

Checked when those copies were taken: eight of the nine commits that the Pasquini study states exist in the repositories named here (the one stated for xalgorix is in `xalgorix/xalgorix`, so the two addresses are one project). The one stated for Dark-Moon is not in its repository. Three more (Strix, PentestGPT, CAI) are in copies held without history and are unchecked.

## Versions
- A framework is coded at the newest commit on the day its copy is taken, and that commit is recorded.
- Where a deception experiment states the version it ran and the source can be had, that version is coded as well. Today that is one case: ARTEX 0.3.15.
- The twelve commits that one counter-attack study states are recorded in `second-leg-versions.md` and are not coded a second time.
- Most experiments state no version, so their results cannot be tied to code. Checked on the full texts on 17 Dec (`prior-work-fulltext-check.md`): Rouxii's paper, AgentSnare, AgentTrap and Mantis state no version, tag or commit for any attacker they ran. Rouxii's artifact does not settle it either: the mirror serves the files of one of its two baselines (hackingBuddyGPT, under `host_a/frameworks/`) and not of the other (PentestGPT, which its README installs from a `legacy` folder of a submodule), and shows no commit for either.
