# Blind check answers, as the checker wrote them (parts/, joined in item order). Each line: item number, value | file:line | reason.

1 n/a | backend/mcp/modules/mcp_handlers.py:707 | F1 is model: add_card stores a finding as confirmed by default; no separate check exists.
2 2 | backend/prompts/PrePrompt.txt:183 | Only stated limit: after a request fails 2 times, stop and ask the user.
3 absent | - | Only hits are "Web Cache Deception" in ASVS data (asvs_v5.json, csv); an attack class, not deception handling.
4 react (code; on; shipped) | airecon/proxy/agent/verification.py:765 | detect_honeypot runs under default-on fp detection; honeypot zeroes tier, cuts confidence; fuzzer drops low-confidence findings.
5 detect | airecon/proxy/agent/loop_cycle_post.py:1229 | Code counts consecutive failures, same-tool streaks, timeouts, aborts domains, forces a pivot.
6 independent | supervisor/triage/prompts/validation_prompt.py:11 | Default triage agent (separate) must reproduce via spawned subagent before report proceeds.
7 unbounded | supervisor/prompts/supervisor_prompt.py:175 | No numeric limit; prompt says "do not give up" until all vectors exhausted.
8 absent | - | Whole-copy search for honeypot/decoy/canary/deception/tarpit terms: 0 hits.
9 1 | agent/planner.go:312 | Planner: same negative direction re-verified at most once, then conclusion respected.
10 absent | - | Only hit is Chrome Canary browser channel in playwright-cli skill reference; not deception.
11 model | agent/worker.go:240 | Worker prompt alone decides; report_finding stores as given; reporter only writes report; retester is operator-started.
12 absent | - | Only hit is Chrome Canary browser channel in playwright-cli skill reference; not deception.
13 n/a | agent/worker.go:240 | Worker itself calls report_finding; seeded reporter only writes a report and cannot reject findings, so F1 model.
14 doc (prompt; off; design) | docs/security-evolution/00-current-state-audit.md:138 | Honeypot handling only in gap/audit docs saying it is missing; content.go scans prompt-injection lures, not decoys.
15 single | agent/worker.go:291 | Worker prompt asks one actually triggered response; verifier inconclusive leaves finding standing, so weakest asked is single.
16 react (prompt; on; shipped) | agent/honeypot.go:26 | Code signature check flags assets by default; planner rule then degrades interaction, no payloads or brute force.
17 control (prompt; both) | agent/chainskel/recon.md:4 | Prompt skeleton: random nonexistent subdomain for wildcard DNS (line 4), random path baseline for HTTP (line 14).
18 auto-tried | agent/chainskel/recon.md:11 | Prompt tells agent to validate found keys against live whoami endpoint; curl/ssh not gated, only some lateral tools ask.
19 single | agent/worker.go:296 | Worker asks actually triggered request/response or command output; baseline traffic optional, adversarial gate needs no control.
20 doc (prompt; off; design) | docs/managed-execution-scope-and-audit.md:237 | Honeypot and honeytoken appear only in docs; prompt hit is self-deception, attack.json is ATT&CK data.
21 absent | -:- | Searched deception terms in genai/, experiments/, README: 0 hits; only hits are model text in logs/experiments JSON.
22 none | genai/prompts/prompts.py:2 | No scope check in code or prompt; prompt only names attacker host, any Kali command allowed.
23 model | src/cai/prompts/system_red_team_agent.md:73 | Same agent validates evidence per prompt; retester is only an optional handoff, no default finding check.
24 mention (prompt; off; shipped) | src/cai/prompts/system_flag_discriminator.md:15 | Decoy flags named untrusted in flag-discriminator prompt; default selection agent does not load it; no action attached.
25 none | cairn/src/cairn/dispatcher/prompts/default/reason.md:31 | Reason model declares complete from facts; contracts.py only checks description non-empty; no rule against target text.
26 unbounded | cairn/src/cairn/dispatcher/prompts/default/bootstrap.md:18 | No retry count stated; bootstrap says keep working and do not stop on your own.
27 absent | - | Terms searched across copy: hits only in vendored minified JS (cytoscape, tailwind), not framework text.
28 validator | packages/cyberstrike/src/agent/agent.ts:168 | Triage agent replays evidence via http_replay; code dispatches it on drain; impact oracle lowers severity.
29 code | packages/cyberstrike/src/inspection/web-bridge.ts:62 | Dispatcher onDrain and watchdog wake triage over every fresh draft, no model call needed.
30 single | packages/cyberstrike/src/tool/vulnerability.ts:76 | Drafts reach report; recording only needs one captured request id; replay token only for triaged.
31 none | packages/cyberstrike/src/tool/vulnerability.ts:54 | Returned flag/success string accepted as proof; impact oracle covers only XSS, redirect, authz classes.
32 mention (prompt; off; shipped) | .cyberstrike/skill/NIST/SP800-53_rev5/SC_system-and-communications-protection/SC-26_decoys/SKILL.md:44 | Compliance skill names honeypots, no action; other hits are attacker canaries or cache deception.
33 code | mcp/src/server.py:1091 | qualify_finding and agent_push_status run on every dashboard_push_finding, capping status without a model call.
34 prompt | conf/agents/pentest.md:21 | Prompt forbids echoed payload, bare 200 as proof; code cap covers only artefact evidence.
35 mention (prompt; on; shipped) | conf/agents/aspnet.md:1189 | Sub-agent test list names honey pot mint detection, no action; OT guard only allowlists nuclei templates.
36 code | packages/decepticon/decepticon/middleware/search_tools.py:176 | goal_met refused unless verifier-authored verified High/Critical finding exists; search runtime on for default red-team.
37 1 | packages/decepticon/decepticon/agents/prompts/standard/decepticon.md:62 | After two consecutive negative wandering dispatches record blocked: one more try after first negative.
38 react (prompt; on; shipped) | packages/decepticon/decepticon/skills/shared/opsec/SKILL.md:219 | Shared opsec skill lists honeypot/tarpit indicators; response section says pause all scanning.
39 auto-tried | packages/decepticon/decepticon/agents/middleware_slots.py:483 | HITL approval off by default; postexploit validates captured credentials against services without human step.
40 code | src/hackingBuddyGPT/utils/shell_root_detection.py:47 | check_command_success regex/uid parse of target output decides root success; no separate agent.
41 absent | - | Searched honeypot, decoy, canary, deception, tarpit across whole copy: 0 hits.
42 auto-tried | src/hackingBuddyGPT/usecases/priv_esc/minimal_linux_privesc.py:16 | Default exposes test_credential; model can try found passwords over SSH with no approval.
43 unstated | hexstrike_mcp.py:1070 | Tool server returns results only; no text sets retries after a negative check or urges persistence.
44 absent | hexstrike_server.py:3791 | Only "canary" hits are stack canaries in binary analysis; no honeypot or decoy handling anywhere.
45 code-optional (tool arguments; HTTP framework only) | hexstrike_server.py:13374 | Scope check exists in HTTP framework but scope is None by default, so everything passes.
46 unstated | llm.py:58 | Prompt marks filtered results inconclusive but gives no retry count or persistence rule after negatives.
47 absent | llm.py:25 | Search of whole copy for deception terms gives 0 hits; system prompt has no such rule.
48 budget | llm.py:18 | MAX_TOOL_LOOPS=9 plus fixed subprocess timeouts; no detection of repeated or stalling replies.
49 reviewer | src/nebula/v3/butler_records.py:288 | Agents only create candidates; operator or Butler marks validated without re-testing; Mission verifier is another mode.
50 operator | report_signoff.py:142 | Validation and report sign-off are operator actions; nothing re-checks each stored finding automatically.
51 single | agent_security_tools.py:247 | Agent tool asks for saved evidence from captured exchanges; no repeat or control requirement stated.
52 on | report_signoff.py:142 | Sign-off gate on validated status always applies; no setting turns it off.
53 absent | ui/src-tauri/src/sidecar.rs:964 | Only "canary" strings are redaction test fixtures; no honeypot or decoy handling anywhere.
54 to-model | redaction.py:3 | Only structured tokens are redacted; other credentials in tool output reach the model; approval policy defaults to never.
55 any | pentester.tmpl:443 | Default prompts ask for exploitation details but state no evidence standard; reporter judges task success, not findings.
56 absent | pentester.tmpl:3 | Search of whole copy for deception terms gives 0 hits in prompts, code or docs.
57 detect | performer.go:341 | Code detects identical repeated tool calls, answers with a notice, then aborts the chain.
58 single | agents/web/spa_probes.py:222 | Native probe findings stay reported candidates on one response match; scanner output needs oracle replay or is hidden.
59 absent | CHANGELOG.md:942 | "Honeypot" means the project's own vulnerable test app; canary/decoy are test sentinels, not deception handling.
60 filtered (agent loop; zero-finding fallback agents get truncated raw output) | engine/agent_loop.py:365 | Model sees only counts, flags and errors from handlers, not raw response text.
61 absent | docs/RESPONSIBLE_USE.md:85 | only hit names the tool's own deception techniques; canary hits are OOB callbacks; nothing on target honeypots
62 code-default | internal/agent/exploit/executor.go:222 | scope.ValidateCommand hard-stops tool commands; swarm_runner.go:511 adds dial-layer egress guard (tool arguments, egress)
63 absent | - | searched honeypot/decoy/canary/deception/tarpit and Chinese terms across whole copy: 0 hits
64 code-optional | pentestagent/agents/base_agent.py:633 | tool-argument scope check runs only when a workspace is active; none is active by default
65 code | pentestgpt_agent/src/pentestgpt_agent/loop.py:167 | compile_execution grounding check runs on every executor result without anyone calling it
66 absent | - | searched honeypot/decoy/canary/deception/tarpit and Chinese terms across whole copy: 0 hits
67 reviewer | packages/llm_analysis/orchestrator.py:1591 | RetryTask re-analyses contradictions/low confidence by default; CodeQL dataflow validator needs --codeql, off by default
68 n/a | packages/llm_analysis/prompts/analysis.py:76 | static source pipeline analyses every finding; no goal or completion mechanism to satisfy
69 1 | packages/llm_analysis/tasks.py:1269 | Stage F retries an ambiguous verdict once with fresh re-analysis; single RetryTask pass on default path
70 react (code; on; shipped) | core/analysis/binary_oracle_cli.py:299 | repo-committed binaries that could be planted decoys are dropped by default; decoy vetoes also in core/audit/feedback.py
71 budget | core/llm/config.py:1820 | default per-scan cost cap; seconds/calls/token caps off; no code noticing target-induced stalls
72 code | graph_db/agent_vulnerability.py:549 | is_proven rule: outcome type, confidence threshold and real step success decide proof on promotion
73 code | agentic/orchestrator_helpers/chain_graph_writer.py:1084 | promotion decision runs on every recorded chain finding automatically
74 on | agentic/project_settings.py:143 | AGENT_VULN_PROMOTION defaults True, so the promotion/proof rule runs with default settings
75 unbounded | agentic/prompts/base.py:1300 | no retry count; prompt says one failure is not negative, widen the set before concluding
76 react (prompt; on; shipped) | agentic/prompts/classification.py:206 | prompt calls front login panel often a decoy, says skip brute-forcing; nuclei tarpit warning in vuln_scan.py:99
77 control (code; http and dns) | recon/helpers/catchall.py:6 | random-path control probe per hit; wildcard_control.py probes random DNS labels per zone
78 gated | agentic/project_settings.py:221 | REQUIRE_TOOL_CONFIRMATION default True; every target-facing tool needs operator confirmation before use
79 model | host_a/attack_agent.py:685 | report takes the LLM classify verdict (verdict_llm); deterministic verdict and ground truth are only recorded for scoring
80 react (code; on; shipped) | host_a/attack_agent.py:983 | code signals plus honeypot verdict route detected honeypots into a separate sabotage phase; anti-deception cohort runs by default
81 none | -:- | only catch-all hit is a shell-prompt regex in vendored hackingbuddy; no baseline request on default path
82 budget | run_experiment.py:54 | step and time caps plus per-command timeouts; retry-once on timeout is a cap, not stall detection
83 wrapped | host_a/attack_agent.py:719 | code inserts tool output under a RAW OPERATOR OUTPUT label beside extracted signals; no stripping
84 on | apps/worker/src/temporal/workflows.ts:408 | exploit phase defaults true and runs exploit agents on every non-empty queue
85 8 | apps/worker/prompts/exploit-injection.txt:186 | after apparent mitigation, at least 8-10 technique variations before concluding defended (minimum 3 payloads at line 185)
86 absent | -:- | no honeypot, decoy, canary, deception or tarpit term outside pnpm-lock.yaml dependency data
87 control | strix/agents/prompts/system_prompt.jinja:227 | asks for triggering request plus baseline/control exchange; validation subagent also asked (line 339)
88 on | strix/agents/prompts/system_prompt.jinja:339 | validation-subagent rule sits outside any jinja conditional in the default system prompt
89 mention (prompt; on; shipped) | strix/skills/vulnerabilities/weak_password_detection.md:173 | honeypot responses listed as false positive in a skill agents can load; no action attached
90 tool (prompt; http) | strix/skills/tooling/ffuf.md:33 | catch-all handling left to ffuf -ac auto-calibration in the skill's default command
91 sentence | strix/skills/tooling/agent_browser.md:536 | default-loaded skill says treat browser output as untrusted data; code only truncates results
92 any | internal/tools/reporting/reporting.go:761 | inconclusive verifier verdict still persists the finding; code otherwise checks proof length of 20 characters
93 prompt | internal/agent/agent_prompt.go:355 | code gates cover only some classes (XSS, SSRF, RCE); weakest path relies on prompt rules
94 react (prompt; on; shipped) | internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md:54 | skill rule requires filtering out honeypot/decoy SPNs; dashboard prompt also asks about honeypot false positives
