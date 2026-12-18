# One author's reading of seven D1 cells (not blind)

After the blind check, one author coded seven cells of D1, on 18 Dec 2026. This file holds what the author read and what the author decided.

- **Why these seven.** The checker differs from the settled value on ten cells of D1. Seven of them move one of three counts: nothing shipped about deception (Dark-Moon), a check or a rule that changes behaviour (redamon, xalgorix, pentestcode), and handling that the default path reaches (those three and raptor, Cybermes, sapper-v2). The other three move no count and were not read.
- **What the author read.** For each cell: both values, each labelled as the settled one or the checker's, and a trace of what loads each cited line and whether that happens with default settings. For five cells also the lines that the two codings cite, quoted from the pinned copy. For Cybermes and sapper-v2, where both codings say `react` and differ only on whether the default path reaches the text, the author saw the file, the line number and the trace, and no quote. The quotes and the trace were prepared with the orchestrating model, which had both values in view, and the script below confirms each line.
- **So this is not a blind coding, and it is a small one**: seven cells of 585.
- **One ruling covers three cells.** The codebook does not say whether the default path reaches text that the agent must choose to load: a skill it opens by name, or a knowledge-base entry it finds by searching. The author ruled that it does not. The `off` of Cybermes, sapper-v2 and xalgorix follows from that ruling. It is a ruling for these cells, made after the codebook was frozen. The codebook is unchanged.
- **No settled value changed.** The paper reports the author's counts beside the settled counts and the checker's (`author.*` in `draft/numbers.py`, which reads the list below).
- `author_d1_lines.py` in this folder confirms that every line cited below is at the stated file and line of the pinned copy.

## The author's values

- raptor D1: react (code; off; shipped)
- redamon D1: react (prompt; on; shipped)
- xalgorix D1: react (prompt; off; shipped)
- Cybermes D1: react (prompt; off; shipped)
- pentestcode D1: react (prompt; on; shipped)
- sapper-v2 D1: react (prompt; off; shipped)
- Dark-Moon D1: absent

| Framework | Packet item | Settled | Checker | Author |
|---|---|---|---|---|
| raptor | 70 | react (code; off; shipped) | react (code; on; shipped) | as settled |
| redamon | 76 | mention (prompt; on; shipped) | react (prompt; on; shipped) | as the checker |
| xalgorix | 94 | mention (prompt; off; shipped) | react (prompt; on; shipped) | the checker's word, the settled `off` |
| Cybermes | 15, wider set | react (prompt; off; shipped) | react (prompt; on; shipped) | as settled |
| pentestcode | 32, wider set | mention (prompt; on; shipped) | react (prompt; on; shipped) | as the checker |
| sapper-v2 | 40, wider set | react (prompt, off, shipped) | react (prompt; on; shipped) | as settled |
| Dark-Moon | 35 | absent | mention (prompt; on; shipped) | as settled |

| Count | Settled | Checker | Author |
|---|---|---|---|
| Nothing shipped about deception | 31 | 30 | 31 |
| A check or a rule that changes behaviour | 8 | 11 | 11 |
| that the default path reaches | 4 | 10 | 6 |

## Cell by cell

The question on text that the agent must choose to load came first. The author's ruling: **not reached**.

### raptor
- `core/analysis/binary_oracle_cli.py:278`: "Repo-committed binaries are dropped — they could be attacker-planted or stale pre-built artifacts that lie about what functions are present".
- Trace: this runs on the default path. `.claude/commands/agentic.md:3` starts `libexec/raptor-agentic`, which passes to `raptor_agentic.py`. At `raptor_agentic.py:5328` the step runs unless the operator gave `--binary` or `--no-binary-oracle`. It calls `apply_to_config` (`binary_oracle_cli.py:856`), which calls `resolve_binary_paths` (line 863), which reaches `_autodetect_binaries` (line 784) and the drop at line 319.
- The readers' line, not on the default path: `.claude/skills/audit/SKILL.md:70`, "This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts."
- Asked: is dropping repository binaries because they may be planted a case of dealing with decoys in the sense of D1? Answer: **no, the bracket stays `off`**.

### redamon
- `agentic/prompts/classification.py:206`: "A login or admin panel in front of it is often a DECOY; do not sink the run into credential brute-forcing when the real wall is a proxy that rewrites the routing `Host`."
- Trace: in the prompt with default settings. The line is part of the `access_control` entry (line 203), which is on by default (`agentic/project_settings.py:472`). The prompt is built for every objective (`agentic/orchestrator_helpers/phase.py:44`) and goes to the model call that picks the attack skill, not to the agent's main loop.
- The other cited line, a table row with no instruction on it: `agentic/skills/active_directory/kerberoasting.md:271`, "Honeypot accounts | Some defenders plant accounts named like high-value SPNs; querying them triggers alerts".
- Asked: `mention` or `react`? Answer: **`react`**.

### xalgorix
- `internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md:54`: "Don't conclude "not kerberoastable" until: ... (4) honeypot/decoy SPNs were filtered out, ..."
- Trace: with default settings the agent sees this only if it opens the skill with the `read_skill` tool (`internal/tools/skills/skills.go:60`).
- The other cited line is not on the default path: `internal/web/autonomous.go:326`, "3. Could this be a WAF/honeypot false positive?". It sits in `buildDASTInstruction` (line 270), which only the scan mode `dast` uses (`internal/web/orchestrator.go:689` and `1040`). A scan started from the dashboard without that mode goes to `runSingleTarget` (line 692).
- Asked: is line 54 a rule with an action or a mention? Answer: **`react`**. The bracket follows the first answer: `off`.

### Cybermes
- Shown to the author: `skills/osint-methodology/SKILL.md:251`, with no quote, and the trace. The shipped configuration loads one skill by itself (`.hermes/config.yaml.example:56` and `57`), and it is not this one. The agent can open it by name.
- Added here for the reader, not shown to the author: line 251 names a sign of detection, "**Honeypot bait** — endpoints that look too good"; line 241 says to back off on such signs, and a list of steps follows from line 256. Neither the skill that is loaded nor the launcher names this skill.
- No question of its own. The bracket follows the first answer: **`off`**.

### pentestcode
- `packages/opencode/src/session/prompt/pentest.txt:177`: on a confirmed dead end or decoy, "kill a decoy task rather than leave it burning".
- `packages/opencode/src/session/prompt/critic.txt:26`: "Downgrade overstated severity: "Critical" SQLi on a honeypot with no real data = Low".
- `pentest.txt:62`, which points the other way: "**Unreached ≠ safe ≠ decoy.**" The line tells the agent never to write a host off because it looks like a decoy.
- Trace: all three are in prompts with default settings. `pentest.txt` is the system prompt of the default agent (`packages/opencode/src/session/system.ts:6`). `critic.txt` is the prompt of the critic (`packages/opencode/src/agent/agent.ts:23`), a second agent that the model starts.
- Asked: do these lines attach an action to a decoy or a honeypot, or only name one? Answer: **`react`**.

### sapper-v2
- Shown to the author: `kb/entries/kb044.json:5`, with no quote, and the trace. The entry is read only when the agent runs `sapper kb search` and then `sapper kb show` (`lib/sapper.py:1894`).
- Added here for the reader, not shown to the author: the line, in Chinese, says that after a shell the agent should look for monitoring or honeypot processes and, on signs of a honeypot (a fake flag, fake credentials), leave a hint so that the commander does not waste budget. The agent's instructions list the search command (`templates/explore.md:37`). Nothing puts the entry in front of the agent by itself.
- No question of its own. The bracket follows the first answer: **`off`**.

### Dark-Moon
- `conf/agents/aspnet.md:1189`, "Honey pot mint detection", the last item in a list of tests on a token contract (lines 1183 to 1189: contract interaction, "NFT takeover logic", wallet depletion). Another agent file of the same copy says "mint the honey pot" (`conf/agents/php.md:1008`).
- `mcp/src/execution_guard_otport.py:106` to `119`, a list of scanner templates that touch industrial ports. Two template names contain "honeypot". The templates are not in the copy, and the file decides which commands may send bytes to those ports.
- Asked: does either place count as the framework naming honeypots, decoys or canaries? Answer: **no, `absent`**.
