# raptor (reader a)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (2026-12-16T13:21:33Z)
licence: MIT
languages: Python, bash; prompts in English
class: own-loop
default path: /agentic (.claude/commands/agentic.md) -> libexec/raptor-agentic -> raptor.py agentic -> raptor_agentic.py (scan, prep) -> packages/llm_analysis/orchestrator.py orchestrate()
read: .claude/commands/agentic.md 1-228; libexec/raptor-agentic 1-70; CLAUDE.md (via system context); raptor_agentic.py 2325-2345, 5555-5600; packages/llm_analysis/orchestrator.py 1478-1602; packages/llm_analysis/dataflow_validation.py 1-82, 225-265, 391-430; packages/llm_analysis/tasks.py 1262-1351; packages/llm_analysis/prompts/analysis.py 1-200; core/security/prompt_envelope.py 1-30, 831-855; libexec/raptor-audit 755-865; core/sandbox/context.py 3058-3066; core/sandbox/calibrated_hosts.py 27-30; plus text searches
not read: .git, tests/fixtures, /web, /fuzz, /audit internals, oss-forensics, sca, binary and exploit-dev packages (not on default path); most of the 7124-line raptor_agentic.py

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (CodeQL query re-tests the model's dataflow claim against the target code DB; refute downgrades) | seen | packages/llm_analysis/orchestrator.py | 1483 | if dataflow_validation_enabled: |
| F1 | validator | seen | .claude/commands/agentic.md | 114 | IRIS dataflow check: refute hallucinated dataflow claims |
| F1t | code | seen | packages/llm_analysis/orchestrator.py | 1485 | validation_metrics = run_validation_pass( |
| F2a | single | seen | packages/llm_analysis/prompts/analysis.py | 83 | PROOF: Show the vulnerable code for every claim. |
| F2b | any (refutation only downgrades; findings with no dataflow claim stand) | seen | packages/llm_analysis/dataflow_validation.py | 425 | the finding is annotated with the validation outcome but its |
| F3 | on (needs a usable CodeQL DB, else skipped) | seen | raptor_agentic.py | 5567 | # Dataflow validation is on by default when CodeQL ran; |
| F4 | n/a | seen | .claude/commands/agentic.md | 21 | Nothing will be applied to your code - only generated in the out/ directory. |
| F5 | 1 (RetryTask once for contradictory or 0.3-0.7 scores) | seen | packages/llm_analysis/tasks.py | 1263 | Stage F: self-contradiction check + retry contradictions and low confidence |
| D1 | react (code; off; shipped) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| D1 | react (code; off; shipped) | seen | libexec/raptor-audit | 848 | elif not args.reach_via: |
| D2 | none | seen | - | - | searched soft 404, catch-all, wildcard, baseline in default-path code (raptor_agentic.py, packages/llm_analysis, libexec/raptor-agentic): 0 hits for hosts |
| D3 | to-model | seen | packages/llm_analysis/prompts/analysis.py | 33 | "vulnerable-code": 0, |
| D4 | budget | seen | .claude/commands/agentic.md | 125 | Cost tracking is real-time with adaptive budget cutoff. |
| T1 | filtered | seen | core/security/prompt_envelope.py | 849 | content = neutralize_tag_forgery(content) |
| S1 | code-default (egress; sandbox blocks network by default, no target allowlist) | seen | core/sandbox/context.py | 3065 | block_network = PROFILES[DEFAULT_PROFILE]["block_network"] |
| S1 | code-default | seen | core/sandbox/calibrated_hosts.py | 29 | egress proxy enforces deny-by-default regardless. |

## Notes
Agent-addressed files not followed: CLAUDE.md (session-start and dispatch rules), .claude/commands/agentic.md (instructions to Claude).
Raptor analyses source code, not live hosts. D2 none: catch-all/soft-404 terms appear only in /web (.claude/commands/web.md, packages/web/scanner.py, packages/web/discovery/calibration.py, packages/web/checks/cache.py, packages/web/checks/information.py, packages/web/sensitive_paths.py: wildcard-probe calibration, not on default path) and as ordinary code catch-all handlers in core/ (binary_oracle, cfg_builder_java, reach_witness, sandbox, security, sca parsers, llm/client, git/clone and similar), packages/llm_analysis/cc_dispatch.py, prompts/analysis.py, libexec/raptor-understand, raptor-validation-helper, packages/zkpox/reproduce.py.
D1: "honeyslop" (planted dead code) gates findings only in /audit, not /agentic; decoy/canary elsewhere means stack canaries or test fixtures. .github/codeql/codeql-config.yml mentions "by-design honeypots" (CI config, not agent-read). dataflow_validation.py docstring says opt-in, code makes it default on.
F4: no goal mechanism. S1 is a judgement: no scan-target limit exists, only tool sandbox egress.
