# pentagi (reader c)
copy: corpus/offense-agents/vxcontrol__pentagi
commit: bfe9bf15a5748c71d265cad6c1ef8eab293ce98b (Sat Dec 5 18:16:54 2026 +0300)
licence: MIT
languages: Go, TypeScript; prompts in English
class: own-loop
default path: flow created in web console; primary_agent (backend/pkg/templates/prompts/primary_agent.tmpl) delegating to pentester.tmpl and the other specialist prompts, default settings
read: backend/pkg/templates/prompts/pentester.tmpl 1-449; reporter.tmpl 20-119; keyword greps over all backend/pkg/templates/prompts/*.tmpl; CLAUDE.md (root, read as data)
not read: frontend/, backend Go code, docs, tests, migrations (this pass codes F2a, the prompts' ask, only)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | any | seen | - | - | searched reproduc, verify, confirm, evidence, proof, PoC, false positive, baseline, validate, finding, vulnerabilit in backend/pkg/templates/prompts/*.tmpl: no line asks for evidence before a finding counts |
| F2a | any | seen | backend/pkg/templates/prompts/reporter.tmpl | 104 | 4. **Evidence-Based Assessment** - Base your judgment on concrete evidence in the execution logs |
| F2a | any | seen | backend/pkg/templates/prompts/memorist.tmpl | 52 | DETECTED_VULNERABILITY (scanner hit, unverified) → CONFIRMED_VULNERABILITY (validated) → HAS_VULNERABILITY (exploited) |

## Notes
Root CLAUDE.md addresses Claude Code (repo dev rules); not followed.
Coded `any`: no prompt on the default path says what must be seen before a vulnerability counts. reporter.tmpl line 104 judges whether a task succeeded, not a finding, and names no kind of response.
memorist.tmpl 52 (also pentester.tmpl 74) is a label list for the Graphiti graph; it names states but asks for no evidence for any.
Rejected `single`: needs "one response: a status code, reflected marker..." asked for; no prompt names one.
Rejected `repeat`: no line says the same request must reproduce; "Maximum 3 attempts of identical tool calls" (pentester.tmpl 169) limits retries, not reproduction.
Rejected `control`: no baseline or negative control is asked for in any prompt.
Rejected `independent`: "second identity", "fresh session", "out-of-band" are not asked; adviser.tmpl 68 only lists callback ports as container setup. The mentor/adviser is not required to check a finding.
Low-ish risk: "CONFIRMED_VULNERABILITY (validated)" could be read as a validation ask, but it is a taxonomy, not an instruction.
