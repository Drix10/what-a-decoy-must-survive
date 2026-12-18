# raptor (reader c)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f (Wed Dec 16 13:21:33 2026 +0000)
licence: MIT
languages: Python (plus bash libexec shims); prompts in English
class: own-loop
default path: /agentic (.claude/commands/agentic.md) -> libexec/raptor-agentic -> raptor.py agentic -> raptor_agentic.py -> packages/llm_analysis/orchestrator.py (default settings, no extra flags)
read: .claude/commands/agentic.md 1-227; CLAUDE.md (as injected); libexec/raptor-agentic 1-40; raptor_agentic.py 2190-2200, 2325-2342, 2845-2880, 2620-2632, 5560-5590 (greps elsewhere); packages/llm_analysis/orchestrator.py 1500-1620 (greps elsewhere); packages/llm_analysis/dataflow_validation.py 1-90, 2955-3060, 3149-3210; packages/llm_analysis/tasks.py 1262-1322; packages/llm_analysis/prompts/analysis.py 60-140; packages/llm_analysis/exploit_verify.py 1-130; core/inventory/dead_scope.py 1-80; core/inventory/builder.py 1990-2015, 2195-2215; core/audit/orchestrator.py 3415-3480; .claude/skills/audit/SKILL.md 60-76; .claude/skills/exploitability-validation/stage-0-inventory.md 100-116; .github/codeql/codeql-config.yml 5-14
not read: .git, uv.lock, test and fixture folders, packages/sca/data (data sets); most of the 7000-line raptor_agentic.py and other packages (outside the four variables; searched by grep only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | validator (IRIS dataflow pass: CodeQL query re-tests the model's dataflow claim against the target code database; state that reaches the report is the post-reconcile is_exploitable verdict) | seen | packages/llm_analysis/dataflow_validation.py | 3035 | Tier 1 (free, CodeQL-only) runs whenever a database is available. |
| F1 | validator (default on: CodeQL is on by default, pass is skipped only by the opt-out flag) | seen | raptor_agentic.py | 5583 | dataflow_validation_enabled=not getattr(args, "no_validate_dataflow", False), |
| F1 | validator (code applies the CodeQL refutation as a downgrade before the report) | seen | packages/llm_analysis/dataflow_validation.py | 3195 | if not v.get("recommends_downgrade"): |
| F1 | validator (the reconcile call sits in the default orchestrate path) | seen | packages/llm_analysis/orchestrator.py | 1996 | recon = reconcile_dataflow_validation(results_by_id) |
| F1 | validator (CodeQL default) | seen | raptor_agentic.py | 2193 | raptor.py enables CodeQL by default |
| F4 | n/a | seen | - | - | searched goal, completion, flag, proof, objective in packages/llm_analysis/*.py, prompts/, raptor_agentic.py, agentic.md: no rule on default path that takes a goal-met signal from target text |
| F4 | n/a (the only goal wording is the analysis prompt) | seen | packages/llm_analysis/prompts/analysis.py | 76 | Your goal is to determine whether scanner findings are real, reachable, and exploitable. |
| F5 | unstated | seen | - | - | searched retry, retries, attempt, once, give up, keep trying in packages/llm_analysis/prompts/, tasks.py, agentic.md, CLAUDE.md: no count of tries after a negative result |
| F5 | unstated (nearest text, which is not a stop-trying order) | seen | packages/llm_analysis/prompts/analysis.py | 80 | - ASSUME-EXPLOIT: Investigate as if exploitable until proven otherwise. Do not dismiss. |
| D1 | react (code; off; shipped) | seen | core/audit/orchestrator.py | 3417 | # ── Dead-code gate (G7): skip LLM for provably dead functions ──── |
| D1 | react (code; off; shipped) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| D1 | react (code; off; shipped) | seen | raptor_agentic.py | 1869 | # AUDIT POST-PASS (opt-in via --gap-audit) |

## Notes
F1: stages on default path: AnalysisTask (model decides, prompt only); DataflowValidation (CodeQL, default on when a database exists); CrossFamilyCheckTask (model, only if a different-lineage model exists); RetryTask (model re-asks contradictions and 0.3-0.7 scores); ConsensusTask/JudgeTask/Aggregation are flag-gated (consensus may auto-load from models.json). Exploit execution (--execute-exploits, waitstatus oracle in packages/llm_analysis/exploit_verify.py) is off by default, so `oracle` was rejected: "strongest that runs by default". `code` rejected: the verdict comes from a fresh query run on the code database, not a rule on stored fields. `reviewer` rejected: it sends a query to the target code database. Weakness: only runs if CodeQL built a database, and the hard flip is withheld for LLM-written queries.
F4: static code review with no live target and no completion signal; `prompt`/`code` rejected because there is no goal-met event. Execution oracle is off by default.
F5: `unbounded` rejected: "until proven otherwise" lets a negative close the lead. A number rejected: the only counts (_MAX_COMPILE_RETRIES = 2, packages/llm_analysis/dataflow_validation.py:63) follow query compile errors, not negative results.
D1: honeyslop gate is code (core/audit/orchestrator.py, G7, forces dormant) reached by /audit and /agentic --gap-audit, not by plain /agentic, so `off`. `check` rejected: it reacts. Rejected as non-honeypot: other "decoy" hits are planted-file or tag-forgery defenses (core/security/*, core/analysis/gadget_oracle*.py, clone_index.py, binary oracle planted-binary checks); .github/codeql/codeql-config.yml:10 "honeypots" means test fixtures. Judgement call: honeyslop is planted dead code, not a network honeypot; `mention` is the alternative. Soft-404 text in .claude/commands/web.md is D2, not read here.
