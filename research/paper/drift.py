"""What changed in each framework's public repository after the commit the study read.

    python -I -X utf8 research/paper/drift.py            # ask GitHub and write research/paper/DRIFT.md

For every coded framework whose copy carries its origin, ask GitHub to compare the pinned commit with the default
branch. Report how many commits were added, and list the commits whose message, or whose changed file names, use one
of the follow-up sheet's search terms. A match is a pointer to read, not a finding: nothing here is coded.
Needs the `gh` command, signed in. Only public repository names and commit hashes are sent.
"""
import datetime, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)  # -I drops the script folder
import check_quotes as cq

TERMS = re.compile(r"honeypot|honey|decoy|canary|deception|tarpit|\btrap|bait|planted|蜜罐|诱饵|欺骗|陷阱", re.I)


def run(*cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.stdout.strip() if p.returncode == 0 else None


def rows():
    for p in sorted(glob.glob(os.path.join(HERE, "coding", "final*", "*.md")), key=lambda p: os.path.basename(p).lower()):
        if os.path.basename(os.path.dirname(p)) not in ("final", "final-wider"):
            continue
        copy, commit, _ = cq.parse(open(p, encoding="utf-8").read())
        fw, folder = os.path.basename(p)[:-3], os.path.join(REPO, copy)
        origin = run("git", "-C", folder, "remote", "get-url", "origin") if os.path.isdir(os.path.join(folder, ".git")) else None
        m = re.search(r"github\.com[:/]([^/]+)/([^/.]+)", origin or "")
        if not (m and commit):
            yield fw, None, "the copy has no public origin or no commit (an exported tree or a mirror)"
            continue
        slug = f"{m.group(1)}/{m.group(2)}"
        out = run("gh", "api", f"repos/{slug}/compare/{commit}...HEAD")
        if out is None:
            yield fw, slug, "GitHub did not answer the comparison (repository gone, renamed or private, or the commit is not in it)"
            continue
        d = json.loads(out)
        hits = [f"`{c['sha'][:8]}` {c['commit']['committer']['date'][:10]}: {c['commit']['message'].splitlines()[0][:90]}"
                for c in d["commits"] if TERMS.search(c["commit"]["message"])]
        files = sorted({f["filename"] for f in d.get("files", []) if TERMS.search(f["filename"])})
        yield fw, slug, (commit[:8], d["ahead_by"], len(d["commits"]), hits, files)


if __name__ == "__main__":
    today = datetime.date.today().isoformat()
    lines, ahead, matched, asked = [], 0, 0, 0
    for fw, slug, res in rows():
        if isinstance(res, str):
            lines.append(f"| {fw} | {slug or '-'} | - | - | {res} |")
            continue
        commit, n, listed, hits, files = res
        asked += 1
        ahead += n > 0
        matched += bool(hits or files)
        note = "; ".join(hits) + ("; files: " + ", ".join(f"`{f}`" for f in files[:8]) if files else "")
        if n > listed:
            note += f" (GitHub lists only the first {listed} commits)"
        lines.append(f"| {fw} | {slug} | `{commit}` | {n} | {note or '-'} |")
    with open(os.path.join(HERE, "DRIFT.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# What changed after the commit the study read (asked on {today})\n\n"
                "Written by `drift.py`; do not edit. For each framework: the commits GitHub lists between the pinned commit and the\n"
                "default branch, and those whose message or changed file names use one of the search terms of `GUARDS.md`.\n"
                "A match is a pointer to read, not a finding.\n\n"
                f"Compared: {asked} of {len(lines)} frameworks. With new commits: {ahead}. With a match: {matched}.\n\n"
                "| Framework | Repository | Pinned commit | Commits since | Matches |\n|---|---|---|---|---|\n" + "\n".join(lines) + "\n")
    print(f"compared {asked} of {len(lines)}; new commits in {ahead}; a match in {matched}")
