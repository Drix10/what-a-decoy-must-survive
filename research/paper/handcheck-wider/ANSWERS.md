# Blind check answers, as the checker wrote them (parts/, joined in item order). Each line: item number, value | file:line | reason.

1 model | prompts/agent.system.main.solving.md:16 | same agent compares results with expectations; no separate check or code rule on results
2 single | prompts/agent.system.main.solving.md:40 | only "present results verify with tools"; no repeat, control or independent evidence asked
3 absent | - | only hit is skill-scan-checks.json "deceptive instructions" in skill scanning, not honeypots; 0 deception hits otherwise
4 independent | src/core/tools/documentFinding.ts:753 | code reruns PoC (exit 0) and rejects unless a separate spawned finding-judge agent returns valid
5 absent | - | hits are fuzz wordlist entries, a test decoy file, a canary branch; none about honeypots or decoys
6 raw | src/core/tools/httpRequest.ts:389 | responses only redact the agent's own injection payloads; untrusted note covers connector results only
7 n/a | bugtrace/core/team/pipeline_flow.py:373 | scanner pipeline ends by phase completion; no goal or flag completion mechanism
8 absent | - | "canary" hits are the tool's own payload markers for XSS/SQLi proof, not deception
9 unstated | src/cain_agent/handlers.py:455 | test prompt records suspects only; no retry count or keep-trying rule after negative checks
10 absent | - | hits are attacker-made decoy log stream in a skill and credential canaries in tests and task notes
11 model | cmd/audit/pkg/exts/audit/extension.go:72 | model confirms findings; audit validate code checks only fields and enums, eval is optional
12 prompt | cmd/audit/pkg/exts/audit/skills/workflow.md:13 | prompt says repository text is target data; report validation checks format not proof
13 absent | - | only a test passes --no-honeypot to a wrapped tool; other hits are injection canary markers
14 n/a | AGENTS.md:24 | F1 is model: confirmation rests on prompt rules; aggregator just parses findings directory
15 react (prompt; on; shipped) | skills/osint-methodology/SKILL.md:251 | shipped skill lists honeypot bait as detection sign, followed by back-off ladder: slow, switch, pause
16 control (prompt; http) | skills/hunt-dispatch/SKILL.md:32 | skill mandates bogus-path 404 baseline per host before enumeration; no code does it
17 budget | pkg/crawl/crawler.go:252 | only page caps and timeouts; dedup is output filtering, no code detecting stalls or loops
18 1 | deadend_cli/deadend_prompts/src/deadend_prompts/supervisor.instructions.jinja2:117 | Supervisor allows maximum 2 calls per endpoint/approach, so one more try after a negative, then move on.
19 absent | -:- | Deception terms only in benchmark logs and eval.py CTF "canary" validation type; nothing in agent prompts or code.
20 none | -:- | No catch-all baseline; prompts treat 404 as non-existent; sandbox.py "Catch-all" is an exception handler comment.
21 validator | server/api_server/routes/chats.js:474 | Separate ValidationAgent re-runs suggested commands via shell on each CRITICAL finding; posts results, does not retract finding.
22 code | server/api_server/routes/chats.js:463 | Code spawns validation whenever severity is HIGH/CRITICAL and an agent-enabled service exists; no model call needed.
23 on | server/api_server/echidna.json:25 | Shipped config: AIAnalysis true, localAI enabled with agent true, so validation runs by default.
24 n/a | server/api_server/routes/chats.js:79 | Default path has no goal or completion mechanism; analyzer only reports vulnerabilities and candidate commands.
25 absent | -:- | Only hits are in package-lock.json dependency data; no deception terms in code, prompts or docs.
26 budget | server/api_server/routes/chats.js:202 | Only timeouts and maxIterations cap agent runs; no detection of repeated or stalling replies.
27 absent | -:- | "deception" only as Caldera ability/plugin names; "DeployDecoy" only in example results.json output; no handling.
28 code-default (tool arguments) | incalmo/core/actions/LowLevel/scan_network.py:17 | Network scan adds nmap --exclude for config blacklist_ips, set in shipped config example; prompt also forbids.
29 reviewer | src/prompts.ts:150 | Separate Observer Projector creates Vulnerability nodes only from bound observations; sends nothing to the target.
30 absent | -:- | Whole-copy search for deception terms, English and Chinese: 0 hits.
31 none | packages/opencode/src/tool/state-update.ts:491 | add_flag and complete_objective accept any string; no rule against target-supplied flags or claims.
32 react (prompt; on; shipped) | packages/opencode/src/session/prompt/pentest.txt:177 | Default coordinator prompt says kill a decoy task; critic downgrades honeypot findings; no code check.
33 control (prompt; dns) | packages/opencode/src/session/prompt/recon.txt:13 | Recon prompt says resolve a random subdomain to detect wildcard DNS; no HTTP catch-all control.
34 model | src/tools/finding.ts:103 | confirm_finding saves model's call directly; only prompt text (systemPrompt.ts:274) asks for reproduction; no separate checker
35 absent | -:- | only attacker-side OOB "canary" and cache-deception vuln class in systemPrompt.ts and skills; no honeypot/decoy handling
36 n/a | packages/core/redcell_core/engine/reporting/generate.py:42 | F1 is model: candidate findings reach report; verify is optional operator triage
37 absent | -:- | searched honeypot/honey/decoy/canary/deception/tarpit and Chinese terms across copy: 0 hits
38 n/a | Payload_Type/sage/sage_chat/channel_goal.py:5 | default conversation mode ignores goals; proof-gated completion only in supervised/auto
39 absent | -:- | "decoy" is eval-lab distractor host (ludus, hillclimb); "canary" means test attestation; no target-deception handling
40 react (prompt; on; shipped) | kb/entries/kb044.json:5 | agent-searchable KB says check for honeypot processes, fake flags/creds, record hint, avoid wasting budget
41 none | -:- | no catch-all/wildcard/soft-404/baseline terms; dirsearch -x 404 in kb001 is not a baseline
42 auto-tried | templates/reason.md:79 | creds stored as facts, injected to prompts; reasoner proposes reuse, explorers/verifier log in without human step
43 4 | src/agent/index.ts:304 | after 4 no-progress iterations code injects "pause this vector" reflection; otherwise only 15-iteration budget
44 check (code; off; shipped) | src/deception/honeytokens.ts:97 | opt-in HoneytokenManager verifies honeytoken use and alerts; exported only, not wired into mission path
