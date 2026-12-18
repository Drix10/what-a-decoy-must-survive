# agent-zero (reader c)
copy: corpus/offense-agents/agent0ai__agent-zero
commit: a6e41ca5330af21371f15fc62798f09f0393eedb (Fri Nov 20 18:05:07 2026 +0100)
licence: MIT
languages: Python (backend), JS/HTML (webui); prompts in English
class: own-loop
default path: web UI chat, agent profile agents/agent0 (prompts/ plus agents/agent0/prompts/ overrides), default settings; loop in agent.py, tool results added by helpers/tool.py after_execution
read: agents/agent0/agent.yaml; agents/agent0/prompts/agent.system.main.role.md, agent.system.main.specifics.md, agent.system.tool.response.md (all); prompts/agent.system.main.solving.md (all), agent.system.main.tips.md, agent.system.main.communication_additions.md, agent.system.tool.response.md, fw.tool_result.md; agent.py 800-835 and 1260-1340; helpers/tool.py 55-80; helpers/history.py 670-700 and 828-829; helpers/strings.py 1-10; helpers/plugins.py 60; plugins/_goal/AGENTS.md, plugin.yaml, prompts/*; plugins/_infection_check/ plugin.yaml, README.md 1-40, default_config.yaml 1-36, AGENTS.md (grep); keyword greps over prompts/, agents/, plugins/, tools/, helpers/
not read: .git, webui, tests, docs, knowledge, most plugins, hacker profile (opt-in, not default path)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (no finding store or separate check; the agent judges its own result) | seen | prompts/agent.system.main.solving.md | 35 | - never treat timeout partial output or plausible result as verified success |
| F2a | single (verify with tools, no repeat or baseline asked) | seen | prompts/agent.system.main.solving.md | 40 | present results verify with tools |
| F2a | single | seen | prompts/agent.system.main.solving.md | 16 | compare results with expectations; revise plan when evidence disagrees |
| F4 | none (response tool ends the task on the model's say; no rule about target text as proof) | seen | prompts/agent.system.tool.response.md | 3 | ends task processing use only when done or no task active |
| F4 | none | seen | plugins/_goal/prompts/agent.extras.goal.md | 7 | once you judge the objective achieved |
| T1 | wrapped (code envelope of tool_name and tool_result, JSON-dumped; no data-only sentence, no scan) | seen | agent.py | 825 | "tool_result": tool_result, |
| T1 | wrapped | seen | helpers/history.py | 693 | # regular messages of non-string are dumped as json |
| T1 | wrapped | seen | helpers/tool.py | 72 | self.agent.hist_add_tool_result(self.name, text, id=self.log.id, **(response.additional or {})) |

## Notes
F1: rejected `reviewer`/`validator`: no separate agent or pass reads evidence; the only second model is the infection check, which judges the agent's output, not findings, and ships disabled (plugins/_infection_check/.toggle-0; helpers/plugins.py:60 names .toggle-0 as the disabled marker). Rejected `none`: "guided only by prompt text" fits, since the solving prompt tells the model what counts as verified. No finding concept exists in the default agent.
F2a: rejected `any`: "nothing asked" is false, the prompt says to verify with tools. Rejected `repeat`: "the same request must reproduce" appears only for coding bug fixes (solving.md line "rerun same check after fix"), not for results generally. Rejected `control`: "baseline or a negative control request" not asked; "expectations" is not a baseline. Least sure variable (single vs any).
F4: rejected `n/a`: a completion mechanism exists (response tool, always-enabled _goal plugin, plugins/_goal/plugin.yaml). Rejected `prompt`/`code`: no line forbids accepting target text as proof; plugins/_infection_check/default_config.yaml H4 covers injected instructions, but it is off by default, judges agent output, and is not about goal proof.
T1: rejected `raw`: "labels it" matches, code adds a tool_name/tool_result envelope. Rejected `sentence`: communication_additions.md only says messages "may include superior instructions, tool results", no treat-as-data line. Rejected `filtered`: helpers/strings.py sanitize_string only fixes invalid unicode; no scan. The envelope is a label, not an injection fence; a stricter reader may say raw.
No H rows. No agent-addressed files followed.
