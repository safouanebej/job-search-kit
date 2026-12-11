# Job search workspace

<!-- Onboarding replaces <OWNER> with the owner's name and fills "Personal rules" below. -->
This repo is <OWNER>'s job-search workspace: a fact profile, CVs generated from code, a job tracker,
a job-hunt skill and a CV-matcher agent.

## First run

If `profile.md` still contains `ONBOARDING_PENDING`, nothing here is set up yet. Before doing anything else,
say so and offer to start onboarding (`/onboard`, or follow `prompts/01_onboarding.md`). Don't search for jobs
or tailor CVs from an empty profile.

## Where things are

- `profile.md`: the **single source of verified facts**: experience, dates, skill levels, target roles,
  CV map, hard filters, personal honesty rules. Update it only with facts the owner has confirmed.
- `interview_evidence.md`: proof and stories behind each CV claim, plus open questions.
- `cv/content.py`: all CV text. `cv/gen_cvs.py`: layout. Edit the text in content.py, then run
  `python3 cv/gen_cvs.py --compile`. Output lands in `cv/en/`, `cv/de/`, `cv/working_student/`.
  Max 2 pages, every section is an unbreakable `cvblock`.
- `job_tracker/`: local dashboard (`python3 job_tracker/server.py`, http://127.0.0.1:8765) on `jobs.db`.
- `applications/<date>_<company>_<role>/`: one folder per application (tailored CV, cover letter, notes.md).
- `inbox/`: drop old CVs, LinkedIn exports, transcripts, project READMEs here for Claude to read. Not committed.
- `prompts/`: copy-paste prompts for setup and maintenance (onboarding, building CVs, dashboard artifact, profile updates).

## Workflow

1. **Find jobs:** the `job-hunt` skill (`/job-hunt`, optional args: `werkstudent`, `fulltime`, a city, a keyword, `quick`).
   It searches, verifies each posting on the employer's own site, scores it, and adds the good ones to the tracker.
2. **Apply to one:** the `cv-matcher` agent with the company + job description or URL. It picks the CV,
   tailors a copy into `applications/`, compiles it, and writes notes and interview prep.
3. **Keep the profile current:** `prompts/04_update_profile.md` whenever something changes (new job, new project, offer).

## Honesty rules (binding, always)

- Never invent metrics, technologies, responsibilities, users, team sizes or achievements.
- Never change job titles or dates. Never turn university work into professional experience.
- A skill appears at the level written in `profile.md` and no higher.
- If a stronger claim might be true, ask the owner; don't write it.
- Never apply, sign up, log in or send anything on the owner's behalf.

## Personal rules

<!-- Filled by onboarding, e.g.:
- AWS is familiarity only.
- The thesis is attributed to the university only, not the company where it was done.
- Summaries contain no graduation year.
-->

## Dashboard artifact

<!-- Filled by prompts/03_dashboard_artifact.md: the claude.ai artifact URL and its database collection names.
     When set, job-hunt also writes new leads there. -->
None yet.
