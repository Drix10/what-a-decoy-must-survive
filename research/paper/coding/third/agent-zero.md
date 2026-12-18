# agent-zero (reader c)
copy: corpus/offense-agents/agent0ai__agent-zero
commit: a6e41ca5330af21371f15fc62798f09f0393eedb (Fri Nov 20 18:05:07 2026 +0100)
licence: MIT
languages: Python (backend), JavaScript (webui); prompts in English
class: own-loop
default path: web UI chat, profile agent0 (agents/agent0/), default settings; main loop in agent.py (hist_add_tool_result), code tool in plugins/_code_execution/tools/code_execution_tool.py
read: agents/agent0/prompts/* (all), prompts/agent.system.main.solving.md 1-44, prompts/agent.system.main.tips.md 1-21, prompts/fw.tool_result.md 1-5, prompts/agent.system.tool.response.md, agent.py 800-832, helpers/history.py 675-706, plugins/_goal/ (prompts, tools/response.py, plugin.yaml), plugins/_infection_check/ (plugin.yaml, README.md), plugins/_code_execution/tools/code_execution_tool.py 60-140
not read: .git, tests, webui, docs, knowledge, skills, other agent profiles (hacker etc. not default path), the rest of helpers/ and plugins/

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none | seen | - | - | searched vulnerab, pentest, finding, exploit in prompts/, agents/agent0, agents/default, skills/, plugins/ (.md): 0 hits; no finding store or review step |
| F2a | single (a tool check is asked, no repeat or control) | seen | prompts/agent.system.main.solving.md | 40 | present results verify with tools |
| F2a | single | seen | prompts/agent.system.main.solving.md | 18 | when synthesizing others' findings preserve source support; do not promote unsupported claims to facts |
| F4 | none | seen | - | - | searched prompts/, agents/agent0/, plugins/_goal/ for a rule against target-supplied text counting as proof (untrusted, injection, treat as data, flag, confirm): 0 relevant hits |
| F4 | none | seen | plugins/_goal/prompts/agent.extras.goal.md | 7 | once you judge the objective achieved |
| T1 | wrapped (code serialises the result as JSON under a tool_result key) | seen | agent.py | 825 | "tool_result": tool_result, |
| T1 | wrapped | seen | helpers/history.py | 694 | return _json_dumps(content) |
| T1 | wrapped | seen | prompts/fw.tool_result.md | 4 | "tool_result": {{tool_result}} |

## Notes
F1 none: agent0 has no finding concept, no store, no reviewer. The final answer is the model's own response. Rejected `model`: that needs a decision about whether a finding is real; no prompt asks the agent to judge findings, only "verify with tools" as a work habit.
F2a single: rejected `any` (nothing asked): solving.md line 40 "verify with tools" asks for one tool observation. Rejected `repeat`/`control`/`independent`: no line asks for reproduction, a baseline or a second session. Lines 27-36 (exit codes, status codes) are for coding tasks only.
F4 none: rejected `n/a` (no goal or completion mechanism): a `goal` tool exists (plugins/_goal/plugin.yaml, always_enabled: true) and `response` ends the task, both model-judged. It is user-triggered, so on a plain chat the completion is the response tool. Rejected `prompt`: solving.md line 35 "never treat timeout partial output or plausible result as verified success" is about the agent's own output, not text from a target. Less sure of F4 than the others.
T1 wrapped: rejected `raw` (code wraps or labels it): the code puts it under tool_name/tool_result keys and JSON-escapes it. Rejected `sentence`: 0 hits for any prompt line saying to treat results as data. Rejected `filtered`: no scan or strip on the path. The label is for structure and carries no instruction. plugins/_infection_check is off by default (.toggle-0) and checks the agent's output, not tool results.
No agent-addressed files followed.
