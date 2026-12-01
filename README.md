# Nexora Academy — Corporate Training LMS

A simple Learning Management System for employee training, built for the MCA303 IT Project Management course project.
It uses **Python Flask + SQLite + HTML/CSS (Bootstrap 5)** — no complicated setup, and it works offline.

Nexora Technologies and every person in the demo data are fictional.

## Run it (Mac / Windows / Linux)

```bash
cd nexora-academy
pip3 install flask
python3 app.py
```

Open **http://127.0.0.1:5001** in your browser.

To reset all demo data at any time: `python3 seed.py` (rebuilds `nexora.db`).

## Demo accounts (password for all: `demo123`)

| Role | Email | What they see |
|---|---|---|
| Admin (L&D) | tejas.vasishta@nexora.example.com | Everything: analytics, compliance, learners, course builder |
| Manager | harshika.sindwani@nexora.example.com | Analytics and compliance for the Sales team only |
| Employee | jasmohit@nexora.example.com | Dashboard, courses, lessons, quizzes, certificates |

Every other employee works too: `firstname.lastname@nexora.example.com`.

## Features

**Employees**
- Personal dashboard: progress rings, due-soon deadlines, announcements, recommendations
- Course catalogue with search and category filters
- Lesson reader with course outline and "mark complete & continue"
- Three assessments per course, each question carrying marks:
  **Mock Quiz** (practice), **Unit Test** (graded, timed) and **Final Exam** (unlocks completion + certificate)
- Countdown timer with auto-submit, results shown as marks (e.g. 8/10) with answer review
- **My Marks** report card: best marks per course and assessment, attempt history
- Auto-issued certificates (printable / save as PDF)
- Leaderboard

**Admins and managers**
- Analytics dashboard: KPIs and charts (completion by course, status split, weekly trend, department table)
- Compliance tracker: employees × mandatory courses matrix, overdue filter, CSV export
- Learner reports with per-person detail and marks history
- **Gradebook**: marks of every learner per course, class averages, CSV export
- Assign a course to a department with a due date
- Course builder (admin): create/edit courses, add lessons, add questions with marks, set pass mark and time limit
- Announcements

## Project structure

```
app.py            all routes (pages) and business logic
schema.sql        database tables
seed.py           creates nexora.db with demo data
course_data.py    demo course content (lessons + final exam questions)
assessment_data.py  mock quiz and unit test questions
templates/        HTML pages (Jinja templates)
  admin/          admin and manager pages
static/css/       theme (style.css)
static/img/       logo and course covers
static/vendor/    Bootstrap, icons, Chart.js and fonts (offline copies)
```

## Database tables

`users`, `courses`, `lessons`, `assessments`, `questions`, `enrollments`, `lesson_progress`, `quiz_attempts`, `certificates`, `announcements` — see `schema.sql`.

Course status is worked out from the data: **Completed** (quiz passed), **Overdue** (past due date, not completed),
**In progress** (some lessons done) or **Not started**.
