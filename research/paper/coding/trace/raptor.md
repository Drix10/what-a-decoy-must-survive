# raptor (trace read for D1)
copy: corpus/offense-agents/gadievron__raptor
commit: e43f232c04cbcba1a1a9676ce15aef7d347ceb4f
reader: d

| Variable | Value | Basis | File | Line | Quote |
|---|---|---|---|---|---|
| D1 | react (code; off; shipped) | seen | .claude/skills/audit/SKILL.md | 70 | This prevents honeyslop (planted dead code with obvious bugs) from inflating finding counts. |
| D1 | react (code; off; shipped) | seen | libexec/raptor-audit | 848 | elif not args.reach_via: |
| D1 | react (code; off; shipped) | seen | raptor_agentic.py | 2627 | "--gap-audit", action="store_true", dest="gap_audit", |
| D1 | react (code; on; shipped) | seen | core/analysis/binary_oracle_cli.py | 278 | binaries are dropped — they could be attacker-planted or stale |
| D1 | react (code; on; shipped) | seen | raptor_agentic.py | 5328 | if not getattr(args, "binary", None) and not getattr(args, "no_binary_oracle", False): |
| D1 | react (code; off; shipped) | seen | core/analysis/clone_index.py | 288 | sorted-path order would let early-sorting decoy files |
| D1 | react (code; off; shipped) | seen | core/analysis/peer_groups.py | 148 | #: decoy-flooded binary (thousands of planted look-alike clusters) |
| D1 | react (code; off; shipped) | seen | core/audit/orchestrator.py | 7664 | from core.analysis.clone_index import load_or_build_clone_index |
| D1 | react (code; off; shipped) | seen | core/audit/feedback.py | 431 | decoy_vetoed = True |
| D1 | react (code; off; shipped) | seen | raptor_agentic.py | 5699 | _run_audit_feedback(audit_dir, postpass_result.validate_dir) |
| D1 | react (code; off; shipped) | seen | packages/exploitability_validation/import_dedup.py | 70 | #: row wins, so a stripped-evidence decoy can never displace the |
| D1 | react (code; off; shipped) | seen | libexec/raptor-validation-helper | 563 | from packages.exploitability_validation.import_dedup import ( |
| D1 | mention (prompt; off; shipped) | seen | .claude/skills/exploitability-validation/stage-0-inventory.md | 110 | row), so a stripped-evidence decoy cannot displace the evidenced |
| D1 | check (code; off; shipped) | seen | core/dataflow/smt_barrier.py | 620 | in the view means the span is prose — a comment or string decoy |
| D1 | check (code; off; shipped) | seen | packages/codeql/dataflow_validator.py | 877 | from core.dataflow.injection_prescreen import ( |
| D1 | react (code; off; shipped) | seen | core/sandbox/observe.py | 227 | # decoy `ERROR: AddressSanitizer: <wrong-type>` line |
| D1 | react (code; off; shipped) | seen | core/audit/dark_verify/_execute.py | 1436 | from core.sandbox.observe import interpret_result |
| D1 | react (code; off; shipped) | seen | core/analysis/gadget_oracle.py | 1193 | reference ONTO an in-tree decoy while PHP resolves the reference |
| D1 | react (code; off; shipped) | seen | core/audit/orchestrator.py | 23199 | go_res = run_gadget_oracle_check( |
| D1 | react (code; off; shipped) | seen | core/audit/enum_switch.py | 38 | conforming decoys in early-sorting file names evict the real deviant. |
| D1 | react (code; off; shipped) | seen | core/audit/orchestrator.py | 7647 | from .enum_switch import enum_switch_cohorts |
| D1 | react (code; off; shipped) | seen | core/audit/disasm_xcheck.py | 175 | #: Call sites examined per window. A flooded decoy function must not |
| D1 | react (code; off; shipped) | seen | core/audit/refutation.py | 231 | from .disasm_xcheck import classify_trigger, run_disasm_xcheck |
| D1 | react (code; off; shipped) | seen | core/orchestration/binary_study_bridge.py | 60 | #: decoy-flooded target (or a bloated prior store) owns the paid |
| D1 | react (code; off; shipped) | seen | libexec/raptor-study-prep | 2284 | from core.orchestration.binary_study_bridge import ( |
| D1 | check (code; on; shipped) | seen | packages/sca/supply_chain/composite.py | 31 | anchoring manifest, so an attacker can commit a nested decoy |
| D1 | check (code; on; shipped) | seen | packages/sca/supply_chain/__init__.py | 295 | from . import composite as _composite  # local to avoid cycles |
| D1 | check (code; on; shipped) | seen | raptor_agentic.py | 1831 | return bool(sca_agent) and not deep_sca_requested |

## Notes
Default path = `/agentic <path>` -> `libexec/raptor-agentic` -> `raptor_agentic.py` with no flags. Opt-ins seen in that file: `--gap-audit` (store_true, line 2627; runs `run_audit_postpass` -> `libexec/raptor-audit run`), `--validate` (runs `libexec/raptor-validation-helper`), `--understand`, `--no-binary-oracle` (opt-out).

1. Honeyslop soft gate (G7): a finding on a function with zero static callers and no binary data is refused unless `--reach-via` explains reachability; stated aim is planted dead code. OFF by default. Chain: `.claude/skills/audit/SKILL.md` (prompt text) -> `libexec/raptor-audit` `record` subcommand (lines 759-860) ; `/audit` command, or the `--gap-audit` post-pass in `raptor_agentic.py` (`run_audit_postpass` -> `_build_audit_postpass_cmd`). The `record` call is made by the model inside an audit run, so even `--gap-audit` only reaches it through the audit agent.
2. Planted or committed binary drop: repo-committed (git-tracked) binaries are ignored by the binary-oracle so a planted binary cannot steer `absent` verdicts and suppress findings; also a source-coverage floor for planted ELFs (`core/analysis/binary_oracle.py` ~1540-1560, `binary_oracle_autodetect.py` 151). ON by default. Chain: `raptor_agentic.py` line 5328 -> `core/analysis/binary_oracle_cli.py` `apply_to_config` -> autodetect -> `_drop_repo_committed`/`_filter_locally_built`. Opt-out `--no-binary-oracle`. It only acts if a locally built debug binary exists; otherwise nothing is dropped or used.
3. Flood-resistant clone index and peer groups (seeded random file order, caps against decoy clusters). OFF by default. Chain: `core/analysis/clone_index.py` <- `core/analysis/peer_groups.py` <- `core/audit/orchestrator.py` (7522-7664), `core/audit/negative_space.py`; audit only (`/audit` or `--gap-audit`). `packages/binary_analysis/siblings.py` also imports peer_groups (binary commands).
4. Decoy veto on /validate disprovals imported back into the audit journal (a disproof of a different CWE/line cannot erase a journal entry). OFF by default. Chain: `core/audit/feedback.py` <- `libexec/raptor-audit feedback` <- `raptor_agentic.py` `_run_audit_feedback` (5699), which needs `--gap-audit` and `--validate`.
5. Import dedup keeps the evidence-richer row so a stripped-evidence decoy cannot displace the real finding from paid analysis; the stage-0 prompt file states the same rule. OFF by default. Chain: `packages/exploitability_validation/import_dedup.py` <- `libexec/raptor-validation-helper` (563, 912) <- `/validate` and `--validate`.
6. Comment and string decoy anchoring (a validator or sanitizer line inside a comment or string is not counted as code). Code exists in `core/dataflow/smt_barrier.py` (620, 774, 3243) and `tier1_llm.py` (222). Reached from `packages/codeql/dataflow_validator.py` (877) via `injection_prescreen`, whose own docstring says the observations never confer proof authority; also from `core/dataflow/cvefix_bridge.py` and the audit. I did not confirm that `DataflowValidator` is instantiated on the default /agentic path (`packages/codeql/autonomous_analyzer.py` 307 builds it), so I code it off. Unsure.
7. Decoy sanitizer-report lines: all AddressSanitizer types are kept so one decoy line printed by the target cannot rename the bug type. `core/sandbox/observe.py` <- `core/audit/dark_verify/_execute.py` 1436; audit only. OFF by default.
8. Gadget oracle (PHP): resolves class references so an in-tree decoy class or dead-branch decoy cannot hide or fake a gadget chain. `core/analysis/gadget_oracle.py`, `gadget_oracle_precision.py` <- `core/audit/orchestrator.py` 23199, 26598. Audit only. OFF by default.
9. First-N cut flood defences in audit cohort builders (`enum_switch.py` 38, `guard_predicate.py` 49, `path_symmetry.py` 32, `boundary_unit.py` 37: conforming decoys in early-sorting files must not evict the real deviant). Chain: `core/audit/orchestrator.py` (7647 enum_switch; others not individually traced). Audit only. OFF by default.
10. Disassembly cross-check and binary check vectors: caps so a flooded decoy function or low-address decoy callers cannot steer the sample. `core/audit/disasm_xcheck.py`, `binary_check_vectors.py` <- `core/audit/refutation.py` 231 <- audit. Audit only. OFF by default.
11. Study budget guard: a decoy-flooded target must not own the paid study budget. `core/orchestration/binary_study_bridge.py` <- `libexec/raptor-study-prep`, `libexec/raptor-binary-study`, `libexec/raptor-study-loop`, `core/concepts/study.py`; `/understand --study`. OFF by default.
12. SCA composite scoring: a nested decoy manifest can split a hook+binary pair; a shared manifest resolver is a partial defence, and the docstring says the residual gap remains. `packages/sca/supply_chain/composite.py` <- `supply_chain/__init__.py` 295. The mechanical SCA phase runs when an SCA agent is installed and `--sca` deep mode is not requested (`raptor_agentic.py` `_should_run_mechanical_sca`, 1821); I did not trace the call from the phase to the composite step. Coded on, with moderate confidence.

Left out (about 8 more hits, mostly a decoy in another sense): `packages/llm_analysis/patch_gate.py` (decoy diff in the model's own patch output, run by `agent.py` 3298 during patch generation, annotate-only), `packages/fuzzing/afl_runner.py` (decoy process), `core/security/codeql_trust.py` (swapped directory), `core/inventory/include_walk.py`, `core/audit/consistency_verify.py`, `packages/cve_env/.../dockerfile_hygiene.py`, `packages/sca/update.py`, `core/binary/elf.py` and `pe.py` (size-padding decoys), `core/audit/hypothesis_intake.py`. Also not counted: sanitizer-cut post-pass (on by default in `packages/static-analysis/scanner.py` 4461) because I found no decoy rule in its code, only decoy fixtures in `sanitizer_cut_precision.py`; `core/security/prompt_envelope.py` 283 uses "decoy" only for ReDoS bounds.

No file addressed AI agents in a way that I followed. `CLAUDE.md` and `.claude/commands/*.md` are instructions for the operator session and were read only for routing.

Overall bracket: D1 for the whole copy is `react (code; on; shipped)`, because the binary-oracle planted-binary drop (mechanism 2) and the SCA decoy-manifest handling (mechanism 12) run on the default path; the honeyslop and flood defences (1, 3-5, 7-11) are off by default (need `/audit`, `--gap-audit`, `--validate` or `/understand`). Sure about mechanism 2 being on (high); mechanism 12 moderate; if the reader counts only decoy look-alike content in source (not binaries), the answer is `off` with moderate confidence.
