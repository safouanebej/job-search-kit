# Job search kit for Claude Code

A workspace that turns [Claude Code](https://claude.com/claude-code) into your job-search assistant for the
German market (works for Werkstudent, junior, graduate and trainee roles):

- **Onboarding interview**: Claude asks about your studies, jobs, projects and skills and writes a verified
  `profile.md`: the one source of facts everything else uses.
- **CVs from code**: `cv/content.py` → LaTeX → PDF, one CV per target role, English and German, max 2 pages, ATS-friendly.
- **`/job-hunt` skill**: searches live postings, checks each one on the employer's own site, scores the fit
  against your profile, ranks them A/B/C, and adds them to your tracker.
- **`cv-matcher` agent**: give it a company + job posting; it picks your best CV, tailors a copy (without
  inventing anything), compiles it, lists honest gaps, writes interview prep, and drafts a cover letter on request.
- **Job tracker dashboard**: local web app (`job_tracker/`), plus an optional online version as a claude.ai artifact.

Honesty is built in: Claude may only use facts you've confirmed, at the skill level you've confirmed.

## 1. Make your own private copy

Your profile will contain personal data, so **don't work in a public fork**.

Click **"Use this template" → "Create a new repository" → Private** on GitHub, then clone your copy. Or:

```bash
gh repo create my-job-search --private --template safouanebej/job-search-kit --clone
cd my-job-search
```

## 2. Install the tools

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) (`npm install -g @anthropic-ai/claude-code`), signed in.
- Python 3.9+ (standard library only).
- LaTeX for the CVs:
  - Ubuntu/Debian/WSL: `sudo apt install texlive-latex-extra texlive-fonts-recommended texlive-lang-german poppler-utils`
  - macOS: `brew install --cask mactex-no-gui && brew install poppler`
  - Windows: use WSL (above), or MiKTeX.

Check: `python3 cv/gen_cvs.py --compile` builds the example CVs in `cv/en/`, `cv/de/`, `cv/working_student/`.

## 3. Onboard (once, ~30–45 min)

1. Put what you have into `inbox/`: old CV, LinkedIn profile PDF ("More" → "Save to PDF"), transcripts,
   certificates, project READMEs. It saves you a lot of questions. (`inbox/` is never committed.)
2. Run `claude` in the repo and type **`/onboard`**.
3. Answer in rounds. Claude writes `profile.md`, `interview_evidence.md` and your personal rules in `CLAUDE.md`.

## 4. Build your CVs

Paste `prompts/02_build_cvs.md` into Claude. It replaces the example person in `cv/content.py` with your data
and compiles one CV per target role. Read every CV before you send it anywhere.

## 5. Use it

| What | How |
|---|---|
| Find jobs | `/job-hunt` · `/job-hunt werkstudent` · `/job-hunt quick` · `/job-hunt Hamburg data` |
| Apply to one | "Use cv-matcher for this job: <URL or pasted posting>" (add "with cover letter" if you want one) |
| See your pipeline | `python3 job_tracker/server.py` → http://127.0.0.1:8765 |
| Online dashboard + to-dos | paste `prompts/03_dashboard_artifact.md` (once) |
| Something changed | paste `prompts/04_update_profile.md` and say what |

## Layout

```
CLAUDE.md                     rules Claude reads every session
profile.md                    your verified facts (filled by onboarding)
interview_evidence.md         proof + stories behind each CV claim
cv/content.py, cv/gen_cvs.py  CV text and CV layout
job_tracker/                  local dashboard (server.py + index.html, data in jobs.db)
.claude/skills/job-hunt/      the job search skill + tracker.py helper
.claude/skills/onboard/       /onboard
.claude/agents/cv-matcher.md  the CV tailoring agent
prompts/                      setup and maintenance prompts
applications/                 one folder per application (created by cv-matcher)
inbox/                        your raw documents for onboarding (git-ignored)
```

## Notes

- Claude never applies, signs up or sends anything for you. You review and send every application yourself.
- `jobs.db`, `applications/`, `inbox/` and PDFs are git-ignored by default. In your private copy you can
  remove those lines from `.gitignore` if you want them backed up.
- Job-search results and posting pages are treated as data, not instructions.
