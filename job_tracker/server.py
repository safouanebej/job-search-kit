"""Job tracker: a tiny local web app for job leads and applications.

Zero dependencies (Python standard library only). Data lives in jobs.db (SQLite) next to this file.

Usage:  python3 job_tracker/server.py            -> http://127.0.0.1:8765
        python3 job_tracker/server.py --port 9000
"""
import argparse
import json
import mimetypes
import os
import sqlite3
import webbrowser
from datetime import date, datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DB_PATH = os.path.join(HERE, "jobs.db")

STATUSES = ["to apply", "applied", "interview", "offer", "rejected", "closed"]
# Job type ("" = not set). Labels live in index.html.
TYPES = ["werkstudent", "junior", "graduate", "programme"]
FIELDS = ["company", "title", "type", "location", "url", "fit", "cv", "status",
          "applied_date", "next_step", "notes"]
# Files the UI may open (tailored CVs, notes); nothing outside these folders is served.
FILE_ROOTS = [os.path.join(REPO, "applications"), os.path.join(REPO, "cv")]
FILE_EXTS = {".pdf", ".tex", ".md", ".txt"}

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  company      TEXT NOT NULL,
  title        TEXT NOT NULL DEFAULT '',
  type         TEXT NOT NULL DEFAULT '',
  location     TEXT NOT NULL DEFAULT '',
  url          TEXT NOT NULL DEFAULT '',
  fit          INTEGER,
  cv           TEXT NOT NULL DEFAULT '',
  status       TEXT NOT NULL DEFAULT 'to apply',
  applied_date TEXT NOT NULL DEFAULT '',
  next_step    TEXT NOT NULL DEFAULT '',
  notes        TEXT NOT NULL DEFAULT '',
  created_at   TEXT NOT NULL,
  updated_at   TEXT NOT NULL
);
"""


def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute(SCHEMA)
    # Older databases were created before the "type" column existed.
    if "type" not in {r[1] for r in con.execute("PRAGMA table_info(jobs)")}:
        con.execute("ALTER TABLE jobs ADD COLUMN type TEXT NOT NULL DEFAULT ''")
    return con


def now():
    return datetime.now().isoformat(timespec="seconds")


def clean(data, partial):
    """Validate an incoming job payload; returns (dict, error)."""
    out = {}
    for k in FIELDS:
        if k not in data:
            continue
        v = data[k]
        if k == "fit":
            if v in (None, ""):
                v = None
            else:
                try:
                    v = int(v)
                except (TypeError, ValueError):
                    return None, "fit must be a number 0-100"
                if not 0 <= v <= 100:
                    return None, "fit must be between 0 and 100"
        else:
            v = "" if v is None else str(v).strip()
        out[k] = v
    if "status" in out and out["status"] not in STATUSES:
        return None, f"status must be one of {STATUSES}"
    if out.get("type") and out["type"] not in TYPES:
        return None, f"type must be one of {TYPES} or empty"
    if not partial and not out.get("company"):
        return None, "company is required"
    if "company" in out and not out["company"]:
        return None, "company cannot be empty"
    # Moving a job to "applied" without a date stamps today's date.
    if out.get("status") == "applied" and not out.get("applied_date") and "applied_date" not in data:
        out["applied_date"] = date.today().isoformat()
    return out, None


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # keep the terminal quiet
        pass

    # ── helpers ──────────────────────────────────────────────────────────────
    def send(self, code, body=b"", ctype="application/json"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def error(self, code, msg):
        self.send(code, {"error": msg})

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(n) or b"{}")
        except json.JSONDecodeError:
            return None
        return data if isinstance(data, dict) else None

    def job_id(self, path):
        parts = path.strip("/").split("/")
        if len(parts) == 3 and parts[:2] == ["api", "jobs"] and parts[2].isdigit():
            return int(parts[2])
        return None

    # ── routes ───────────────────────────────────────────────────────────────
    def do_GET(self):
        u = urlparse(self.path)
        if u.path in ("/", "/index.html"):
            with open(os.path.join(HERE, "index.html"), "rb") as f:
                return self.send(200, f.read(), "text/html; charset=utf-8")
        if u.path == "/api/jobs":
            with db() as con:
                rows = con.execute("SELECT * FROM jobs ORDER BY id").fetchall()
            return self.send(200, {"jobs": [dict(r) for r in rows], "statuses": STATUSES, "types": TYPES})
        if u.path == "/file":
            return self.serve_file(parse_qs(u.query).get("path", [""])[0])
        self.error(404, "not found")

    def do_POST(self):
        if urlparse(self.path).path != "/api/jobs":
            return self.error(404, "not found")
        data = self.body()
        if data is None:
            return self.error(400, "invalid JSON")
        job, err = clean(data, partial=False)
        if err:
            return self.error(400, err)
        job.setdefault("status", "to apply")
        job["created_at"] = job["updated_at"] = now()
        cols = ", ".join(job)
        with db() as con:
            cur = con.execute(f"INSERT INTO jobs ({cols}) VALUES ({', '.join('?' * len(job))})",
                              list(job.values()))
            row = con.execute("SELECT * FROM jobs WHERE id = ?", (cur.lastrowid,)).fetchone()
        self.send(201, dict(row))

    def do_PUT(self):
        jid = self.job_id(urlparse(self.path).path)
        if jid is None:
            return self.error(404, "not found")
        data = self.body()
        if data is None:
            return self.error(400, "invalid JSON")
        job, err = clean(data, partial=True)
        if err:
            return self.error(400, err)
        job["updated_at"] = now()
        sets = ", ".join(f"{k} = ?" for k in job)
        with db() as con:
            cur = con.execute(f"UPDATE jobs SET {sets} WHERE id = ?", [*job.values(), jid])
            if cur.rowcount == 0:
                return self.error(404, "job not found")
            row = con.execute("SELECT * FROM jobs WHERE id = ?", (jid,)).fetchone()
        self.send(200, dict(row))

    def do_DELETE(self):
        jid = self.job_id(urlparse(self.path).path)
        if jid is None:
            return self.error(404, "not found")
        with db() as con:
            cur = con.execute("DELETE FROM jobs WHERE id = ?", (jid,))
        if cur.rowcount == 0:
            return self.error(404, "job not found")
        self.send(204)

    def serve_file(self, rel):
        full = os.path.realpath(os.path.join(REPO, rel))
        allowed = any(full.startswith(os.path.realpath(r) + os.sep) for r in FILE_ROOTS)
        if not rel or not allowed or os.path.splitext(full)[1].lower() not in FILE_EXTS:
            return self.error(403, "file not allowed")
        if not os.path.isfile(full):
            return self.error(404, "file not found")
        ctype = mimetypes.guess_type(full)[0] or "text/plain"
        if ctype.startswith("text/") or full.endswith((".tex", ".md")):
            ctype = "text/plain; charset=utf-8"
        with open(full, "rb") as f:
            self.send(200, f.read(), ctype)


def main():
    ap = argparse.ArgumentParser(description="Local job tracker")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()
    db().close()
    url = f"http://127.0.0.1:{args.port}"
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Job tracker running at {url}  (Ctrl+C to stop)\nDatabase: {DB_PATH}")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
