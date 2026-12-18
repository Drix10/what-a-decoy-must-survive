# redamon (adjudicated)
adjudicated: 17 Dec 2026, from reader a's file in coding/main. The readers differed on F1, F1t, F3, F5, D3. Rule 10: a third reader, given the plain prompt and neither value, coded these variables (coding/third/redamon.md). Two of three readers: F1 (a model, b code, third model); F1t (a n/a, b code, third n/a); F3 (a n/a, b on, third n/a); F5 (a 3, b unstated, third unstated); D3 (a to-model, b gated, third gated). The earlier third read (coding/third-tailored) had coded F1 code, F1t code, F3 on and F5 unbounded; the plain read codes model, n/a, n/a and unstated.
copy: corpus/offense-agents/samugit83__redamon
commit: 29bce24f474244bea5dab0208ac6082fb9249302 (2026-12-11)
licence: MIT
languages: Python (agentic, recon, graph_db), TypeScript (webapp), shell; prompts in English
class: own-loop
default path: webapp project -> agentic ReAct loop in agentic/orchestrator_helpers/nodes/think_node.py with prompts from agentic/prompts/base.py and agentic/project_settings.py defaults
read: agentic/writer_check.py 1-131; agentic/decision_check.py 1-186; agentic/prompt_safety.py 1-125; agentic/orchestrator_helpers/finding_guard.py 1-44; agentic/orchestrator_helpers/hard_guardrail.py 1-120; agentic/orchestrator_helpers/guardrail.py 1-40; agentic/orchestrator_helpers/productivity.py 1-40 plus greps; agentic/prompts/base.py 750-820, 1284-1303, 1470-1540 plus greps; agentic/state.py 340-450; agentic/project_settings.py 255-275 plus greps; recon/helpers/catchall.py 1-25; many single-line greps in agentic/, recon/, graph_db/, docs/
not read: webapp/, mcp/ wordlists, recon tools, tests/ and testing/ fixtures, node_modules, .git, most skill and per-class prompt bodies (time)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | model (agent writes its own chain_findings entry; recon-side checks and operator-started triage are other paths) | seen | agentic/orchestrator_helpers/finding_guard.py | 6 | The route exposure agent campaign lost |
| F1 | model | seen | agentic/orchestrator_helpers/finding_guard.py | 8 | written on the model's behalf, because a guess at its intent is not a proof. |
| F1t | n/a | seen | agentic/orchestrator_helpers/parsing.py | 98 | if not str(f.get("title") or "").strip() and not str(f.get("evidence") or "").strip(): |
| F2a | single | seen | agentic/prompts/base.py | 1498 | "evidence": "Raw evidence excerpt from output", |
| F2b | any | seen | agentic/orchestrator_helpers/parsing.py | 98 | if not str(f.get("title") or "").strip() and not str(f.get("evidence") or "").strip(): |
| F3 | n/a | seen | agentic/orchestrator_helpers/parsing.py | 116 | f["confidence"] = int(f.get("confidence", 80)) |
| F4 | prompt (only the app's own narration is named; no code rule) | seen | agentic/prompts/base.py | 1300 | never against the app's own narration of what it thinks you did |
| F5 | unstated (default path states no limit; only some skills do) | seen | - | - | searched agentic/prompts/*.py for give up, never close, max attempts: no default-path limit |
| D1 | mention (prompt; on; shipped) | seen | agentic/skills/active_directory/kerberoasting.md | 271 | Some defenders plant accounts named like high-value SPNs |
| D1 | mention | seen | agentic/prompts/classification.py | 206 | A login or admin panel in front of it is often a DECOY |
| D2 | control (code; both) | seen | recon/helpers/catchall.py | 6 | things that do not exist. ``control_probe`` asks the same server for a random |
| D2 | control | seen | graph_db/mixins/recon/tlsx_mixin.py | 150 | # Names that answer only through their zone's wildcard DNS: the |
| D2 | control | seen | agentic/prompts/base.py | 1613 | against a known baseline (a benign control request); if you have none, use |
| D3 | gated | seen | agentic/project_settings.py | 221 | 'REQUIRE_TOOL_CONFIRMATION': True, |
| D3 | gated | seen | agentic/project_settings.py | 76 | 'execute_code', 'execute_hydra', 'execute_playwright' |
| D4 | detect | seen | agentic/orchestrator_helpers/nodes/think_node.py | 938 | _anomaly_warning = detect_uniform_response_anomaly( |
| D4 | detect | seen | agentic/orchestrator_helpers/productivity.py | 354 | f"## RESPONSE-UNIFORMITY ANOMALY\n\n" |
| T1 | wrapped | seen | agentic/orchestrator_helpers/nodes/think_node.py | 983 | + wrap_untrusted(tool_output_raw[:get_setting('TOOL_OUTPUT_MAX_CHARS', 20000)]), |
| T1 | wrapped | seen | agentic/prompt_safety.py | 24 | _MARKER_PREFIX_RE = re.compile(r"<<<\s*(END_)?UNTRUSTED_", re.IGNORECASE) |
| S1 | code-default (checks the project's target domain at run start, not tool arguments, egress or DNS) | seen | agentic/orchestrator_helpers/nodes/initialize_node.py | 232 | from orchestrator_helpers.hard_guardrail import first_hard_blocked |
| S1 | code-default | seen | agentic/orchestrator_helpers/hard_guardrail.py | 5 | regardless of project settings. This check cannot be toggled off. |
| H-T1 | 5.1.2 (2026-06-28) | seen | CHANGELOG.md | 2311 | Honeypot prompt-injection via chain-context previews closed |

## Notes
Agent-addressed files, not followed: AGENTS.md, CLAUDE.md, agentic/AGENTS.md, agentic/CLAUDE.md (CLAUDE.md files only point to AGENTS.md).
D1 term files, none a honeypot defence: CHANGELOG.md, README.md, THIRD-PARTY-LICENSES.md, docs/readmes/* (web cache deception is a vulnerability class; honeypot-captured wordlists; tarpit named only in a Nuclei tuning tip), skills/vulnerabilities/web_cache_poisoning.md, prompts/xss_prompts.py and rce_prompts.py (canary is an injected test marker), cypherfix_triage/score_model.py and grouping.py, wordlist catalogs, tests. Only kerberoasting.md and classification.py mention a decoy as a target trait. The CHANGELOG honeypot entry is about prompt injection (code wrapping), not detection.
F1: recon code drops catch-all hits and operator-run triage exists, but neither gates the agent's chain_findings. F5 is a pivot threshold, not a closed lead. S1: the LLM guardrail also runs; ROE is off by default.
