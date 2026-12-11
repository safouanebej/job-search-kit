# Prompt 03: Online dashboard (claude.ai artifact)

> The repo already has a local dashboard: `python3 job_tracker/server.py` → http://127.0.0.1:8765.
> This prompt builds the same tracker as a private **claude.ai artifact** with its own database, so you can open
> it on your phone and Claude can update it from any session. It also adds a small to-do checklist for deadlines.
>
> Needs: Claude Code signed in with your claude.ai account, and the artifacts tools (named like
> `claude-artifacts`). If Claude says it doesn't have them, ask it how to enable the artifacts connector,
> or skip this prompt: the local dashboard does everything except phone access.
>
> Paste everything below the line. Run it once; to change the page later, just ask Claude.

---

Build me an online version of my job tracker as a claude.ai artifact, then fill it with my data.

## 1. Learn the platform first

Call the artifacts `guide` tool (intent "other", then topics "pages" and "design") and `describe_capabilities`
for the **db** capability before writing anything. Follow what they say about databases, page rules and
publishing. Records live in the artifact's database, never in the page HTML or localStorage.

## 2. The page: same features as the local dashboard

Read `job_tracker/index.html` and `job_tracker/server.py`: the artifact should work like that page, with the
database replacing the `/api/jobs` calls. Keep its look (clean, light and dark mode) unless the design guide says otherwise.

**Collection `jobs`**, one document per job, same fields as `jobs.db`:
`company` (required), `title`, `type` (`werkstudent` | `junior` | `graduate` | `programme` | ""), `location`,
`url`, `fit` (0–100 or null), `cv` (path in the repo, shown as text), `status` (`to apply` | `applied` |
`interview` | `offer` | `rejected` | `closed`), `applied_date` (YYYY-MM-DD), `next_step`, `notes`,
`created_at`, `updated_at`, plus `local_id` (the id in `jobs.db`, for syncing).

Features to keep:
- Pipeline counts per status at the top (clicking one filters to it).
- Tabs: Leads (to apply) · Applications (applied, interview, offer) · Finished (rejected, closed) · All.
- Type filter chips with counts, search over company/role/location/notes, sort by fit / recently changed /
  applied date / company.
- Cards: fit badge coloured by tier (≥ 75 green, 60–74 amber, below grey), type badge, an "Unverified" badge
  when notes start with "Unverified", status dropdown on the card, highlighted next step, collapsible notes,
  link to the posting.
- "Mark as applied" sets `applied_date` to today (local date) if empty.
- Add / edit form in a dialog built into the page (no `confirm()`/`alert()`, they're blocked), delete with
  an in-page confirmation.

**Collection `tasks`**: a small checklist under the job board for deadlines and to-dos: `title`, `due`
(YYYY-MM-DD or ""), `time` (HH:MM or ""), `cat` (`apply` | `interview` | `cv` | `study` | `other`),
`notes`, `done`, `doneAt`, `createdAt`, `updatedAt`. Overdue and due-today items stand out; done ones fold away.

Database rules: only I (the owner) can read and write. Write the page to `job_tracker/artifact/index.html` in
this repo and publish it from that file (title "Job tracker", icon "briefcase" or similar).

## 3. Fill it with my data

1. Run `python3 .claude/skills/job-hunt/tracker.py export` and write every job into `jobs` (keep `local_id`).
2. **Notes:** for each job that has a folder in `applications/`, read its `notes.md` and put a short summary
   in the job's `notes`: fit score, chosen CV, top 2 gaps, and the date. Keep the existing notes text, add
   below it. Set `cv` to the tailored PDF path if there is one.
3. **Tasks:** add a task for every job with a `next_step` that contains a date, and one "Follow up" task
   10 days after each `applied_date` for jobs still in `applied`. Ask me if anything else is coming up
   (interviews, tests, deadlines) and add those too.
4. Open the page and check it shows the right counts.

## 4. Remember it

In `CLAUDE.md`, replace "None yet." in the "Dashboard artifact" section with the artifact URL and slug, the
collection names and field lists, and this rule: "When adding or changing jobs (job-hunt, cv-matcher, status
changes I mention), update both `jobs.db` (tracker.py) and the artifact's `jobs` collection. When I mention a
deadline, add it to `tasks`." Then give me the link and tell me how to pin it in the claude.ai sidebar.
