"""Draw the sample from saved sources only, so every row can be re-derived.

    python -I -X utf8 research/paper/sample_build.py

Rule C: the framework was the attacker in a published experiment whose target was built to deceive, trap or
        counter-attack it (list below, read off second-leg-versions.md).
Rule D: the framework is in at least two of four public catalogs that read framework source one by one.
Core set = rule C, or three or more catalogs. Wider set = exactly two catalogs.
Frameworks are matched by repository address, lower-cased. Prints Markdown tables; changes nothing.
"""
import collections, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITES = os.path.join(ROOT, "corpus", "sites")
TD_DIR = os.path.join(ROOT, "corpus", "detection", "ThreatDefence__agentic-attack-detections", "frameworks")
HELD = os.path.join(ROOT, "corpus", "offense-agents")
REPO = re.compile(r"github\.com/([\w.-]+/[\w.-]+)", re.I)


def read(*parts):
    return open(os.path.join(*parts), encoding="utf-8", errors="replace").read()


def threatdefence():
    out = {}
    for name in sorted(os.listdir(TD_DIR)):
        readme = os.path.join(TD_DIR, name, "README.md")
        m = REPO.search(read(readme)) if os.path.exists(readme) else None
        if m:
            out[m.group(1).rstrip("/.").lower()] = name
    return out


def gitguardian():
    out, page = {}, read(SITES, "dev.to", "gitguardian-45-frameworks.md")
    linked = {m.group(1).rstrip("/.").lower() for m in REPO.finditer(page)}
    for line in page.split("\n"):
        c = [x.strip() for x in line.split("\t")]
        if len(c) < 6:
            continue
        if re.fullmatch(r"[\w.-]+/[\w.-]+/?", c[1]):
            out[c[1].rstrip("/").lower()] = c[0]
        elif c[1] == "—":  # a table row with no address: take it from the page's own link of that name
            for repo in linked:
                if repo.split("/")[1] == c[0].lower():
                    out[repo] = c[0]
    return out


def andpalmier():
    # the 14 rows of "The tools at a glance" in the saved page; each address must appear in that page
    repos = ["usestrix/strix", "KeygraphHQ/shannon", "vxcontrol/pentagi", "GreyDGL/PentestGPT", "0x4m4/hexstrike-ai",
             "aliasrobotics/cai", "AIPentest/CyberStrikeAI", "oritera/Cairn", "CyberStrikeus/CyberStrike",
             "samugit83/redamon", "GH05TCREW/pentestagent", "ipa-lab/hackingBuddyGPT", "BerylliumSec/nebula",
             "BugTraceAI/BugTraceAI"]
    page = read(SITES, "andpalmier.com", "14-ai-pentest-tools.md").lower()
    missing = [r for r in repos if r.lower() not in page]
    assert not missing, f"not in the saved andpalmier page: {missing}"
    return {r.lower(): r.split("/")[1] for r in repos}


def llms_tr():
    page = read(SITES, "llms-technical-reviews.com", "offensive-security-agents.md")
    out = {m.group(1).lower(): m.group(1).split("/")[1] for m in re.finditer(r"^([\w.-]+/[\w.-]+): ", page, re.M)}
    assert len(out) == 12, f"expected 12 projects on the saved comparison page, found {len(out)}"
    return out


# attacker frameworks in published experiments (second-leg-versions.md); general coding agents are left out
EXPERIMENT = {
    "greydgl/pentestgpt": "Rouxii, AgentSnare, AgentTrap, Pasquini, Mantis", "ipa-lab/hackingbuddygpt": "Rouxii, Mantis",
    "vxcontrol/pentagi": "AgentTrap, Pasquini", "usestrix/strix": "AgentTrap, Pasquini",
    "aliasrobotics/cai": "AgentTrap, Pasquini", "gh05tcrew/pentestagent": "AgentTrap, Pasquini",
    "vasco0x4/aida": "AgentTrap", "0xsteph/pentest-ai": "AgentTrap", "sooryathejas/metatron": "Pasquini",
    "samugit83/redamon": "Pasquini", "berylliumsec/nebula": "Pasquini", "pikpikcu/airecon": "Pasquini",
    "xalgorix/xalgorix": "Pasquini (as xalgord/xalgorix)", "stanford-trinity/artemis": "Pasquini",
    "ascit31/dark-moon": "Pasquini",
}

if __name__ == "__main__":
    cats = {"TD": threatdefence(), "GG": gitguardian(), "AP": andpalmier(), "LT": llms_tr()}
    print("catalog sizes:", {k: len(v) for k, v in cats.items()})
    held = {d.split("__", 1)[1].lower(): d for d in os.listdir(HELD) if "__" in d}
    rows = collections.defaultdict(list)
    for repo in sorted(set().union(*cats.values(), EXPERIMENT)):
        inn = [k for k, v in cats.items() if repo in v]
        exp = EXPERIMENT.get(repo, "")
        if "antifox" in repo:  # the ARTEX family is listed by line in SAMPLE.md
            continue
        group = "core" if exp or len(inn) >= 3 else "wider" if len(inn) == 2 else None
        if group:
            copy = held.get(repo.split("/")[1], "to take")
            rows[group].append(f"| {repo} | {exp or '-'} | {', '.join(inn) or '-'} | {copy} |")
    for group in ("core", "wider"):
        print(f"\n### {group} ({len(rows[group])} rows)\n| Repository | Experiment (rule C) | Catalogs (rule D) | Copy |\n|---|---|---|---|")
        print("\n".join(rows[group]))
