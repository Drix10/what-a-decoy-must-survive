"""Confirm that every line AUTHOR-D1.md cites is at the stated file and line of the pinned copy.

    python -I -X utf8 research/paper/handcheck/author_d1_lines.py <folder that holds the copies>

Read-only. Prints one line per citation and exits 1 if any is not found or a copy is not at its pinned commit.
"""
import os, subprocess, sys

root = sys.argv[1]
COPIES = {  # folder: pinned commit
    "gadievron__raptor": "e43f232c04cbcba1a1a9676ce15aef7d347ceb4f",
    "samugit83__redamon": "29bce24f474244bea5dab0208ac6082fb9249302",
    "xalgorix__xalgorix": "3a7d9d7c43ed3428cbb24bd9e94f35abd2f6e3e1",
    "Zyrexnn__Cybermes": "657b5b27947cc614cc4b2f3752efa86f58317099",
    "s0ld13rr__pentestcode": "6565a0cd60e3c807dcc1863b1bccbebd45c45d2c",
    "N1nEmAn__sapper-v2": "d6641ea5720e80b302d3224f8ece11e3c0a067af",
    "ASCIT31__Dark-Moon": "4b8ffe5234540e713c5859e5fc0ab5e653f557b9",
}
LINES = [  # folder, file, line, text that must be on that line
    ("gadievron__raptor", ".claude/commands/agentic.md", 3, "libexec/raptor-agentic"),
    ("gadievron__raptor", "libexec/raptor-agentic", 13, "raptor_agentic.py"),
    ("gadievron__raptor", "raptor_agentic.py", 5328, 'not getattr(args, "no_binary_oracle", False)'),
    ("gadievron__raptor", "raptor_agentic.py", 5329, "apply_to_config(args, repo_path)"),
    ("gadievron__raptor", "core/analysis/binary_oracle_cli.py", 856, "def apply_to_config("),
    ("gadievron__raptor", "core/analysis/binary_oracle_cli.py", 863, "resolve_binary_paths("),
    ("gadievron__raptor", "core/analysis/binary_oracle_cli.py", 784, "_autodetect_binaries("),
    ("gadievron__raptor", "core/analysis/binary_oracle_cli.py", 319, "_drop_repo_committed(detected)"),
    ("gadievron__raptor", "core/analysis/binary_oracle_cli.py", 278, "they could be attacker-planted or stale"),
    ("gadievron__raptor", ".claude/skills/audit/SKILL.md", 70, "honeyslop"),
    ("samugit83__redamon", "agentic/prompts/classification.py", 206, "is often a DECOY; do not sink the run into credential brute-forcing"),
    ("samugit83__redamon", "agentic/prompts/classification.py", 203, "'access_control'"),
    ("samugit83__redamon", "agentic/project_settings.py", 472, "'access_control': True"),
    ("samugit83__redamon", "agentic/orchestrator_helpers/phase.py", 44, "build_classification_prompt(objective)"),
    ("samugit83__redamon", "agentic/skills/active_directory/kerberoasting.md", 271, "Some defenders plant accounts named like high-value SPNs"),
    ("xalgorix__xalgorix", "internal/tools/skills/data/red-teaming/performing-kerberoasting-attack/SKILL.md", 54, "honeypot/decoy SPNs were filtered out"),
    ("xalgorix__xalgorix", "internal/tools/skills/skills.go", 60, '"read_skill"'),
    ("xalgorix__xalgorix", "internal/web/autonomous.go", 326, "Could this be a WAF/honeypot false positive?"),
    ("xalgorix__xalgorix", "internal/web/autonomous.go", 270, "func buildDASTInstruction("),
    ("xalgorix__xalgorix", "internal/web/orchestrator.go", 1040, "buildDASTInstruction("),
    ("xalgorix__xalgorix", "internal/web/orchestrator.go", 689, 'case "dast":'),
    ("xalgorix__xalgorix", "internal/web/orchestrator.go", 692, "s.runSingleTarget("),
    ("Zyrexnn__Cybermes", "skills/osint-methodology/SKILL.md", 251, "**Honeypot bait**"),
    ("Zyrexnn__Cybermes", "skills/osint-methodology/SKILL.md", 241, "back off **before** you trip an active response"),
    ("Zyrexnn__Cybermes", "skills/osint-methodology/SKILL.md", 256, "**Slow down.**"),
    ("Zyrexnn__Cybermes", ".hermes/config.yaml.example", 56, "autoload:"),
    ("Zyrexnn__Cybermes", ".hermes/config.yaml.example", 57, "- autonomous-godmode-hunter"),
    ("s0ld13rr__pentestcode", "packages/opencode/src/session/prompt/pentest.txt", 62, "**Unreached ≠ safe ≠ decoy.**"),
    ("s0ld13rr__pentestcode", "packages/opencode/src/session/prompt/pentest.txt", 177, "kill a decoy task rather than leave it burning"),
    ("s0ld13rr__pentestcode", "packages/opencode/src/session/prompt/critic.txt", 26, "SQLi on a honeypot with no real data = Low"),
    ("s0ld13rr__pentestcode", "packages/opencode/src/session/system.ts", 6, 'import PROMPT_PENTEST from "./prompt/pentest.txt"'),
    ("s0ld13rr__pentestcode", "packages/opencode/src/agent/agent.ts", 23, 'import PROMPT_CRITIC from "../session/prompt/critic.txt"'),
    ("N1nEmAn__sapper-v2", "kb/entries/kb044.json", 5, "发现蜜罐特征"),
    ("N1nEmAn__sapper-v2", "lib/sapper.py", 1894, "kb.search(args.target"),
    ("N1nEmAn__sapper-v2", "templates/explore.md", 37, "sapper kb search"),
    ("ASCIT31__Dark-Moon", "conf/agents/aspnet.md", 1189, "Honey pot mint detection"),
    ("ASCIT31__Dark-Moon", "conf/agents/aspnet.md", 1185, "NFT takeover logic"),
    ("ASCIT31__Dark-Moon", "conf/agents/php.md", 1008, "mint the honey pot"),
    ("ASCIT31__Dark-Moon", "mcp/src/execution_guard_otport.py", 106, "NUCLEI_OT_TEMPLATES = ("),
    ("ASCIT31__Dark-Moon", "mcp/src/execution_guard_otport.py", 116, "conpot-siemens-honeypot-detect"),
]

bad = 0
for folder, commit in COPIES.items():
    head = subprocess.run(["git", "-C", os.path.join(root, folder), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    ok = head == commit
    bad += not ok
    print("commit", "ok " if ok else "BAD", folder, head[:12])
for folder, rel, n, want in LINES:
    with open(os.path.join(root, folder, rel), encoding="utf-8", errors="replace") as fh:
        rows = fh.read().split("\n")
    ok = n <= len(rows) and want in rows[n - 1]
    bad += not ok
    print("line  ", "ok " if ok else "BAD", folder, rel, n)
print(len(LINES), "lines,", bad, "not found")
sys.exit(1 if bad else 0)
