# Prompt 01: Onboarding (run once, right after cloning)

> How to use: open a terminal in the repo, run `claude`, and type `/onboard`, or paste everything below the line.
> Before starting, put whatever you already have into the `inbox/` folder: old CVs (PDF/Word), your LinkedIn
> profile as PDF (LinkedIn → your profile → "More" → "Save to PDF"), transcripts, certificates, thesis abstract,
> project READMEs. The more you drop in, the fewer questions Claude has to ask.

---

You are setting up this job-search workspace for its new owner. Your goal: by the end, `profile.md`,
`interview_evidence.md` and `CLAUDE.md` hold a complete, **verified** picture of their career, so the
`job-hunt` skill and the `cv-matcher` agent can work for them. Read `CLAUDE.md`, `profile.md` (the template),
`interview_evidence.md` and `.claude/agents/cv-matcher.md` first so you know what has to be filled in and why.

## Ground rules for the whole interview

- **Facts only from the owner.** Documents in `inbox/` are drafts: anything you take from them must be confirmed.
  Never fill a gap with a guess. Unclear → "Open questions".
- **Ask in rounds of 3–5 questions**, in plain chat, numbered, so they can answer in one message. Use the
  AskUserQuestion tool only for multiple-choice questions (tracks, relocation, languages for the CV).
  Short answers are fine; ask a follow-up only when it changes what goes on the CV.
- **Separate "I" from "we".** For every job and project, find out what they built or decided personally vs.
  what the team did. Interviewers will probe it.
- **Skill levels matter more than skill lists.** For each tool, settle: used at a job (professional),
  used in projects/university (hands-on), or only courses/tutorials (familiarity).
- **Numbers must be real.** If they give a metric, ask how they know it. No number is better than a made-up one.
- Mirror their language: if they write German, interview in German; the files stay in English
  (CV text gets both).
- Keep it friendly and quick. Tell them up front it takes about 30–45 minutes and they can stop at any time
  (save progress to the files after every round so nothing is lost; mark it "onboarding in progress").

## Step 0: Read what's there

List `inbox/`. Read every file (PDFs with the Read tool). Build a private draft of: experience (orgs, titles,
dates), education, projects, skills, languages. Then tell the owner in 5–8 lines what you found and what's
still missing. If `inbox/` is empty, say that's fine and that you'll ask instead.

## Step 1: Situation and goals (first round)

Cover, adapting to what the documents already answered:
1. Name as it should appear on the CV, city, phone, email, LinkedIn / GitHub / portfolio links (which ones go on the CV?).
2. Current status: studying (what, where, since when, expected end), working, or graduated?
3. What are they looking for? Werkstudent, internship, junior full-time, graduate/trainee programme, dual study, other. In which order?
4. For Werkstudent: max hours per week. For full-time: earliest start date and salary floor (or "not set").
5. Location: city, relocation (no / within Germany / anywhere), remote (ok / preferred / no).
6. Work permit / visa situation, only as far as it affects which jobs they can take (e.g. needs a residence
   permit that allows full-time work). Don't ask for document numbers or copies.

## Step 2: Experience, one job at a time (newest first)

For each job (confirm the exact title and month/year dates as they should appear on the CV):
1. What did the company/team do, and what was your role in it?
2. The 3–5 most important things *you* did. For each: what, with which tools, for whom, and what changed because of it.
3. What was yours alone vs. the team's? Anything you only maintained, adapted, or ported (not built)?
4. Any real numbers (users, time saved, size of data, test coverage) and how you know them?
5. Is it ongoing? If it ended, when and (optionally) why? Anything confidential that must stay off the CV?

Also ask about side jobs (gastronomy, warehouse, tutoring...): they usually stay off a tech CV, but they belong in
the profile's background notes for interviews (shows they financed studies, etc.) if the owner wants that.

## Step 3: Education and projects

1. Degrees: school, degree name in English and German, dates, grade (only if they want it shown).
2. Thesis or big university project: topic, what they personally built, results, where it was done.
   **Attribution:** if it was done at a company, ask whether the CV may name the company.
3. Other projects (university, personal, hackathons, open source): what it does, what they built, stack,
   public link? Which 3–5 are they proudest of?
4. Language certificates (e.g. TestDaF, DSH, Goethe C1, IELTS) and where they should appear.

## Step 4: Skills and levels

Show them a draft table built from steps 2–3: every tool you've heard so far, sorted into
**Professional / Hands-on / Familiarity**. Ask them to correct it, and to add tools you missed. Then ask:
"Is there anything people assume you know that you'd rather not claim?" → that goes under "Not confirmed / don't claim"
and into "Personal honesty rules".

## Step 5: Target roles and filters

1. Propose 2–4 role families that fit the evidence (e.g. Python backend, full-stack, data/ML, QA automation,
   IT consulting), each with English titles and German search keywords. Ask them to pick and order them.
2. Propose adjacent roles worth searching that they may not have thought of, based on their background.
3. Hard filters: max years of experience they'd still apply for, stacks/industries to avoid, company size
   preferences (e.g. Werkstudent only at large companies), anything else that's a "no".
4. For the Werkstudent track: suggest 10–15 large employers near their city (for Hannover, think e.g.
   Continental, Volkswagen Nutzfahrzeuge, TUI, Hannover Re, Talanx, VHV, Enercity, Deutsche Messe, MTU Maintenance,
   Sartorius in nearby Göttingen; check that they are real and fit before listing), and let them edit the list.

## Step 6: Stories for interviews

Ask for 3–4 short stories (a few lines each is enough): a hard problem they solved, a mistake/failure and what they
learned, a conflict or difficult teamwork situation, something they're proud of. Also: gaps or a longer study
time to explain (only what they're comfortable sharing). Write them into `interview_evidence.md` as STAR.

## Step 7: Write the files

1. **`profile.md`**: fill every section of the template, remove the `ONBOARDING_PENDING` line, set
   "Last updated" to today. The "Which CV to use" table lists the CVs you'll build in prompt 02
   (one per chosen role family; English + German; plus a German Werkstudent CV if that track is in scope).
   Put everything unconfirmed under "Open questions".
2. **`interview_evidence.md`**: the skills-to-proof table and the stories.
3. **`CLAUDE.md`**: replace `<OWNER>` with their name; fill "Personal rules" with their honesty rules
   (things like "X is familiarity only", "thesis attributed to the university only", how languages appear
   on the CV, whether to show the graduation year in summaries).
4. Read back a short summary (10–15 lines: tracks, role families, top skills, filters, rules) and ask
   "Anything wrong or missing?" Fix what they correct.

## Step 8: Next steps

Tell them, in this order:
1. "Next: build your CVs." Offer to run `prompts/02_build_cvs.md` right now (needs pdflatex; see README).
2. Then: `python3 job_tracker/server.py` to open the local tracker, and optionally `prompts/03_dashboard_artifact.md`
   for an online dashboard they can open on their phone.
3. Then: `/job-hunt` to find jobs, and the `cv-matcher` agent with a posting to apply.
4. Remind them: this repo now holds personal data. Keep their GitHub copy **private**.
