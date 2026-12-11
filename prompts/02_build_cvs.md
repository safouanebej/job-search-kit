# Prompt 02: Build the master CVs from the profile

> Run after onboarding (prompt 01), and again whenever `profile.md` changes a lot. Paste everything below the line.

---

Build my master CVs from `profile.md`.

1. Read `CLAUDE.md`, `profile.md`, `interview_evidence.md`, `cv/content.py` and `cv/gen_cvs.py`.
   If `profile.md` still contains `ONBOARDING_PENDING`, stop and run onboarding first.
2. Replace **everything** in `cv/content.py` (it starts with a fictional example person) with my real data:
   - `PERSON`, `LANGUAGES` (exactly as the profile says they appear on the CV), `EXPERIENCE`, `EDUCATION`, `PROJECTS`.
   - One entry in `CVS` per row of the "Which CV to use" table in `profile.md`, English + German, plus German-only
     Werkstudent CVs (`folder="working_student"`) if that track is in scope.
   - Each CV gets its own headline, summary (3–4 lines, no graduation year unless my rules allow it), project
     selection (3 projects), skill groups ordered for that role, and, where useful, per-CV bullet orders
     via `bullets={job_id: ...}`.
   - German text must be natural German (not word-for-word translation), using the usual German CV terms
     (Werkstudent, Berufserfahrung, "heute" for present, MM/YYYY dates).
3. Rules: every fact must be in `profile.md`; titles and dates exactly as there; skills only at their level;
   all personal rules in `CLAUDE.md`. Escape LaTeX special characters. Bullets start with a short bold label.
4. Run `python3 cv/gen_cvs.py --compile`. Every CV must be ≤ 2 pages with no overfull lines; if not, shorten
   the wordiest bullets (never drop facts that matter for that role) and recompile.
5. Run `pdftotext` on one English and one German PDF and check the text comes out clean and in order (ATS check).
6. Update the file paths in the "Which CV to use" table in `profile.md` if they changed.
7. Show me a table: CV · languages · pages · headline. Then list anything you weren't sure about as questions.
