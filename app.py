"""
Nexora Academy - a simple corporate training LMS.
Built with Flask + SQLite. Run:  python app.py   then open http://127.0.0.1:5000
"""

import os
import csv
import io
import sqlite3
from datetime import date, datetime, timedelta
from functools import wraps

from flask import (Flask, Response, abort, flash, g, redirect, render_template,
                   request, session, url_for)
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = "nexora-academy-demo-key"   # change this for a real deployment
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nexora.db")


# ------------------------------------------------------------------ database helpers

def get_db():
    """One SQLite connection per request."""
    if "db" not in g:
        g.db = sqlite3.connect(DB_FILE)
        g.db.row_factory = sqlite3.Row          # rows behave like dictionaries
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query(sql, args=(), one=False):
    rows = get_db().execute(sql, args).fetchall()
    return (rows[0] if rows else None) if one else rows


def execute(sql, args=()):
    db = get_db()
    cur = db.execute(sql, args)
    db.commit()
    return cur.lastrowid


def today():
    return date.today().isoformat()


# ------------------------------------------------------------------ login helpers

def current_user():
    if "user_id" not in session:
        return None
    if "user" not in g:
        g.user = query("SELECT * FROM users WHERE id = ?", (session["user_id"],), one=True)
    return g.user


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


def roles_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if current_user()["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


@app.context_processor
def inject_globals():
    return {"me": current_user(), "today_str": today()}


# ------------------------------------------------------------------ template filters

@app.template_filter("nice_date")
def nice_date(value):
    if not value:
        return "—"
    return datetime.fromisoformat(value[:10]).strftime("%d %b %Y")


@app.template_filter("initials")
def initials(name):
    parts = name.split()
    if len(parts) == 1:
        return parts[0][:2].upper()          # single name, e.g. "Jasmohit" -> "JA"
    return (parts[0][0] + parts[1][0]).upper()


@app.template_filter("avatar_color")
def avatar_color(user_id):
    colors = ["#6366F1", "#EC4899", "#F59E0B", "#10B981", "#8B5CF6", "#14B8A6", "#F97316", "#3B82F6"]
    return colors[int(user_id) % len(colors)]


@app.template_filter("days_left")
def days_left(due):
    if not due:
        return None
    return (date.fromisoformat(due) - date.today()).days


# ------------------------------------------------------------------ progress logic

ENROLLMENT_SQL = """
    SELECT e.*, c.title, c.category, c.cover, c.is_mandatory, c.has_certificate, c.level,
           u.name AS user_name, u.department, u.designation,
           (SELECT COUNT(*) FROM lessons l WHERE l.course_id = c.id) AS total_lessons,
           (SELECT COUNT(*) FROM lesson_progress lp JOIN lessons l ON l.id = lp.lesson_id
             WHERE l.course_id = c.id AND lp.user_id = e.user_id) AS done_lessons
    FROM enrollments e
    JOIN courses c ON c.id = e.course_id
    JOIN users u ON u.id = e.user_id
"""


def with_status(rows):
    """Add percent + status (Completed / Overdue / In progress / Not started) to enrollment rows."""
    result = []
    for r in rows:
        r = dict(r)
        r["percent"] = round(100 * r["done_lessons"] / r["total_lessons"]) if r["total_lessons"] else 0
        if r["completed_on"]:
            r["status"] = "Completed"
        elif r["due_date"] and r["due_date"] < today():
            r["status"] = "Overdue"
        elif r["done_lessons"] > 0:
            r["status"] = "In progress"
        else:
            r["status"] = "Not started"
        result.append(r)
    return result


def get_enrollments(where="1=1", args=()):
    return with_status(query(ENROLLMENT_SQL + " WHERE " + where + " ORDER BY e.due_date IS NULL, e.due_date", args))


def visible_users_sql():
    """Admins see everyone; managers only see their own department."""
    me = current_user()
    if me["role"] == "admin":
        return "1=1", ()
    return "u.department = ?", (me["department"],)


ASSESSMENT_SQL = """
    SELECT a.*,
           (SELECT COUNT(*) FROM questions q WHERE q.assessment_id = a.id) AS question_count,
           (SELECT COALESCE(SUM(q.marks), 0) FROM questions q WHERE q.assessment_id = a.id) AS total_marks,
           (SELECT MAX(qa.marks) FROM quiz_attempts qa WHERE qa.assessment_id = a.id AND qa.user_id = ?) AS best_marks,
           (SELECT MAX(qa.score) FROM quiz_attempts qa WHERE qa.assessment_id = a.id AND qa.user_id = ?) AS best_score,
           (SELECT COUNT(*) FROM quiz_attempts qa WHERE qa.assessment_id = a.id AND qa.user_id = ?) AS attempts
    FROM assessments a
"""

KIND_LABELS = {"mock": "Mock Quiz", "test": "Unit Test", "final": "Final Exam"}


def get_assessments(course_id, user_id):
    """All assessments of a course, with this user's best marks."""
    return query(ASSESSMENT_SQL + " WHERE a.course_id = ? ORDER BY a.position", (user_id, user_id, user_id, course_id))


@app.template_filter("kind_label")
def kind_label(kind):
    return KIND_LABELS.get(kind, kind)


# ------------------------------------------------------------------ auth routes

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        user = query("SELECT * FROM users WHERE email = ?", (email,), one=True)
        if user and check_password_hash(user["password"], request.form["password"]):
            session.clear()
            session["user_id"] = user["id"]
            if user["role"] in ("admin", "manager"):
                return redirect(request.args.get("next") or url_for("admin_dashboard"))
            return redirect(request.args.get("next") or url_for("dashboard"))
        flash("Wrong email or password.", "danger")
    demo_accounts = query("""SELECT name, email, role, designation FROM users
                             WHERE email IN ('tejas.vasishta@nexora.example.com','harshika.sindwani@nexora.example.com',
                                             'jasmohit@nexora.example.com')
                             ORDER BY CASE role WHEN 'admin' THEN 1 WHEN 'manager' THEN 2 ELSE 3 END""")
    return render_template("login.html", demo_accounts=demo_accounts)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ------------------------------------------------------------------ learner pages

@app.route("/")
@login_required
def dashboard():
    me = current_user()
    mine = get_enrollments("e.user_id = ?", (me["id"],))
    stats = {
        "enrolled": len(mine),
        "completed": sum(1 for e in mine if e["status"] == "Completed"),
        "certificates": query("SELECT COUNT(*) n FROM certificates WHERE user_id = ?", (me["id"],), one=True)["n"],
        "minutes": query("""SELECT COALESCE(SUM(l.minutes),0) m FROM lesson_progress lp
                            JOIN lessons l ON l.id = lp.lesson_id WHERE lp.user_id = ?""", (me["id"],), one=True)["m"],
    }
    continue_learning = [e for e in mine if e["status"] in ("In progress", "Overdue", "Not started")][:3]
    due_soon = [e for e in mine if e["due_date"] and e["status"] != "Completed"]
    announcements = query("SELECT * FROM announcements ORDER BY created_on DESC LIMIT 3")
    results = query("""SELECT qa.*, a.title AS assessment, a.kind, c.title AS course FROM quiz_attempts qa
                       JOIN assessments a ON a.id = qa.assessment_id JOIN courses c ON c.id = qa.course_id
                       WHERE qa.user_id = ? ORDER BY qa.attempted_on DESC, qa.id DESC LIMIT 4""", (me["id"],))
    recommended = query("""SELECT c.* FROM courses c WHERE c.id NOT IN
                           (SELECT course_id FROM enrollments WHERE user_id = ?) LIMIT 3""", (me["id"],))
    return render_template("dashboard.html", stats=stats, continue_learning=continue_learning,
                           due_soon=due_soon, announcements=announcements, recommended=recommended, results=results)


@app.route("/my-learning")
@login_required
def my_learning():
    mine = get_enrollments("e.user_id = ?", (current_user()["id"],))
    return render_template("my_learning.html", enrollments=mine)


@app.route("/courses")
@login_required
def courses():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "")
    sql = """SELECT c.*, u.name AS instructor,
                (SELECT COUNT(*) FROM lessons WHERE course_id = c.id) AS lesson_count,
                (SELECT COALESCE(SUM(minutes),0) FROM lessons WHERE course_id = c.id) AS minutes,
                (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id) AS learners,
                (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id AND user_id = ?) AS is_enrolled
             FROM courses c JOIN users u ON u.id = c.instructor_id WHERE 1=1"""
    args = [current_user()["id"]]
    if q:
        sql += " AND (c.title LIKE ? OR c.short_intro LIKE ?)"
        args += [f"%{q}%", f"%{q}%"]
    if category:
        sql += " AND c.category = ?"
        args.append(category)
    sql += " ORDER BY c.is_mandatory DESC, c.title"
    categories = [r["category"] for r in query("SELECT DISTINCT category FROM courses ORDER BY category")]
    return render_template("courses.html", courses=query(sql, args), categories=categories, q=q, category=category)


@app.route("/courses/<int:course_id>")
@login_required
def course_detail(course_id):
    me = current_user()
    course = query("""SELECT c.*, u.name AS instructor, u.designation AS instructor_title, u.id AS instructor_id
                      FROM courses c JOIN users u ON u.id = c.instructor_id WHERE c.id = ?""", (course_id,), one=True)
    if not course:
        abort(404)
    lessons = query("""SELECT l.*, lp.completed_on FROM lessons l
                       LEFT JOIN lesson_progress lp ON lp.lesson_id = l.id AND lp.user_id = ?
                       WHERE l.course_id = ? ORDER BY l.position""", (me["id"], course_id))
    enrollment = get_enrollments("e.user_id = ? AND e.course_id = ?", (me["id"], course_id))
    enrollment = enrollment[0] if enrollment else None
    next_lesson = next((l for l in lessons if not l["completed_on"]), None)
    certificate = query("SELECT * FROM certificates WHERE user_id = ? AND course_id = ?", (me["id"], course_id), one=True)
    assessments = get_assessments(course_id, me["id"])
    stats = query("""SELECT COUNT(*) learners, SUM(completed_on IS NOT NULL) completed
                     FROM enrollments WHERE course_id = ?""", (course_id,), one=True)
    modules = {}
    for l in lessons:
        modules.setdefault(l["module"] or "Lessons", []).append(l)
    return render_template("course.html", course=course, lessons=lessons, modules=modules, enrollment=enrollment,
                           next_lesson=next_lesson, certificate=certificate, assessments=assessments, stats=stats,
                           minutes=sum(l["minutes"] for l in lessons))


@app.route("/courses/<int:course_id>/enroll", methods=["POST"])
@login_required
def enroll(course_id):
    execute("INSERT OR IGNORE INTO enrollments (user_id, course_id, enrolled_on) VALUES (?,?,?)",
            (current_user()["id"], course_id, today()))
    flash("You're enrolled. Happy learning!", "success")
    first = query("SELECT id FROM lessons WHERE course_id = ? ORDER BY position LIMIT 1", (course_id,), one=True)
    return redirect(url_for("lesson", lesson_id=first["id"]) if first else url_for("course_detail", course_id=course_id))


@app.route("/lessons/<int:lesson_id>")
@login_required
def lesson(lesson_id):
    me = current_user()
    lesson = query("SELECT * FROM lessons WHERE id = ?", (lesson_id,), one=True)
    if not lesson:
        abort(404)
    course = query("SELECT * FROM courses WHERE id = ?", (lesson["course_id"],), one=True)
    if not query("SELECT 1 FROM enrollments WHERE user_id = ? AND course_id = ?", (me["id"], course["id"]), one=True):
        flash("Enroll in the course to open its lessons.", "warning")
        return redirect(url_for("course_detail", course_id=course["id"]))
    lessons = query("""SELECT l.id, l.title, l.module, l.minutes, l.position, lp.completed_on FROM lessons l
                       LEFT JOIN lesson_progress lp ON lp.lesson_id = l.id AND lp.user_id = ?
                       WHERE l.course_id = ? ORDER BY l.position""", (me["id"], course["id"]))
    index = [l["id"] for l in lessons].index(lesson_id)
    prev_lesson = lessons[index - 1] if index > 0 else None
    next_lesson = lessons[index + 1] if index + 1 < len(lessons) else None
    done = sum(1 for l in lessons if l["completed_on"])
    return render_template("lesson.html", lesson=lesson, course=course, lessons=lessons, done=done,
                           prev_lesson=prev_lesson, next_lesson=next_lesson,
                           is_done=bool(lessons[index]["completed_on"]))


@app.route("/lessons/<int:lesson_id>/complete", methods=["POST"])
@login_required
def complete_lesson(lesson_id):
    lesson = query("SELECT * FROM lessons WHERE id = ?", (lesson_id,), one=True)
    execute("INSERT OR IGNORE INTO lesson_progress VALUES (?,?,?)", (current_user()["id"], lesson_id, today()))
    nxt = query("SELECT id FROM lessons WHERE course_id = ? AND position > ? ORDER BY position LIMIT 1",
                (lesson["course_id"], lesson["position"]), one=True)
    if nxt:
        return redirect(url_for("lesson", lesson_id=nxt["id"]))
    flash("All lessons done! Take the final exam to finish the course.", "success")
    return redirect(url_for("quiz", course_id=lesson["course_id"]))


@app.route("/courses/<int:course_id>/quiz")
@login_required
def quiz(course_id):
    """Shortcut used by lesson pages: opens the course's final exam."""
    final = query("SELECT id FROM assessments WHERE course_id = ? AND kind = 'final'", (course_id,), one=True)
    if not final:
        return redirect(url_for("course_detail", course_id=course_id))
    return redirect(url_for("take_assessment", assessment_id=final["id"]))


@app.route("/assessments/<int:assessment_id>", methods=["GET", "POST"])
@login_required
def take_assessment(assessment_id):
    me = current_user()
    assessment = query("SELECT * FROM assessments WHERE id = ?", (assessment_id,), one=True)
    if not assessment:
        abort(404)
    course = query("SELECT * FROM courses WHERE id = ?", (assessment["course_id"],), one=True)
    if not query("SELECT 1 FROM enrollments WHERE user_id = ? AND course_id = ?", (me["id"], course["id"]), one=True):
        flash("Enroll in the course first.", "warning")
        return redirect(url_for("course_detail", course_id=course["id"]))
    if assessment["kind"] == "final":
        total = query("SELECT COUNT(*) n FROM lessons WHERE course_id = ?", (course["id"],), one=True)["n"]
        done = query("""SELECT COUNT(*) n FROM lesson_progress lp JOIN lessons l ON l.id = lp.lesson_id
                        WHERE l.course_id = ? AND lp.user_id = ?""", (course["id"], me["id"]), one=True)["n"]
        if done < total:
            flash("Finish all lessons before taking the final exam.", "warning")
            return redirect(url_for("course_detail", course_id=course["id"]))
    questions = query("SELECT * FROM questions WHERE assessment_id = ? ORDER BY id", (assessment_id,))
    total_marks = sum(q["marks"] for q in questions)

    if request.method == "GET":
        history = query("""SELECT * FROM quiz_attempts WHERE assessment_id = ? AND user_id = ?
                           ORDER BY id DESC LIMIT 5""", (assessment_id, me["id"]))
        return render_template("quiz.html", course=course, assessment=assessment, questions=questions,
                               total_marks=total_marks, history=history)

    # ---- grade the attempt: each correct answer earns that question's marks
    marks = 0
    correct = 0
    review = []
    for q in questions:
        given = request.form.get(f"q{q['id']}")
        ok = given == q["answer"]
        if ok:
            marks += q["marks"]
            correct += 1
        review.append({"q": q, "given": given, "ok": ok})
    score = round(100 * marks / total_marks) if total_marks else 100
    passed = score >= assessment["pass_mark"]
    execute("""INSERT INTO quiz_attempts (user_id, assessment_id, course_id, marks, total_marks, score, passed, attempted_on)
               VALUES (?,?,?,?,?,?,?,?)""",
            (me["id"], assessment_id, course["id"], marks, total_marks, score, int(passed), today()))

    certificate = None
    if passed and assessment["kind"] == "final":
        execute("UPDATE enrollments SET completed_on = COALESCE(completed_on, ?) WHERE user_id = ? AND course_id = ?",
                (today(), me["id"], course["id"]))
        if course["has_certificate"]:
            cert_no = f"NXA-{date.today().year}-{me['id']:03d}{course['id']:02d}"
            execute("INSERT OR IGNORE INTO certificates (cert_no, user_id, course_id, issued_on) VALUES (?,?,?,?)",
                    (cert_no, me["id"], course["id"], today()))
            certificate = query("SELECT * FROM certificates WHERE user_id = ? AND course_id = ?",
                                (me["id"], course["id"]), one=True)
    best = query("SELECT MAX(marks) m FROM quiz_attempts WHERE assessment_id = ? AND user_id = ?",
                 (assessment_id, me["id"]), one=True)["m"]
    return render_template("quiz_result.html", course=course, assessment=assessment, score=score, passed=passed,
                           marks=marks, total_marks=total_marks, correct=correct, total=len(questions),
                           review=review, certificate=certificate, best=best)


@app.route("/my-marks")
@login_required
def my_marks():
    me = current_user()
    courses = query("""SELECT c.id, c.title, c.cover, c.category FROM enrollments e JOIN courses c ON c.id = e.course_id
                       WHERE e.user_id = ? ORDER BY c.title""", (me["id"],))
    report = [{"course": c, "assessments": get_assessments(c["id"], me["id"])} for c in courses]
    attempts = query("""SELECT qa.*, a.title AS assessment, a.kind, c.title AS course FROM quiz_attempts qa
                        JOIN assessments a ON a.id = qa.assessment_id JOIN courses c ON c.id = qa.course_id
                        WHERE qa.user_id = ? ORDER BY qa.attempted_on DESC, qa.id DESC""", (me["id"],))
    graded = [a for a in attempts if a["kind"] != "mock"]
    summary = {
        "attempts": len(attempts),
        "avg": round(sum(a["score"] for a in graded) / len(graded)) if graded else 0,
        "passed": sum(1 for a in graded if a["passed"]),
        "marks": sum(r["best_marks"] or 0 for item in report for r in item["assessments"] if r["kind"] != "mock"),
        "out_of": sum(r["total_marks"] for item in report for r in item["assessments"] if r["kind"] != "mock" and r["attempts"]),
    }
    return render_template("my_marks.html", report=report, attempts=attempts, summary=summary)


@app.route("/certificates")
@login_required
def my_certificates():
    certs = query("""SELECT ce.*, c.title, c.category, c.cover FROM certificates ce
                     JOIN courses c ON c.id = ce.course_id WHERE ce.user_id = ? ORDER BY ce.issued_on DESC""",
                  (current_user()["id"],))
    return render_template("certificates.html", certs=certs)


@app.route("/certificate/<cert_no>")
@login_required
def certificate(cert_no):
    cert = query("""SELECT ce.*, c.title, c.category, u.name, i.name AS instructor, i.designation AS instructor_title
                    FROM certificates ce JOIN courses c ON c.id = ce.course_id
                    JOIN users u ON u.id = ce.user_id JOIN users i ON i.id = c.instructor_id
                    WHERE ce.cert_no = ?""", (cert_no,), one=True)
    if not cert:
        abort(404)
    signer = query("SELECT name, designation FROM users WHERE role = 'admin' ORDER BY id LIMIT 1", one=True)
    return render_template("certificate.html", cert=cert, signer=signer)


@app.route("/leaderboard")
@login_required
def leaderboard():
    rows = query("""SELECT u.id, u.name, u.department, u.designation,
                       (SELECT COUNT(*) FROM enrollments e WHERE e.user_id = u.id AND e.completed_on IS NOT NULL) AS completed,
                       (SELECT COUNT(*) FROM certificates ce WHERE ce.user_id = u.id) AS certs,
                       (SELECT COALESCE(SUM(l.minutes),0) FROM lesson_progress lp JOIN lessons l ON l.id = lp.lesson_id
                         WHERE lp.user_id = u.id) AS minutes,
                       (SELECT ROUND(AVG(qa.score)) FROM quiz_attempts qa JOIN assessments a ON a.id = qa.assessment_id
                         WHERE qa.user_id = u.id AND a.kind != 'mock') AS avg_score
                    FROM users u ORDER BY completed DESC, avg_score DESC, minutes DESC LIMIT 15""")
    return render_template("leaderboard.html", rows=rows)


# ------------------------------------------------------------------ admin / manager pages

@app.route("/admin")
@roles_required("admin", "manager")
def admin_dashboard():
    scope, args = visible_users_sql()
    all_rows = get_enrollments(scope, args)
    people = query(f"SELECT COUNT(*) n FROM users u WHERE {scope}", args, one=True)["n"]
    completed = [r for r in all_rows if r["status"] == "Completed"]
    mandatory = [r for r in all_rows if r["is_mandatory"]]
    kpis = {
        "people": people,
        "avg_score": query(f"""SELECT ROUND(AVG(qa.score)) s FROM quiz_attempts qa JOIN assessments a ON a.id = qa.assessment_id
                               JOIN users u ON u.id = qa.user_id WHERE a.kind != 'mock' AND {scope}""", args, one=True)["s"] or 0,
        "completion": round(100 * len(completed) / len(all_rows)) if all_rows else 0,
        "compliance": round(100 * sum(r["status"] == "Completed" for r in mandatory) / len(mandatory)) if mandatory else 0,
        "overdue": sum(r["status"] == "Overdue" for r in all_rows),
        "certificates": query(f"""SELECT COUNT(*) n FROM certificates ce JOIN users u ON u.id = ce.user_id
                                  WHERE {scope}""", args, one=True)["n"],
    }
    # chart 1: completion % per course
    by_course = {}
    for r in all_rows:
        c = by_course.setdefault(r["title"], {"total": 0, "done": 0})
        c["total"] += 1
        c["done"] += r["status"] == "Completed"
    course_chart = {"labels": list(by_course), "values": [round(100 * v["done"] / v["total"]) for v in by_course.values()]}
    # chart 2: status split
    statuses = ["Completed", "In progress", "Not started", "Overdue"]
    status_chart = {"labels": statuses, "values": [sum(r["status"] == s for r in all_rows) for s in statuses]}
    # chart 3: completions per week for the last 8 weeks
    weeks, values = [], []
    for w in range(7, -1, -1):
        start = date.today() - timedelta(days=7 * w + 6)
        end = date.today() - timedelta(days=7 * w)
        weeks.append(start.strftime("%d %b"))
        values.append(sum(1 for r in completed if start.isoformat() <= r["completed_on"] <= end.isoformat()))
    trend_chart = {"labels": weeks, "values": values}
    # department table
    depts = {}
    for r in all_rows:
        d = depts.setdefault(r["department"], {"total": 0, "done": 0, "overdue": 0})
        d["total"] += 1
        d["done"] += r["status"] == "Completed"
        d["overdue"] += r["status"] == "Overdue"
    overdue = [r for r in all_rows if r["status"] == "Overdue"][:8]
    return render_template("admin/dashboard.html", kpis=kpis, course_chart=course_chart, status_chart=status_chart,
                           trend_chart=trend_chart, depts=depts, overdue=overdue)


@app.route("/admin/compliance")
@roles_required("admin", "manager")
def compliance():
    scope, args = visible_users_sql()
    mandatory = query("SELECT id, title FROM courses WHERE is_mandatory = 1 ORDER BY id")
    users = query(f"SELECT * FROM users u WHERE {scope} AND u.role != 'admin' ORDER BY u.department, u.name", args)
    rows = get_enrollments(scope + " AND c.is_mandatory = 1", args)
    cell = {(r["user_id"], r["course_id"]): r for r in rows}
    only = request.args.get("filter", "")
    if only == "overdue":
        users = [u for u in users if any(cell.get((u["id"], c["id"]), {}).get("status") == "Overdue" for c in mandatory)]
    return render_template("admin/compliance.html", mandatory=mandatory, users=users, cell=cell, only=only)


@app.route("/admin/compliance.csv")
@roles_required("admin", "manager")
def compliance_csv():
    scope, args = visible_users_sql()
    rows = get_enrollments(scope + " AND c.is_mandatory = 1", args)
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["Employee", "Department", "Course", "Status", "Progress %", "Due date", "Completed on"])
    for r in rows:
        writer.writerow([r["user_name"], r["department"], r["title"], r["status"], r["percent"],
                         r["due_date"] or "", r["completed_on"] or ""])
    return Response(out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=compliance_report.csv"})


@app.route("/admin/learners")
@roles_required("admin", "manager")
def learners():
    scope, args = visible_users_sql()
    users = query(f"SELECT * FROM users u WHERE {scope} ORDER BY u.name", args)
    rows = get_enrollments(scope, args)
    summary = {}
    for u in users:
        mine = [r for r in rows if r["user_id"] == u["id"]]
        summary[u["id"]] = {
            "assigned": len(mine),
            "completed": sum(r["status"] == "Completed" for r in mine),
            "overdue": sum(r["status"] == "Overdue" for r in mine),
            "percent": round(sum(r["percent"] for r in mine) / len(mine)) if mine else 0,
        }
    return render_template("admin/learners.html", users=users, summary=summary)


@app.route("/admin/learners/<int:user_id>")
@roles_required("admin", "manager")
def learner_detail(user_id):
    person = query("SELECT * FROM users WHERE id = ?", (user_id,), one=True)
    if not person:
        abort(404)
    me = current_user()
    if me["role"] == "manager" and person["department"] != me["department"]:
        abort(403)
    rows = get_enrollments("e.user_id = ?", (user_id,))
    attempts = query("""SELECT qa.*, c.title, a.title AS assessment, a.kind FROM quiz_attempts qa
                        JOIN courses c ON c.id = qa.course_id JOIN assessments a ON a.id = qa.assessment_id
                        WHERE qa.user_id = ? ORDER BY qa.attempted_on DESC, qa.id DESC""", (user_id,))
    return render_template("admin/learner_detail.html", person=person, rows=rows, attempts=attempts)


def gradebook_data(course_id):
    """Best marks of every visible learner in every assessment of one course."""
    scope, args = visible_users_sql()
    assessments = query("""SELECT a.*, (SELECT COALESCE(SUM(marks),0) FROM questions WHERE assessment_id = a.id) AS total_marks
                           FROM assessments a WHERE a.course_id = ? ORDER BY a.position""", (course_id,))
    learners = query(f"""SELECT u.* FROM users u JOIN enrollments e ON e.user_id = u.id
                         WHERE e.course_id = ? AND {scope} ORDER BY u.name""", (course_id, *args))
    best = {}
    for r in query("""SELECT user_id, assessment_id, MAX(marks) AS marks, MAX(score) AS score, COUNT(*) AS tries,
                             MAX(passed) AS passed FROM quiz_attempts WHERE course_id = ?
                      GROUP BY user_id, assessment_id""", (course_id,)):
        best[(r["user_id"], r["assessment_id"])] = r
    averages = {}
    for a in assessments:
        scores = [best[(u["id"], a["id"])]["score"] for u in learners if (u["id"], a["id"]) in best]
        averages[a["id"]] = round(sum(scores) / len(scores)) if scores else None
    return assessments, learners, best, averages


@app.route("/admin/marks")
@roles_required("admin", "manager")
def gradebook():
    courses = query("SELECT id, title FROM courses ORDER BY title")
    course_id = request.args.get("course", type=int) or (courses[0]["id"] if courses else None)
    course = query("SELECT * FROM courses WHERE id = ?", (course_id,), one=True)
    assessments, learners, best, averages = gradebook_data(course_id) if course else ([], [], {}, {})
    return render_template("admin/gradebook.html", courses=courses, course=course, assessments=assessments,
                           learners=learners, best=best, averages=averages)


@app.route("/admin/marks.csv")
@roles_required("admin", "manager")
def gradebook_csv():
    course_id = request.args.get("course", type=int)
    course = query("SELECT title FROM courses WHERE id = ?", (course_id,), one=True)
    if not course:
        abort(404)
    assessments, learners, best, _ = gradebook_data(course_id)
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["Employee", "Department"] + [f"{a['title']} (/{a['total_marks']})" for a in assessments])
    for u in learners:
        row = [u["name"], u["department"]]
        for a in assessments:
            b = best.get((u["id"], a["id"]))
            row.append(b["marks"] if b else "")
        writer.writerow(row)
    name = course["title"].lower().replace(" ", "_").replace(":", "")
    return Response(out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": f"attachment; filename=marks_{name}.csv"})


@app.route("/admin/courses")
@roles_required("admin", "manager")
def admin_courses():
    rows = query("""SELECT c.*, u.name AS instructor,
                       (SELECT COUNT(*) FROM lessons WHERE course_id = c.id) AS lesson_count,
                       (SELECT COUNT(*) FROM questions q JOIN assessments a ON a.id = q.assessment_id WHERE a.course_id = c.id) AS question_count,
                       (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id) AS learners,
                       (SELECT COUNT(*) FROM enrollments WHERE course_id = c.id AND completed_on IS NOT NULL) AS completed
                    FROM courses c JOIN users u ON u.id = c.instructor_id ORDER BY c.title""")
    departments = [r["department"] for r in query("SELECT DISTINCT department FROM users ORDER BY department")]
    return render_template("admin/courses.html", courses=rows, departments=departments)


@app.route("/admin/courses/new", methods=["GET", "POST"])
@app.route("/admin/courses/<int:course_id>/edit", methods=["GET", "POST"])
@roles_required("admin")
def course_form(course_id=None):
    course = query("SELECT * FROM courses WHERE id = ?", (course_id,), one=True) if course_id else None
    if request.method == "POST":
        f = request.form
        data = (f["title"], f["category"], f["level"], f["short_intro"], f["description"],
                f.get("cover") or "course-induction.jpg", int(f["instructor_id"]),
                1 if f.get("is_mandatory") else 0, 1 if f.get("has_certificate") else 0)
        if course:
            execute("""UPDATE courses SET title=?, category=?, level=?, short_intro=?, description=?, cover=?,
                       instructor_id=?, is_mandatory=?, has_certificate=? WHERE id=?""", data + (course_id,))
            flash("Course updated.", "success")
        else:
            course_id = execute("""INSERT INTO courses (title, category, level, short_intro, description, cover,
                                   instructor_id, is_mandatory, has_certificate, created_on)
                                   VALUES (?,?,?,?,?,?,?,?,?,?)""", data + (today(),))
            # every new course starts with an empty mock quiz, unit test and final exam
            for pos, (title, kind, pass_mark, minutes) in enumerate(
                    [("Mock Quiz", "mock", 50, None), ("Unit Test", "test", 60, 10), ("Final Exam", "final", 70, 15)], 1):
                execute("INSERT INTO assessments (course_id, title, kind, pass_mark, time_limit, position) VALUES (?,?,?,?,?,?)",
                        (course_id, title, kind, pass_mark, minutes, pos))
            flash("Course created. Now add lessons and questions.", "success")
        return redirect(url_for("course_content", course_id=course_id))
    instructors = query("SELECT id, name FROM users WHERE role IN ('admin','manager') ORDER BY name")
    covers = [r["cover"] for r in query("SELECT DISTINCT cover FROM courses ORDER BY cover")]
    return render_template("admin/course_form.html", course=course, instructors=instructors, covers=covers)


@app.route("/admin/courses/<int:course_id>/content", methods=["GET", "POST"])
@roles_required("admin")
def course_content(course_id):
    course = query("SELECT * FROM courses WHERE id = ?", (course_id,), one=True)
    if not course:
        abort(404)
    if request.method == "POST":
        f = request.form
        if f["kind"] == "lesson":
            pos = query("SELECT COALESCE(MAX(position),0)+1 p FROM lessons WHERE course_id = ?", (course_id,), one=True)["p"]
            paragraphs = "".join(f"<p>{p.strip()}</p>" for p in f["content"].split("\n") if p.strip())
            execute("INSERT INTO lessons (course_id, position, module, title, content, minutes) VALUES (?,?,?,?,?,?)",
                    (course_id, pos, f["module"], f["title"], paragraphs, int(f.get("minutes") or 5)))
            flash("Lesson added.", "success")
        elif f["kind"] == "question":
            execute("""INSERT INTO questions (assessment_id, question, option_a, option_b, option_c, option_d, answer, marks)
                       VALUES (?,?,?,?,?,?,?,?)""",
                    (int(f["assessment_id"]), f["question"], f["option_a"], f["option_b"], f["option_c"] or None,
                     f["option_d"] or None, f["answer"], int(f.get("marks") or 1)))
            flash("Question added.", "success")
        elif f["kind"] == "settings":
            execute("UPDATE assessments SET pass_mark = ?, time_limit = ? WHERE id = ? AND course_id = ?",
                    (int(f["pass_mark"]), int(f["time_limit"]) if f.get("time_limit") else None,
                     int(f["assessment_id"]), course_id))
            flash("Assessment settings saved.", "success")
        return redirect(url_for("course_content", course_id=course_id))
    lessons = query("SELECT * FROM lessons WHERE course_id = ? ORDER BY position", (course_id,))
    assessments = query("""SELECT a.*, (SELECT COALESCE(SUM(marks),0) FROM questions WHERE assessment_id = a.id) AS total_marks
                           FROM assessments a WHERE a.course_id = ? ORDER BY a.position""", (course_id,))
    questions = {a["id"]: query("SELECT * FROM questions WHERE assessment_id = ? ORDER BY id", (a["id"],)) for a in assessments}
    return render_template("admin/course_content.html", course=course, lessons=lessons,
                           assessments=assessments, questions=questions)


@app.route("/admin/lessons/<int:lesson_id>/delete", methods=["POST"])
@roles_required("admin")
def delete_lesson(lesson_id):
    lesson = query("SELECT course_id FROM lessons WHERE id = ?", (lesson_id,), one=True)
    execute("DELETE FROM lessons WHERE id = ?", (lesson_id,))
    flash("Lesson deleted.", "info")
    return redirect(url_for("course_content", course_id=lesson["course_id"]))


@app.route("/admin/questions/<int:question_id>/delete", methods=["POST"])
@roles_required("admin")
def delete_question(question_id):
    q = query("""SELECT a.course_id FROM questions q JOIN assessments a ON a.id = q.assessment_id
                 WHERE q.id = ?""", (question_id,), one=True)
    execute("DELETE FROM questions WHERE id = ?", (question_id,))
    flash("Question deleted.", "info")
    return redirect(url_for("course_content", course_id=q["course_id"]))


@app.route("/admin/courses/<int:course_id>/delete", methods=["POST"])
@roles_required("admin")
def delete_course(course_id):
    execute("DELETE FROM courses WHERE id = ?", (course_id,))
    flash("Course deleted.", "info")
    return redirect(url_for("admin_courses"))


@app.route("/admin/assign", methods=["POST"])
@roles_required("admin", "manager")
def assign_course():
    """Assign a course to every employee in a department (or everyone) with a due date."""
    f = request.form
    course_id = int(f["course_id"])
    due = (date.today() + timedelta(days=int(f.get("due_days") or 30))).isoformat()
    me = current_user()
    department = f.get("department", "all")
    if me["role"] == "manager":
        department = me["department"]            # managers can only assign to their own team
    if department == "all":
        users = query("SELECT id FROM users WHERE role != 'admin'")
    else:
        users = query("SELECT id FROM users WHERE department = ?", (department,))
    added = 0
    for u in users:
        cur = get_db().execute("INSERT OR IGNORE INTO enrollments (user_id, course_id, enrolled_on, due_date) VALUES (?,?,?,?)",
                               (u["id"], course_id, today(), due))
        added += cur.rowcount
    get_db().commit()
    flash(f"Course assigned to {added} new learner(s), due {nice_date(due)}.", "success")
    return redirect(url_for("admin_courses"))


@app.route("/admin/announcements", methods=["POST"])
@roles_required("admin")
def add_announcement():
    execute("INSERT INTO announcements (title, body, created_on) VALUES (?,?,?)",
            (request.form["title"], request.form["body"], today()))
    flash("Announcement posted.", "success")
    return redirect(url_for("admin_dashboard"))


def error_page(code, message):
    if not current_user():                     # logged-out visitors get a plain page
        return f"<h1>{code}</h1><p>{message}</p><a href='/login'>Go to login</a>", code
    return render_template("error.html", code=code, message=message), code


@app.errorhandler(403)
def forbidden(e):
    return error_page(403, "You don't have access to this page.")


@app.errorhandler(404)
def not_found(e):
    return error_page(404, "We couldn't find that page.")


if __name__ == "__main__":
    # Port 5001 because macOS uses 5000 for AirPlay
    app.run(debug=True, port=5001)
