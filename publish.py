"""Milestone publisher for NumberBadlo. Same script runs on GitHub Actions and on the laptop.

Folder layout:
  site/  checkout of main (the learning repo)
  kit/   checkout of the `kit` branch (this script, milestones.json, schedule.json, snapshots/)

  python kit/publish.py          publish the next milestone if it is due, then send its lesson
  python kit/publish.py notify   send the lesson for every published milestone that has none yet

The lesson is a GitHub issue (you get it by email / in the GitHub app) with four parts:
What we did, Why, Where (files and exact lines, linked) and How it works (the full lesson).

Env: GITHUB_TOKEN, GITHUB_REPOSITORY, FORCE=true, DRY_RUN=true, WORK_DIR, NO_API=1 (no GitHub API calls)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
EARLIEST, LATEST, MIN_GAP_HOURS = 10, 22, 3
KEEP = {".github/workflows/publish-milestones.yml", ".github/workflows/lesson-notify.yml"}
OWNER = "PriyanshTiwari-01"
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"

ROOT = Path(os.environ.get("WORK_DIR", "."))
SITE, KIT = ROOT / "site", ROOT / "kit"
FORCE = os.environ.get("FORCE") == "true"
DRY = os.environ.get("DRY_RUN") == "true"
REPO = os.environ.get("GITHUB_REPOSITORY") or f"{OWNER}/NumberBadlo"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
NO_API = bool(os.environ.get("NO_API"))
BASE = f"https://github.com/{REPO}"


def git(*args, capture=True):
    r = subprocess.run(["git", "-C", str(SITE), *args], capture_output=capture,
                       text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stderr}")
    return (r.stdout or "").strip()


def api(method, path, body=None):
    if NO_API:
        return None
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
        return None


def load():
    milestones = json.loads((KIT / "milestones.json").read_text(encoding="utf-8"))
    schedule = {e["milestone"]: datetime.fromisoformat(e["due"]).replace(tzinfo=IST)
                for e in json.loads((KIT / "schedule.json").read_text(encoding="utf-8-sig"))}
    return milestones, schedule


def published_count():
    return len([t for t in git("tag", "-l", "m[0-9][0-9]").splitlines() if t])


# ---------------------------------------------------------------- the lesson -----------
def added_lines(old, new):
    """{path: (status, [(start, end), ...])} for lines added between two commits."""
    out, path = {}, None
    status = {}
    for line in git("diff", "--name-status", old, new).splitlines():
        s, p = line.split("\t", 1)
        status[p] = {"A": "new file", "M": "changed", "D": "deleted"}.get(s[0], "changed")
    for line in git("diff", "--ignore-cr-at-eol", "-U0", old, new).splitlines():
        if line.startswith("+++ "):
            path = None if line == "+++ /dev/null" else line[6:]
            if path:
                out.setdefault(path, [])
        elif line.startswith("@@") and path:
            m = re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line)
            start, count = int(m.group(1)), int(m.group(2) or 1)
            if count:
                rngs = out[path]
                if rngs and start - rngs[-1][1] <= 3:
                    rngs[-1] = (rngs[-1][0], start + count - 1)
                else:
                    rngs.append((start, start + count - 1))
    return {p: (status.get(p, "changed"), r) for p, r in out.items() if r or status.get(p) == "new file"}


def lesson_issue(n, milestones):
    m = milestones[n - 1]
    tag = f"m{n:02d}"
    sha = git("rev-list", "-n", "1", tag)
    old = git("rev-list", "-n", "1", f"m{n - 1:02d}") if n > 1 else EMPTY_TREE
    when = datetime.fromisoformat(git("log", "-1", "--format=%cI", sha)).astimezone(IST)
    lesson = git("show", f"{sha}:lessons/{m['lesson']}").replace("\r\n", "\n")
    summary = next((l[2:] for l in lesson.splitlines() if l.startswith("> ")), m["title"])
    # the "How" part: the lesson without its title and summary line
    how = "\n".join(l for l in lesson.splitlines()[1:] if not l.startswith("> ")).strip()
    how = re.sub(r"^#", "##", how, flags=re.M)  # push lesson headings one level down

    where = []
    for path, (status, rngs) in added_lines(old, sha).items():
        if path.startswith(".github/workflows/publish") or path.endswith("lesson-notify.yml"):
            continue
        links = ", ".join(f"[{a}–{b}]({BASE}/blob/{sha}/{path}#L{a}-L{b})" if a != b
                          else f"[{a}]({BASE}/blob/{sha}/{path}#L{a})" for a, b in rngs[:8])
        more = f" and {len(rngs) - 8} more" if len(rngs) > 8 else ""
        where.append(f"- [`{path}`]({BASE}/blob/{sha}/{path}) ({status})"
                     + (f": lines {links}{more}" if links and status != "new file" else ""))

    compare = (f"See every added line highlighted: [compare with milestone {n - 1}]({BASE}/compare/m{n - 1:02d}...{tag}?w=1)"
               if n > 1 else f"See every added line: [the commit]({BASE}/commit/{sha})")
    body = f"""@{OWNER} milestone **{n} of 12** is live, pushed {when:%a %d %b, %H:%M} IST.

## 1. What we did
> {summary}

**{m['title']}** ({m['phase']}). Commit [`{sha[:7]}`]({BASE}/commit/{sha}): `{m['commit']}`

## 2. Why
{m['why']}

## 3. Where
{chr(10).join(where) or '- (no file changes)'}

{compare}

## 4. How it works
{how}
"""
    return f"Milestone {n}/12: {m['title']}", body


def notify(milestones):
    done = published_count()
    if not done:
        return
    existing = api("GET", "/issues?state=all&per_page=100") or []
    titles = {i.get("title", "") for i in existing}
    for n in range(1, done + 1):
        title, body = lesson_issue(n, milestones)
        if NO_API:
            print(f"--- would open issue: {title}\n{body}")
            continue
        if title in titles:
            continue
        r = api("POST", "/issues", {"title": title, "body": body})
        print(f"Lesson sent: {title}" if r else f"Could not send lesson: {title}")


# ---------------------------------------------------------------- publishing -----------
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


def publish(milestones, schedule):
    published = published_count()
    nxt = published + 1
    now = datetime.now(IST)
    for n in sorted(schedule):
        mark = "done" if n <= published else ("NEXT" if n == nxt else "    ")
        print(f"{mark} {n:2d}. {schedule[n]:%a %d %b %H:%M} IST  {milestones[n - 1]['title']}")

    if nxt > 12:
        print("All 12 milestones are published.")
        if not DRY and os.environ.get("GITHUB_ACTIONS"):
            api("PUT", "/actions/workflows/publish-milestones.yml/disable")
        return False
    if not FORCE:
        reason = None
        if now < schedule[nxt]:
            reason = f"milestone {nxt} is due {schedule[nxt]:%a %d %b %H:%M} IST"
        elif not (EARLIEST <= now.hour < LATEST):
            reason = "outside working hours"
        elif published:
            last = datetime.fromisoformat(git("log", "-1", "--format=%cI"))
            if now - last < timedelta(hours=MIN_GAP_HOURS):
                reason = f"last push was under {MIN_GAP_HOURS}h ago"
        if reason:
            print(f"Now {now:%H:%M} IST: nothing to do, {reason}.")
            return False
    if DRY:
        print(f"Dry run: would publish milestone {nxt} now.")
        return False

    m = milestones[nxt - 1]
    nn = f"{nxt:02d}"
    mirror(KIT / "snapshots" / nn)
    git("add", "-A")
    git("commit", "-q", "-m", m["commit"], "-m",
        f"Milestone {nxt}/12 ({m['phase']}): {m['title']}\nLesson: lessons/{m['lesson']}")
    git("tag", "-a", f"m{nn}", "-m", f"Milestone {nxt}/12: {m['title']}")
    git("push", "--atomic", "origin", "HEAD:main", f"refs/tags/m{nn}", capture=False)
    print(f"Published milestone {nxt}: {git('rev-parse', '--short', 'HEAD')} {m['title']}")
    if nxt == 12 and os.environ.get("GITHUB_ACTIONS"):
        api("POST", "/actions/workflows/pages.yml/dispatches", {"ref": "main"})
    return True


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    milestones, schedule = load()
    if sys.argv[1:] == ["notify"]:
        notify(milestones)
        return
    if publish(milestones, schedule) and os.environ.get("GITHUB_ACTIONS"):
        # pushes made with GitHub's own token don't trigger other workflows,
        # so the cloud run sends the lesson itself (laptop pushes trigger lesson-notify.yml)
        notify(milestones)


if __name__ == "__main__":
    main()
