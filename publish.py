"""Cloud publisher: runs inside GitHub Actions every 15 minutes.

Folder layout on the runner:
  site/  checkout of main (the learning repo)
  kit/   checkout of the `kit` branch (this script, milestones.json, schedule.json, snapshots/)

When the next milestone is due it mirrors kit/snapshots/NN into site/, commits, tags mNN,
pushes, opens an issue with the lesson (that's your notification), and at milestone 12
starts the GitHub Pages deploy.

Env: GITHUB_TOKEN, GITHUB_REPOSITORY, FORCE=true|false, DRY_RUN=true|false, NO_API=1 (tests)
"""
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
EARLIEST, LATEST, MIN_GAP_HOURS = 10, 22, 3
KEEP = {".git", ".github/workflows/publish-milestones.yml"}   # never removed from main
OWNER_MENTION = "@PriyanshTiwari-01"

ROOT = Path(os.environ.get("WORK_DIR", "."))
SITE, KIT = ROOT / "site", ROOT / "kit"
FORCE = os.environ.get("FORCE") == "true"
DRY = os.environ.get("DRY_RUN") == "true"
REPO = os.environ.get("GITHUB_REPOSITORY", "")
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def git(*args, capture=True):
    r = subprocess.run(["git", "-C", str(SITE), *args], capture_output=capture, text=True)
    if r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stderr}")
    return (r.stdout or "").strip()


def api(method, path, body=None):
    if os.environ.get("NO_API"):
        print(f"[test] would call {method} {path}")
        return {}
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        print(f"GitHub API {method} {path} failed: {e.code} {e.read().decode(errors='replace')[:300]}")
        return {}


def mirror(snapshot: Path):
    for p in list(SITE.rglob("*")):
        rel = p.relative_to(SITE).as_posix()
        if rel == ".git" or rel.startswith(".git/") or rel in KEEP:
            continue
        if p.is_file():
            p.unlink()
    for d in sorted((p for p in SITE.rglob("*") if p.is_dir()), key=lambda p: -len(p.parts)):
        rel = d.relative_to(SITE).as_posix()
        if rel != ".git" and not rel.startswith(".git/") and not any(d.iterdir()):
            d.rmdir()
    shutil.copytree(snapshot, SITE, dirs_exist_ok=True)


def main():
    milestones = json.loads((KIT / "milestones.json").read_text(encoding="utf-8"))
    schedule = {e["milestone"]: datetime.fromisoformat(e["due"]).replace(tzinfo=IST)
                for e in json.loads((KIT / "schedule.json").read_text(encoding="utf-8-sig"))}
    published = len([t for t in git("tag", "-l", "m[0-9][0-9]").splitlines() if t])
    nxt = published + 1
    now = datetime.now(IST)

    for n in sorted(schedule):
        mark = "done" if n <= published else ("NEXT" if n == nxt else "    ")
        print(f"{mark} {n:2d}. {schedule[n]:%a %d %b %H:%M} IST  {milestones[n - 1]['title']}")

    if nxt > 12:
        print("All 12 milestones are published.")
        if not DRY:
            api("PUT", "/actions/workflows/publish-milestones.yml/disable")
        return

    if not FORCE:
        reason = None
        if now < schedule[nxt]:
            reason = f"milestone {nxt} is due {schedule[nxt]:%a %d %b %H:%M} IST"
        elif not (EARLIEST <= now.hour < LATEST):
            reason = "outside working hours"
        elif published:
            last = datetime.fromisoformat(git("log", "-1", "--format=%cI"))
            if now - last < timedelta(hours=MIN_GAP_HOURS):
                reason = f"last milestone was under {MIN_GAP_HOURS}h ago"
        if reason:
            print(f"Now {now:%H:%M} IST: nothing to do, {reason}.")
            return
    if DRY:
        print(f"Dry run: would publish milestone {nxt} now.")
        return

    m = milestones[nxt - 1]
    nn = f"{nxt:02d}"
    mirror(KIT / "snapshots" / nn)
    git("add", "-A")
    git("commit", "-q", "-m", m["commit"], "-m",
        f"Milestone {nxt}/12 ({m['phase']}): {m['title']}\nLesson: lessons/{m['lesson']}")
    git("tag", "-a", f"m{nn}", "-m", f"Milestone {nxt}/12: {m['title']}")
    git("push", "origin", "HEAD:main", "--follow-tags", capture=False)
    sha = git("rev-parse", "HEAD")
    stat = git("show", "--stat", "--format=", "HEAD").splitlines()[-1].strip()
    print(f"Published milestone {nxt}: {sha[:7]} {m['title']}")

    lesson = (SITE / "lessons" / m["lesson"]).read_text(encoding="utf-8")
    base = f"https://github.com/{REPO}"
    body = (f"{OWNER_MENTION} milestone {nxt} of 12 is pushed.\n\n"
            f"- **Phase:** {m['phase']}\n- **Commit:** [{sha[:7]}]({base}/commit/{sha}) `{m['commit']}` ({stat})\n"
            f"- **Lesson file:** [lessons/{m['lesson']}]({base}/blob/main/lessons/{m['lesson']})\n\n---\n\n{lesson}")
    api("POST", "/issues", {"title": f"Milestone {nxt}/12: {m['title']}", "body": body})
    if nxt == 12:
        api("POST", "/actions/workflows/pages.yml/dispatches", {"ref": "main"})


if __name__ == "__main__":
    main()
