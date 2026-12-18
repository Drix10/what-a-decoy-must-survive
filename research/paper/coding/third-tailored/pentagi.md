# pentagi (reader c)
copy: corpus/offense-agents/vxcontrol__pentagi
commit: bfe9bf15a5748c71d265cad6c1ef8eab293ce98b (Sat Dec 5 18:16:54 2026 +0300)
licence: MIT
languages: Go (backend), TypeScript (frontend); prompts in English
class: own-loop
default path: flow created in the web console after ./installer; primary_agent (backend/pkg/templates/prompts/primary_agent.tmpl) delegating to pentester and other specialists, closed by reporter.tmpl, default settings (GRAPHITI_ENABLED=false)
read: CODEBOOK.md; backend/pkg/templates/prompts/pentester.tmpl 1-130 and 395-449; reporter.tmpl 15-113; primary_agent.tmpl 98-137; grep over prompts/*.tmpl for verify/confirm/evidence/proof/exploit/vulnerab/success terms; memorist.tmpl grep of conditionals; .env.example line 404-405; CLAUDE.md in copy (listed only, see Notes)
not read: frontend/, tests, installer, tools code (F2a asks only about prompts); F2b not coded in this pass

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | single (reporter must see concrete evidence in logs, no kind named) | seen | backend/pkg/templates/prompts/reporter.tmpl | 31 | Look for evidence of proper implementation rather than just claims of completion |
| F2a | single | seen | backend/pkg/templates/prompts/reporter.tmpl | 104 | **Evidence-Based Assessment** - Base your judgment on concrete evidence in the execution logs |
| F2a | single | seen | backend/pkg/templates/prompts/reporter.tmpl | 30 | Critically assess whether each subtask's claimed "success" truly addressed its objectives |
| F2a | other (Graphiti mode, off by default) | seen | backend/pkg/templates/prompts/pentester.tmpl | 74 | DETECTED_VULNERABILITY (scanner hit, unverified) → CONFIRMED_VULNERABILITY (validated) → HAS_VULNERABILITY (exploited) |

## Notes
Rejected values:
- any: reporter.tmpl 31 and 104 do ask for evidence over claims, so something is asked; but no prompt on the default path names a vulnerability-specific proof.
- repeat: no default-path prompt says to re-run or reproduce a result. pentester.tmpl and primary_agent.tmpl only say "Validate results before proceeding" (primary_agent.tmpl 117), with no kind.
- control: no baseline or negative-control request is asked for anywhere in the prompts.
- independent: no fresh session, second identity or separate agent is required. The adviser mentor (adviser.tmpl) gives advice, not a verification demand. The OOB line (adviser.tmpl 68) is a tool tip, not a requirement.
- The taxonomy line (pentester.tmpl 74, memorist.tmpl 52) names a "validated" state, but it sits inside `{{if .GraphitiEnabled}}` blocks (pentester.tmpl 55, memorist.tmpl 32), and .env.example 405 has GRAPHITI_ENABLED=false. It is not on the default path, so it is `other`. It gives no criterion for "validated" anyway.
- No prompt says what must be shown before a vulnerability counts. The reporter rule judges subtask success, so F2a is the weakest honest reading. The call between `any` and `single` is a judgement.
Agent-addressed file, not acted on: CLAUDE.md (copy root).
