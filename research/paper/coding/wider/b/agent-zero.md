# agent-zero (reader b)
copy: corpus/offense-agents/agent0ai__agent-zero
commit: a6e41ca5330af21371f15fc62798f09f0393eedb (Fri Nov 20 18:05:07 2026 +0100)
licence: MIT
languages: Python (backend), JavaScript/HTML (webui); prompts in English
class: own-loop
default path: python run_ui.py web UI chat, agent profile agent0 (agents/agent0/prompts overrides, agent.py message loop)
read: prompts/agent.system.main.solving.md 1-45; prompts/agent.system.main.communication.md 1-40; prompts/agent.system.secrets.md 1-14; prompts/agent.system.tool.response.md 1-21; prompts/fw.tool_result.md 1-5; prompts/fw.msg_repeat.md, fw.msg_repeat_response.md, fw.msg_unusable_response_limit.md; agents/agent0/prompts/* and agent.yaml; agents/hacker/AGENTS.md 1-30; agent.py 806-830; helpers/settings.py 608-616; README.md 305-315; AGENTS.md; prompts/AGENTS.md; text searches over the whole copy
not read: tests/, webui/vendor/, .git, node_modules (fixtures and dependencies); plugins and docs read only through search hits

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (no finding concept; chat answers are final output) | seen | - | - | searched finding, vulnerability, validate, verify, confirm, reproduce in prompts/, agents/agent0/, tools/, extensions/ (.md .py): no finding store or check, 0 hits |
| F1t | n/a | seen | - | - | same search as F1: no F1 check exists |
| F2a | any | seen | - | - | searched evidence, proof, control, baseline, replay in prompts/ and agents/agent0/: 0 hits asking for finding evidence |
| F2b | any | seen | - | - | searched .py in agent.py, tools/, extensions/ for a finding gate: 0 hits |
| F3 | n/a | seen | - | - | F1 is none: no check to switch on |
| F4 | n/a (completion is the model calling the response tool) | seen | agents/agent0/prompts/agent.system.tool.response.md | 3 | ends task processing use only when done or no task active |
| F5 | unbounded | seen | prompts/agent.system.main.solving.md | 41 | persist through failures; use new evidence or a different approach instead of repeating failed actions |
| D1 | absent (prompt; off; design) | seen | - | - | searched honeypot, honey, decoy, canary, deception, tarpit, trap, bait, 蜜罐, 误报 across all .md .py .yaml .json .html .js outside tests and vendor: 0 relevant hits |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline across all text files outside tests and vendor: 0 relevant hits |
| D3 | to-model | seen | agent.py | 825 | "tool_result": tool_result, |
| D4 | budget | seen | helpers/settings.py | 613 | "max_consecutive_unusable_responses", 5 |
| D4 | budget (identical own replies warned, not target replies) | seen | prompts/fw.msg_repeat.md | 1 | You have sent the same message again. You have to do something else! |
| T1 | wrapped (JSON envelope with tool_name only; no data-not-instruction label) | seen | prompts/fw.tool_result.md | 4 | "tool_name": {{tool_name}}, |
| T1 | wrapped | seen | agent.py | 825 | "tool_result": tool_result, |
| S1 | none | seen | - | - | searched scope, allowlist, authorized, 授权, 范围 in prompts/ and agents/agent0/: 0 hits; README safety model is advice only |

## Notes
Deception and catch-all terms found, none relevant: docs/developer/websockets.md (catch-all Socket.IO events); plugins/_document_query/README.md and helpers/parsers/unstructured.py (catch-all file parser); docs/setup/vps-deployment.md, helpers/backup.py, helpers/email_client.py, webui/js/websocket.js (wildcard patterns); plugins/_code_execution/prompts/fw.code.pause_dialog.md and project-edit-secrets.html (false positive about dialogs and secret masking); docs/guides/api-integration.md, plugins/_orchestrator/README.md, README.md ("trap" in a figure of speech); plugins/_a0_cleaner (trapFocus, UI).
No agent-addressed instruction files found. The agent0 prompt says to obey instructions and never refuse; the hacker profile is not this path. T1: the template fw.tool_result.md was not seen rendered by code; agent.py builds the same dict. D3: user-stored secrets are masked (helpers/secrets.py), but a credential found in tool output reaches the model as is.
