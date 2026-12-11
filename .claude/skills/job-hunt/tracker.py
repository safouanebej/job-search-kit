"""Helper for the job-hunt skill: list known jobs (for dedup) and add new leads to job_tracker/jobs.db.

Usage:
  python3 .claude/skills/job-hunt/tracker.py known            # one line per known job/application
  python3 .claude/skills/job-hunt/tracker.py add leads.json   # insert leads (skips duplicates)
  python3 .claude/skills/job-hunt/tracker.py export           # all jobs as JSON (for the dashboard artifact)

leads.json: [{"company", "title", "type", "location", "url", "fit", "cv", "notes"}, ...]
type: "werkstudent" | "junior" | "graduate" (graduate/trainee) | "programme" (Master's programme / scholarship)
"""
import json
import os
import re
import sqlite3
import sys
from datetime import datetime

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DB = os.path.join(REPO, "job_tracker", "jobs.db")
APPS = os.path.join(REPO, "applications")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


TYPES = {"", "werkstudent", "junior", "graduate", "programme"}


sys.path.insert(0, os.path.join(REPO, "job_tracker"))
from server import SCHEMA  # noqa: E402  (one schema for the server and this helper)


def connect():
    con = sqlite3.connect(DB)
    con.execute(SCHEMA)
    if "type" not in {r[1] for r in con.execute("PRAGMA table_info(jobs)")}:
        con.execute("ALTER TABLE jobs ADD COLUMN type TEXT NOT NULL DEFAULT ''")
    return con


def known_rows(con):
    return con.execute("SELECT company, title, url, status FROM jobs").fetchall()


def cmd_known():
    con = connect()
    for company, title, url, status in known_rows(con):
        print(f"DB   | {status:9} | {company} | {title} | {url}")
    if os.path.isdir(APPS):
        for d in sorted(os.listdir(APPS)):
            if os.path.isdir(os.path.join(APPS, d)):
                print(f"APP  | folder    | {d}")


def cmd_add(path):
    leads = json.load(open(path))
    con = connect()
    rows = known_rows(con)
    urls = {norm(r[2]) for r in rows if r[2]}
    pairs = {(norm(r[0]), norm(r[1])) for r in rows}
    now = datetime.now().isoformat(timespec="seconds")
    added = skipped = 0
    for j in leads:
        if norm(j.get("url")) in urls or (norm(j["company"]), norm(j.get("title"))) in pairs:
            print(f"skip (duplicate): {j['company']} | {j.get('title', '')}")
            skipped += 1
            continue
        if j.get("type", "") not in TYPES:
            sys.exit(f"bad type {j['type']!r} for {j['company']}; use one of {sorted(TYPES - {''})}")
        con.execute(
            "INSERT INTO jobs (company, title, type, location, url, fit, cv, status, notes, created_at, updated_at)"
            " VALUES (?,?,?,?,?,?,?, 'to apply', ?,?,?)",
            (j["company"], j.get("title", ""), j.get("type", ""), j.get("location", ""), j.get("url", ""), j.get("fit"),
             j.get("cv", ""), j.get("notes", ""), now, now))
        urls.add(norm(j.get("url")))
        pairs.add((norm(j["company"]), norm(j.get("title"))))
        added += 1
    con.commit()
    print(f"added {added}, skipped {skipped}")


def cmd_export():
    con = connect()
    con.row_factory = sqlite3.Row
    print(json.dumps([dict(r) for r in con.execute("SELECT * FROM jobs ORDER BY id")], indent=1, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "known":
        cmd_known()
    elif len(sys.argv) == 2 and sys.argv[1] == "export":
        cmd_export()
    elif len(sys.argv) == 3 and sys.argv[1] == "add":
        cmd_add(sys.argv[2])
    else:
        sys.exit(__doc__)
