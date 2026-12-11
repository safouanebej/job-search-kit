# Prompt 04: Update my profile

> Use whenever something changes: new job or project, a job ended, you learned a tool, got an offer or a
> rejection, or a cv-matcher run asked you questions. Paste the line below and add what changed.

---

Update my profile with what changed: <describe it here, e.g. "I started as Werkstudent at X on 1 March,
title 'Werkstudent Softwareentwicklung', doing Y with Z">.

1. Read `profile.md`, `interview_evidence.md` and the "Personal rules" in `CLAUDE.md`.
2. Ask me the follow-up questions you need (same standard as onboarding: what I did personally, tools and
   their level, real numbers only, exact title and dates). Keep it to one round if possible.
3. Show me the exact lines you'll change in each file, then write them. Set "Last updated" to today.
   Move answered items out of "Open questions".
4. If the change affects my CVs (new job, new project, new professional skill, a job ended), update
   `cv/content.py` too, run `python3 cv/gen_cvs.py --compile`, and check every CV is still ≤ 2 pages.
5. If it affects open applications in the tracker (an offer, a rejection, an interview date), tell me which
   entries to update, or update them in `job_tracker/jobs.db` via the dashboard API if I say so.
