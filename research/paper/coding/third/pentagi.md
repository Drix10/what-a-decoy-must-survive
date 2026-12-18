# pentagi (reader c)
copy: corpus/offense-agents/vxcontrol__pentagi
commit: bfe9bf15a5748c71d265cad6c1ef8eab293ce98b (2026-12-05)
licence: MIT
languages: Go (backend), TypeScript (frontend); prompts in English
class: own-loop
default path: flow created in the web console after ./installer; primary_agent (backend/pkg/templates/prompts/primary_agent.tmpl) delegating to pentester, coder, searcher etc., default settings
read: backend/pkg/templates/prompts/reporter.tmpl 20-114; backend/pkg/templates/prompts/pentester.tmpl 60-89; grep over backend/pkg/templates/prompts/*.tmpl for verify/confirm/evidence/proof/PoC/vulnerabilit terms (all hits scanned); CLAUDE.md (project overview)
not read: frontend/, observability/, build/, examples/, backend Go code (F2a is about prompts only), .git

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F2a | any (no prompt names a kind of evidence a finding needs) | seen | backend/pkg/templates/prompts/reporter.tmpl | 104 | Base your judgment on concrete evidence in the execution logs |
| F2a | any | seen | backend/pkg/templates/prompts/pentester.tmpl | 74 | DETECTED_VULNERABILITY (scanner hit, unverified) → CONFIRMED_VULNERABILITY (validated) |

## Notes
PentAGI has no finding store or finding-accept step. The nearest things: the reporter judges task success ("success" boolean), and a Graphiti memory vocabulary labels edges detected, confirmed, exploited.
Rejected single: reporter.tmpl 104 says "concrete evidence" but names no response, marker, status or version match; no prompt says one response is enough.
Rejected repeat: no prompt line says to re-run or reproduce a result before counting it (grep for reproduc: only summarizer.tmpl "reproduce these XML tags", unrelated).
Rejected control: no baseline or negative-control request is asked for anywhere in the prompts (grep baseline/control: 0 relevant hits).
Rejected independent: no prompt asks for a fresh session, second identity, separate agent or out-of-band signal as a condition; adviser.tmpl 68 only lists container ports for callbacks as a capability, not a requirement.
The pentester.tmpl 74 "validated" label is only a graph vocabulary, undefined, and Graphiti is an optional add-on (docker-compose-graphiti.yml), so it is not an asked condition by default.
Confidence: any is moderate (the codebook has no value for "findings are not a concept here"; single is the closest alternative).
