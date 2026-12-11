"""All CV content. cv/gen_cvs.py turns this into LaTeX.

THIS FILE SHIPS WITH A FICTIONAL EXAMPLE PERSON ("Alex Beispiel") so the generator works right
after cloning. prompts/02_build_cvs.md tells Claude to replace everything here with facts from
profile.md. Never put anything here that is not in profile.md.

Rules for the text:
- It is LaTeX: escape & % $ # _ as \\& \\% \\$ \\# \\_ ; use -- for date ranges.
- A field is either one string (same in every language) or {"en": ..., "de": ...}.
- Bullets: 3-5 per job, start with a short bold label: r"\\textbf{Label:} what you did and why it mattered".
"""

# ── Header ────────────────────────────────────────────────────────────────────
PERSON = dict(
    name="Alex Beispiel",
    phone="+49 000 0000000",
    email="alex.beispiel@example.com",
    city={"en": "Hannover, Germany", "de": "Hannover, Deutschland"},
    # (label shown, URL); delete the ones you don't have
    links=[("linkedin.com/in/example", "https://www.linkedin.com/in/example"),
           ("github.com/example", "https://github.com/example")],
)

LANGUAGES = {
    "en": r"German (fluent) \enspace|\enspace English (fluent)",
    "de": r"Deutsch (fließend) \enspace|\enspace Englisch (fließend)",
}

# ── Experience (newest first). Titles and dates must match profile.md exactly. ─
EXPERIENCE = [
    dict(id="acme",
         org="Example Software GmbH",
         location={"en": "Hannover, Germany", "de": "Hannover, Deutschland"},
         title={"en": "Working Student -- Software Developer", "de": "Werkstudent -- Softwareentwickler"},
         dates={"en": "Apr 2025 -- Present", "de": "04/2025 -- heute"},
         bullets={
             "en": [r"\textbf{Backend services:} Develop REST APIs in Python and FastAPI for an internal ordering tool",
                    r"\textbf{Testing:} Write unit and integration tests with pytest and run them in GitLab CI",
                    r"\textbf{Data:} Design PostgreSQL tables and migrations for new features"],
             "de": [r"\textbf{Backend-Services:} Entwicklung von REST-APIs mit Python und FastAPI für ein internes Bestellsystem",
                    r"\textbf{Testing:} Unit- und Integrationstests mit pytest, ausgeführt in GitLab CI",
                    r"\textbf{Daten:} Entwurf von PostgreSQL-Tabellen und Migrationen für neue Features"]}),
    dict(id="shop",
         org="Example Retail AG",
         location={"en": "Hannover, Germany", "de": "Hannover, Deutschland"},
         title={"en": "Working Student -- IT Support", "de": "Werkstudent -- IT-Support"},
         dates={"en": "Oct 2023 -- Mar 2025", "de": "10/2023 -- 03/2025"},
         bullets={
             "en": [r"\textbf{Support:} Solved hardware and software tickets for about 200 employees",
                    r"\textbf{Automation:} Wrote Python scripts that set up new laptops"],
             "de": [r"\textbf{Support:} Bearbeitung von Hard- und Software-Tickets für rund 200 Mitarbeitende",
                    r"\textbf{Automatisierung:} Python-Skripte zur Einrichtung neuer Laptops"]}),
]

# ── Education (newest first) ──────────────────────────────────────────────────
EDUCATION = [
    dict(school={"en": "Leibniz University Hannover", "de": "Leibniz Universität Hannover"},
         location={"en": "Hannover, Germany", "de": "Hannover, Deutschland"},
         degree={"en": r"B.Sc.\ Computer Science", "de": r"B.Sc.\ Informatik"},
         dates={"en": "Oct 2022 -- Present", "de": "10/2022 -- heute"}),
]

# ── Projects (pick 2-4 per CV in CVS below) ───────────────────────────────────
PROJECTS = {
    "thesis": dict(
        title={"en": "Bachelor's Thesis -- Example Topic", "de": "Bachelorarbeit -- Beispielthema"},
        context={"en": "University, 2026", "de": "Universität, 2026"},
        bullets={"en": ["Built a small web app that shows sensor data in real time"],
                 "de": ["Entwicklung einer kleinen Web-App, die Sensordaten in Echtzeit anzeigt"]},
        stack="Python, FastAPI, React"),
    "portfolio": dict(
        title={"en": "Portfolio Website", "de": "Portfolio-Website"},
        context={"en": "Personal, 2025", "de": "Privat, 2025"},
        bullets={"en": ["Personal website with project write-ups, deployed on Vercel"],
                 "de": ["Persönliche Website mit Projektbeschreibungen, deployt auf Vercel"]},
        stack="TypeScript, React"),
}

# ── The CVs: one entry per target role ────────────────────────────────────────
# file      output name (German gets _de when langs has both)
# langs     ("en", "de") or just one
# folder    optional output folder under cv/ (default: the language code)
# experience / education   optional: which entries and in what order (default: all)
# bullets   optional: {job_id: {"en": [...], "de": [...]}} to replace a job's bullets for this CV
CVS = [
    dict(file="cv_backend_engineer", role="Backend Engineer",
         subject="Backend Engineer, Python Developer, Software Engineer",
         keywords="Python, FastAPI, REST APIs, PostgreSQL, Docker, GitLab CI, pytest",
         headline=r"Backend Engineer \enspace|\enspace Python \textperiodcentered{} FastAPI \textperiodcentered{} PostgreSQL",
         summary={
             "en": "Computer science student with two years of working-student experience. Builds Python and FastAPI services with tests and CI. Fluent in German and English.",
             "de": "Informatikstudent mit zwei Jahren Werkstudentenerfahrung. Entwicklung von Python/FastAPI-Services mit Tests und CI. Deutsch und Englisch fließend."},
         projects=["thesis", "portfolio"],
         skills={
             "en": [("Backend", "Python, FastAPI, REST APIs, PostgreSQL"),
                    ("Tools", "Git, Docker, GitLab CI, Linux"),
                    ("Further Languages", "TypeScript, Java")],
             "de": [("Backend", "Python, FastAPI, REST-APIs, PostgreSQL"),
                    ("Tools", "Git, Docker, GitLab CI, Linux"),
                    ("Weitere Sprachen", "TypeScript, Java")]}),
    dict(file="cv_werkstudent_software", role="Werkstudent Softwareentwicklung", langs=("de",),
         folder="working_student",
         headline=r"Werkstudent \enspace|\enspace Softwareentwicklung \textperiodcentered{} Python",
         summary="Informatikstudent an der Leibniz Universität Hannover mit zwei Jahren Werkstudentenerfahrung. Suche eine Werkstudentenstelle in der Softwareentwicklung (bis 20 h/Woche).",
         projects=["thesis", "portfolio"],
         skills=[("Backend", "Python, FastAPI, REST-APIs, PostgreSQL"),
                 ("Tools", "Git, Docker, GitLab CI, Linux")]),
]
