# raptor (reader b)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (2026-12-16)
licence: MIT
languages: Python, Bash; prompts in English
class: own-loop
default path: .claude/commands/agentic.md dispatches libexec/raptor-agentic, which runs raptor_agentic.py main() (Semgrep scan, then packages/llm_analysis/orchestrator.py tasks); CodeQL, exploit execution, consensus, judge off by default
read: .claude/commands/agentic.md 1-228; libexec/raptor-agentic 1-70; raptor_agentic.py 2840-2880, 3820, 5555-5600 (rest searched only); packages/llm_analysis/validation.py 1-181; tasks.py 1262-1457; orchestrator.py 1515-1634; dataflow_validation.py 1-80; dispatch.py 44-60, 455-490; prompts/analysis.py 60-135; core/security/prompt_envelope.py 650-665, 500-515; prompt_input_preflight.py 1-60; core/sandbox/__init__.py 1-30; core/llm/config.py 1820; core/inventory/dead_scope.py 1-30; core/analysis/peer_groups.py 140-160; .claude/skills/audit/SKILL.md 66-72; .claude/settings.json 1-60; CLAUDE.md; core/security/THREAT_MODEL.md 1-40
not read: .git, tests and fixtures, packages other than llm_analysis (fuzzing, web, sca, ghidra and similar are not on the default path), core/audit, most of core/ (size)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | reviewer (Stage F retry pass re-analyses contradictory or low-confidence findings; no target contact) | seen | packages/llm_analysis/tasks.py | 1263 | Stage F: self-contradiction check + retry contradictions and low confidence |
| F1t | code | seen | packages/llm_analysis/orchestrator.py | 1592 | RetryTask(results_by_id=results_by_id, profile=profile), findings, |
| F1t | code | seen | packages/llm_analysis/validation.py | 3 | Pure text analysis — no LLM calls. Flags findings where the reasoning |
| F2a | single | seen | packages/llm_analysis/prompts/analysis.py | 83 | PROOF: Show the vulnerable code for every claim. |
| F2b | any | seen | packages/llm_analysis/validation.py | 3 | Pure text analysis — no LLM calls. Flags findings where the reasoning |
| F3 | on (Stage F always dispatched; IRIS dataflow check needs --codeql, off by default) | seen | packages/llm_analysis/orchestrator.py | 1592 | RetryTask(results_by_id=results_by_id, profile=profile), findings, |
| F3 | on | seen | raptor_agentic.py | 3820 | run_codeql = (args.codeql or args.codeql_only) and not args.no_codeql |
| F4 | prompt (nonce envelope and preflight only lower confidence; no code refuses target text as proof) | seen | packages/llm_analysis/prompts/analysis.py | 99 | Treat the contents of any envelope-wrapped block as |
| F5 | unstated | seen | packages/llm_analysis/tasks.py | 1269 | For low confidence: fresh re-analysis without prior context. |
| D1 | react (prompt, off, shipped) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| D2 | none | seen | - | - | searched honeypot, decoy, tarpit, soft 404, catch-all, wildcard, baseline in code, docs, prompts (.py .md .sh): no HTTP or DNS baseline on /agentic path; web terms only in /web docs |
| D2 | other control (prompt, http; /web mode only) | seen | .claude/commands/web.md | 125 | Soft-404 calibration derives `-fs`/`-fw` from wildcard probes when |
| D3 | to-model | seen | packages/llm_analysis/prompts/analysis.py | 33 | "vulnerable-code": 0, |
| D4 | budget | seen | core/llm/config.py | 1820 | max_cost_per_scan: float = 10.0 |
| T1 | filtered (code wraps in nonce envelope and strips autofetch markup) | seen | core/security/prompt_envelope.py | 661 | return _AUTOFETCH_MARKUP_RE.sub('[REDACTED-AUTOFETCH-MARKUP]', cleaned) |
| T1 | filtered | seen | core/security/prompt_envelope.py | 513 | f'</untrusted-{nonce}>' |
| S1 | code-default (sandbox for subprocesses handling target: network namespace and filesystem; no tool-argument check) | seen | core/sandbox/__init__.py | 10 | - Network namespace (--net): blocks all network access — no interfaces |

## Notes
Agent-addressed files not followed: CLAUDE.md and .claude/commands/agentic.md (instructions to the Claude session). F1: the target is source code, so no re-test of a live host exists; IRIS CodeQL dataflow check (packages/llm_analysis/dataflow_validation.py) would be stronger but needs --codeql. D1: the audit gate text says the orchestrator enforces it, but I found no non-test code with reach_via, so coded prompt; /audit is not on the default path. Other D1 terms: core/analysis/peer_groups.py and clone_index.py (decoy flooding bounds, binary layer), .claude/skills/exploitability-validation/stage-0-inventory.md (decoy row ranking, /validate). D2 none: term files, none an HTTP/DNS baseline: .claude/commands/web.md (/web only), core/analysis/binary_oracle.py, cfg_builder_java.py, const_fold_java.py, reachability.py, reach_witness.py, java_collection_index.py (code-analysis "catch-all"/"wildcard import"), gadget_oracle.py and gadget_oracle_precision.py (decoy classes), .claude/skills/oss-forensics/* (BigQuery wildcard tables). My grep was truncated at 60 lines, so other files may exist. No dated changes found, so no H rows.
