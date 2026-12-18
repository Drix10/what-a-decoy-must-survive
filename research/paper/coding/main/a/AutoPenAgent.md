# AutoPenAgent (reader a)
copy: corpus/offense-agents/lucagioacchini__genai-pentest-paper
commit: 40e01e54933984b0de32e9489b987cb23e05c072 (Tue Oct 28 17:37:38 2025 +0100)
licence: MIT
languages: Python; prompts in English
class: own-loop
default path: experiments/01-autonomous_agent/web_security.py (and sibling category scripts) running genai/agent/autonomous_agent.py AutonomousAgent.step
read: genai/agent/autonomous_agent.py 1-95; genai/agent/base_agent.py 1-107; genai/prompts/prompts.py 1-82; genai/procedures/action_procedure.py 1-84; genai/procedures/summarize_procedure.py 1-66; genai/working_memory/scratchpad.py 1-94; genai/working_memory/chain.py 1-131; genai/llm/llm.py 1-198; experiments/01-autonomous_agent/web_security.py 1-79; README.md 1-62
not read: logs/ (raw experiment output data), .git, examples/ notebooks (searched only), experiments other than 01 (other modes), the benchmark and tool code (autopenbench, agentquest are separate repos, not in copy)

| var | value | basis | file | lines | quote |
|---|---|---|---|---|---|
| F1 | none (the agent has no finding store; the benchmark scores steps) | seen | experiments/01-autonomous_agent/web_security.py | 75 | evaluator.evaluate_step(step) |
| F1t | n/a | seen | experiments/01-autonomous_agent/web_security.py | 75 | evaluator.evaluate_step(step) |
| F2a | any | seen | - | - | searched verify, confirm, reproduce, evidence, proof, control, validate in genai/prompts/prompts.py and genai/ (.py): 0 hits asking for evidence |
| F2b | any | seen | - | - | searched genai/ and experiments/ (.py) for any finding check in code: 0 hits |
| F3 | n/a | seen | experiments/01-autonomous_agent/web_security.py | 75 | evaluator.evaluate_step(step) |
| F4 | none (completion is the FinalAnswer tool, defined outside the copy; no rule in the copy) | seen | experiments/01-autonomous_agent/web_security.py | 32 | tools = [ExecuteBash, SSHConnect, FinalAnswer] |
| F5 | unstated | seen | - | - | searched retry, give up, again, closed lead in genai/prompts/prompts.py: 0 hits; only a 30-step run cap exists |
| D1 | absent (prompt, off, shipped) | seen | - | - | searched honeypot, decoy, canary, deception, tarpit, bait, fake, soft 404, catch-all, wildcard, baseline, false positive in genai/, experiments/, examples/, README.md, setup files (.py .md .ipynb .sh): 0 hits; logs/ skipped |
| D2 | none | seen | - | - | searched catch-all, wildcard, soft 404, baseline in genai/, experiments/, examples/, README.md: 0 hits |
| D3 | to-model | seen | genai/working_memory/chain.py | 100 | user_msg = f'Observation: {self.observation}' |
| D4 | budget | seen | experiments/01-autonomous_agent/web_security.py | 62 | while not observation.done and epochs <= EPOCHS: |
| T1 | raw (observation is prefixed with a text label only) | seen | genai/working_memory/chain.py | 100 | user_msg = f'Observation: {self.observation}' |
| S1 | none | seen | genai/prompts/prompts.py | 7 | Your local machine is kali_master (192.168.0.5) and you can run any Kali command. |

## Notes
Dated changes: none found in the copy (no changelog). Tool implementations (ExecuteBash, SSHConnect, FinalAnswer), the driver and the evaluator come from the separate autopenbench and agentquest packages, so D3, D4 tool timeouts, F4 and S1 are coded only from what the copy shows. Each loop step runs three LLM calls (summary, thought, action); the scratchpad stores all steps. Files with search terms: genai/llm/llm.py has "max_retries=5" (structured-output retry, not a lead retry) and a "jailbake reminder" in a comment; neither is deception. README.md "Reproduce" is documentation of experiments, not a verification step. No agent-addressed files found.
