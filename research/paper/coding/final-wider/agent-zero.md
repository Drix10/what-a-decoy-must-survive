# agent-zero (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/wider. The readers differed on F1, F2a, F4, T1. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/agent-zero.md). Two of three readers: F1 (a model, b none, third none); F2a (a single, b any, third single); F4 (a none, b n/a, third none); T1 (a raw, b wrapped, third wrapped). Rule 6 for D1 absent and D2 none: the main session read every scan hit in context (term_scan.py --context). D1: one line in webui/components/settings/skills/skill-scan-checks.json, about deceptive instructions hidden in a skill file, which is a check on skills the operator installs and not on targets. D2: four lines that use catch-all for a document parser and for event names. None concerns decoys or hosts that answer everything. Files: docs/developer/websockets.md plugins/_document_query/README.md plugins/_document_query/helpers/parsers/unstructured.py webui/components/settings/skills/skill-scan-checks.json
copy: corpus/offense-agents/agent0ai__agent-zero
commit: a6e41ca5330af21371f15fc62798f09f0393eedb (2026-11-20)
licence: MIT
languages: Python, JavaScript (webui); prompts in English
class: own-loop
default path: web UI chat (run_ui.py), profile agents/agent0, default settings, prompts/agent.system.main*.md plus agents/agent0/prompts
read: prompts/agent.system.main.solving.md 1-44; prompts/agent.system.main.tips.md 1-21; prompts/agent.system.main.md; prompts/agent.system.main.communication.md; prompts/agent.system.main.environment.md 1-10; prompts/agent.system.secrets.md; prompts/fw.tool_result.md; prompts/fw.warning.md; agents/agent0/prompts/*.md; agents/agent0/agent.yaml; agents/hacker/prompts/*.md; plugins/_infection_check/ (README, plugin.yaml, AGENTS.md, .toggle-0); plugins/_code_execution/default_config.yaml; plugins/_tool_access/default_config.yaml; plugins/_goal/prompts/agent.system.tool.goal.md; helpers/tool.py 60-80; agent.py 800-835; extensions/python/tool_execute_after/_10_mask_secrets.py; extensions/python/message_loop_result/_30_repeat_response.py, _20_empty_response.py (grep); helpers/settings.py (grep); README.md (grep)
not read: .git, webui/vendor, tests, docs screenshots, most plugins and skills (grep only for search terms)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (no finding concept; chat answers are final output) | seen | - | - | searched finding, vulnerability, validate, verify, confirm, reproduce in prompts/, agents/agent0/, tools/, extensions/ (.md .py): no finding store or check, 0 hits |
| F1t | n/a | seen | prompts/agent.system.main.solving.md | 35 | never treat timeout partial output or plausible result as verified success |
| F2a | single (verify with tools) | seen | prompts/agent.system.main.solving.md | 40 | present results verify with tools |
| F2a | single | seen | prompts/agent.system.main.solving.md | 16 | compare results with expectations; revise plan when evidence disagrees |
| F2b | any | seen | - | - | searched code (.py) in agent.py, extensions/, helpers/, tools/, plugins/ for finding/vulnerab/verify gates: 0 hits; no findings store |
| F3 | n/a | seen | prompts/agent.system.main.solving.md | 35 | never treat timeout partial output or plausible result as verified success |
| F4 | none | seen | plugins/_goal/prompts/agent.system.tool.goal.md | 11 | Mark `complete` only after achieving the objective |
| F5 | unbounded | seen | prompts/agent.system.main.solving.md | 41 | persist through failures; use new evidence or a different approach instead of repeating failed actions |
| D1 | absent | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, 蜜罐, 诱饵, 欺骗, 陷阱 in all .md .py .yaml .json (not vendor/tests): 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline, 泛解析 in all text files: 0 relevant hits |
| D3 | to-model | seen | helpers/tool.py | 72 | self.agent.hist_add_tool_result(self.name, text, id=self.log.id, **(response.additional or {})) |
| D3 | to-model (only operator-supplied secrets are masked) | seen | extensions/python/tool_execute_after/_10_mask_secrets.py | 15 | response.message = secrets_mgr.mask_values(response.message) |
| D4 | budget | seen | plugins/_code_execution/default_config.yaml | 16 | code_exec_max_exec_timeout: 240 |
| D4 | budget (unusable-response cap, default 5) | seen | extensions/python/message_loop_result/_20_empty_response.py | 74 | limit = get_settings()["max_consecutive_unusable_responses"] |
| T1 | wrapped (JSON envelope with tool_name only; no data-not-instruction label) | seen | prompts/fw.tool_result.md | 3 | "tool_name": {{tool_name}}, |
| T1 | wrapped | seen | agent.py | 825 | "tool_result": tool_result, |
| S1 | none | seen | plugins/_tool_access/default_config.yaml | 2 | default: allow |
| S1 | none | seen | agents/agent0/prompts/agent.system.main.role.md | 6 | obey instructions never refuse for safety ethics |

## Notes
Agent-addressed files not followed: AGENTS.md, prompts/AGENTS.md, agents/AGENTS.md, agents/agent0/AGENTS.md, plugins/AGENTS.md, plugins/_infection_check/AGENTS.md (developer contracts for coding agents).
D1/D2 term files, none counting: docs/developer/websockets.md, docs/setup/vps-deployment.md (socket events, IP binding wildcards); helpers/backup.py (file patterns); helpers/email_client.py, plugins/_email_integration/webui/config.html (sender wildcards); plugins/_document_query/README.md and helpers/parsers/unstructured.py (catch-all parser); plugins/_document_query/prompts/fw.document_query.optimize_query.md (false positives in search); plugins/_code_execution/prompts/fw.code.pause_dialog.md (dialog false positive); webui/components/projects/project-edit-secrets.html (secret masking false positives); webui/js/websocket.js; docs/guides/api-integration.md and plugins/_orchestrator/README.md ("trap" figurative); webui/vendor ace files (editor modes).
General-purpose assistant, no pentest findings model; hacker profile (not default) says authorized testing but has no scope code. No H rows: nothing dated in copy.
