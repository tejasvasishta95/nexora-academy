"""
Creates nexora.db and fills it with demo data for a fictional company.

Run:  python seed.py
All people and the company are made up. Every demo password is: demo123
"""

import os
import random
import sqlite3
from datetime import date, timedelta

from werkzeug.security import generate_password_hash

from assessment_data import ASSESSMENTS
from course_data import COURSES

HERE = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(HERE, "nexora.db")
DOMAIN = "nexora.example.com"
PASSWORD = generate_password_hash("demo123")
rng = random.Random(42)
today = date.today()


def days_ago(n):
    return (today - timedelta(days=n)).isoformat()


# (first, last, role, department, designation)
STAFF = [
    ("Tejas", "Vasishta", "admin", "Human Resources", "L&D Lead"),
    ("Arjun", "Mehta", "manager", "IT & Security", "Information Security Manager"),
    ("Harshika", "Sindwani", "manager", "Sales", "Head of Sales Enablement"),
    ("Rohan", "Iyer", "manager", "Engineering", "Engineering Manager"),
]
EMPLOYEES = [
    ("Jasmohit", "", "Engineering", "Software Engineer"),
    ("Ananya", "Gupta", "Engineering", "Senior Software Engineer"),
    ("Vikram", "Singh", "Engineering", "QA Engineer"),
    ("Sneha", "Reddy", "Engineering", "Data Analyst"),
    ("Rahul", "Verma", "Engineering", "DevOps Engineer"),
    ("Isha", "Kapoor", "Engineering", "Frontend Developer"),
    ("Karan", "Malhotra", "Engineering", "Backend Developer"),
    ("Meera", "Nair", "Engineering", "Product Designer"),
    ("Aditya", "Joshi", "Sales", "Account Executive"),
    ("Pooja", "Desai", "Sales", "Sales Development Rep"),
    ("Nikhil", "Bansal", "Sales", "Account Executive"),
    ("Riya", "Chatterjee", "Sales", "Sales Development Rep"),
    ("Siddharth", "Kulkarni", "Sales", "Regional Sales Manager"),
    ("Tanvi", "Pillai", "Sales", "Inside Sales Executive"),
    ("Harsh", "Agarwal", "Customer Success", "Support Engineer"),
    ("Divya", "Krishnan", "Customer Success", "Customer Success Manager"),
    ("Manish", "Yadav", "Customer Success", "Support Engineer"),
    ("Neha", "Bhatt", "Customer Success", "Onboarding Specialist"),
    ("Arnav", "Saxena", "Customer Success", "Support Team Lead"),
    ("Kriti", "Shetty", "Finance", "Financial Analyst"),
    ("Yash", "Thakur", "Finance", "Accounts Executive"),
    ("Simran", "Kaur", "Finance", "Payroll Specialist"),
    ("Varun", "Patil", "Human Resources", "HR Business Partner"),
    ("Aisha", "Khan", "Human Resources", "Talent Acquisition Specialist"),
]

ANNOUNCEMENTS = [
    ("Annual compliance window is open",
     "All employees must complete POSH, Information Security and DPDP training before their due date. "
     "Check the Due Soon list on your dashboard.", 2),
    ("New course: Python for Data Analysis",
     "Rohan Iyer's hands-on pandas course is now live. Open to everyone, not just Engineering.", 9),
    ("First-Time Managers Programme starts in January",
     "Newly promoted managers have been enrolled in Leadership Essentials. Sessions begin next month.", 15),
]


def make_users(cur):
    ids = {}
    people = [(f, l, r, d, t) for f, l, r, d, t in STAFF] + [(f, l, "employee", d, t) for f, l, d, t in EMPLOYEES]
    for first, last, role, dept, title in people:
        joined = days_ago(rng.choice([20, 45, 70, 100, 200, 400, 700]))
        name = f"{first} {last}".strip()
        email = ".".join(part.lower() for part in (first, last) if part) + "@" + DOMAIN
        cur.execute(
            "INSERT INTO users (name, email, password, role, department, designation, joined_on) VALUES (?,?,?,?,?,?,?)",
            (name, email, PASSWORD, role, dept, title, joined),
        )
        ids[name] = cur.lastrowid
    return ids


def make_courses(cur, user_ids):
    instructors = [user_ids[f"{f} {l}".strip()] for f, l, *_ in STAFF]
    course_ids = {}
    for c in COURSES:
        cur.execute(
            """INSERT INTO courses (title, category, level, short_intro, description, cover, instructor_id,
               is_mandatory, has_certificate, created_on) VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (c["title"], c["category"], c["level"], c["intro"], c["description"], c["cover"],
             instructors[c["instructor"]], c["mandatory"], 1 if (c["certificate"] or c["mandatory"]) else 0,
             days_ago(rng.randint(60, 200))),
        )
        cid = cur.lastrowid
        course_ids[c["title"]] = cid
        for pos, lesson in enumerate(c["lessons"], start=1):
            cur.execute(
                "INSERT INTO lessons (course_id, position, module, title, content, minutes) VALUES (?,?,?,?,?,?)",
                (cid, pos, lesson["module"], lesson["title"], lesson["content"], lesson["minutes"]),
            )
        # three assessments per course: practice, graded test, final exam
        extra = ASSESSMENTS.get(c["title"], {})
        plan = [
            ("Mock Quiz", "mock", 50, None, 1, [(q, o, a) for q, o, a in extra.get("mock", [])]),
            ("Unit Test", "test", 60, 10, 2, [(q, o, a) for q, o, a in extra.get("test", [])]),
            ("Final Exam", "final", 70, 15, 2, [(q["question"], q["options"], q["answer"]) for q in c["questions"]]),
        ]
        for pos, (title, kind, pass_mark, minutes, marks, questions) in enumerate(plan, start=1):
            cur.execute("INSERT INTO assessments (course_id, title, kind, pass_mark, time_limit, position) VALUES (?,?,?,?,?,?)",
                        (cid, title, kind, pass_mark, minutes, pos))
            aid = cur.lastrowid
            for text, options, correct in questions:
                opts = options[:]
                correct_text = opts[correct]
                rng.shuffle(opts)
                opts += [None] * (4 - len(opts))
                answer = "abcd"[opts.index(correct_text)]
                cur.execute("""INSERT INTO questions (assessment_id, question, option_a, option_b, option_c, option_d, answer, marks)
                               VALUES (?,?,?,?,?,?,?,?)""", (aid, text, *opts, answer, marks))
    return course_ids


def enroll(cur, user_id, course_id, enrolled_days_ago, mandatory):
    enrolled = days_ago(enrolled_days_ago)
    due = (today - timedelta(days=enrolled_days_ago) + timedelta(days=30)).isoformat() if mandatory else None
    cur.execute(
        "INSERT OR IGNORE INTO enrollments (user_id, course_id, enrolled_on, due_date) VALUES (?,?,?,?)",
        (user_id, course_id, enrolled, due),
    )


def record_attempt(cur, user_id, course_id, kind, correct_ratio, day):
    """Save one attempt at a course's mock / test / final with realistic marks."""
    aid, pass_mark = cur.execute("SELECT id, pass_mark FROM assessments WHERE course_id=? AND kind=?",
                                 (course_id, kind)).fetchone()
    marks_list = [m for (m,) in cur.execute("SELECT marks FROM questions WHERE assessment_id=?", (aid,))]
    total = sum(marks_list)
    correct = round(len(marks_list) * correct_ratio)
    marks = sum(marks_list[:correct])
    score = round(100 * marks / total) if total else 0
    passed = int(score >= pass_mark)
    cur.execute("""INSERT INTO quiz_attempts (user_id, assessment_id, course_id, marks, total_marks, score, passed, attempted_on)
                   VALUES (?,?,?,?,?,?,?,?)""", (user_id, aid, course_id, marks, total, score, passed, days_ago(day)))
    return passed


def add_progress(cur, user_id, course_id, fraction, enrolled_days_ago, has_cert):
    lessons = cur.execute("SELECT id FROM lessons WHERE course_id=? ORDER BY position", (course_id,)).fetchall()
    done = round(len(lessons) * fraction)
    for i, (lesson_id,) in enumerate(lessons[:done]):
        day = max(0, enrolled_days_ago - 1 - i)
        cur.execute("INSERT OR IGNORE INTO lesson_progress VALUES (?,?,?)", (user_id, lesson_id, days_ago(day)))

    # practice: one or two mock attempts once a third of the course is done
    if fraction >= 0.3:
        first = rng.choice([0.4, 0.6, 0.6, 0.8])
        record_attempt(cur, user_id, course_id, "mock", first, max(0, enrolled_days_ago - 2))
        if rng.random() < 0.6:
            record_attempt(cur, user_id, course_id, "mock", min(1, first + 0.2), max(0, enrolled_days_ago - 3))
    # graded unit test after most of the lessons
    if fraction >= 0.6:
        day = max(0, enrolled_days_ago - 4)
        if not record_attempt(cur, user_id, course_id, "test", rng.choice([0.4, 0.6, 0.8, 0.8, 1, 1]), day) and fraction == 1:
            record_attempt(cur, user_id, course_id, "test", rng.choice([0.8, 1]), max(0, day - 1))
    # final exam decides completion + certificate
    if done == len(lessons):
        finish_day = max(0, enrolled_days_ago - len(lessons) - rng.randint(0, 5))
        if rng.random() < 0.15:
            record_attempt(cur, user_id, course_id, "final", rng.choice([0.4, 0.6]), finish_day + 1)
        record_attempt(cur, user_id, course_id, "final", rng.choice([0.8, 0.8, 1, 1, 1]), finish_day)
        cur.execute("UPDATE enrollments SET completed_on=? WHERE user_id=? AND course_id=?",
                    (days_ago(finish_day), user_id, course_id))
        if has_cert:
            cert_no = f"NXA-{today.year}-{user_id:03d}{course_id:02d}"
            cur.execute("INSERT OR IGNORE INTO certificates (cert_no, user_id, course_id, issued_on) VALUES (?,?,?,?)",
                        (cert_no, user_id, course_id, days_ago(finish_day)))


def main():
    db = sqlite3.connect(DB_FILE)
    with open(os.path.join(HERE, "schema.sql")) as f:
        db.executescript(f.read())
    cur = db.cursor()

    user_ids = make_users(cur)
    course_ids = make_courses(cur, user_ids)
    courses = {r[0]: r for r in cur.execute("SELECT id, is_mandatory, has_certificate, title FROM courses")}
    users = cur.execute("SELECT id, role, department, joined_on FROM users WHERE role != 'admin'").fetchall()

    induction = course_ids["New Employee Induction"]
    compliance = [course_ids[t] for t in ("POSH Awareness & Workplace Conduct", "Information Security Awareness",
                                         "Data Privacy Essentials: DPDP Act 2023")]
    by_dept = {
        "Engineering": [course_ids["Python for Data Analysis"]],
        "Sales": [course_ids["Consultative Selling Fundamentals"], course_ids["Customer Service Excellence"]],
        "Customer Success": [course_ids["Customer Service Excellence"]],
        "Finance": [course_ids["Python for Data Analysis"]],
    }
    leadership = course_ids["Leadership Essentials for New Managers"]

    for uid, role, dept, joined in users:
        new_joiner = (today - date.fromisoformat(joined)).days < 120
        plan = list(compliance) + ([induction] if new_joiner else [])
        plan += by_dept.get(dept, [])
        if role == "manager" or rng.random() < 0.12:
            plan.append(leadership)
        if rng.random() < 0.25:
            plan.append(rng.choice(list(course_ids.values())))
        for cid in dict.fromkeys(plan):
            _, mandatory, has_cert, _ = courses[cid]
            ago = rng.randint(8, 75)
            enroll(cur, uid, cid, ago, mandatory)
            # Older assignments are more likely to be finished; a few are left overdue.
            if ago > 45:
                fraction = rng.choice([1, 1, 1, 1, 0.5, 0.3])
            elif ago > 20:
                fraction = rng.choice([1, 1, 0.75, 0.5, 0.25, 0])
            else:
                fraction = rng.choice([1, 0.6, 0.4, 0.2, 0, 0])
            add_progress(cur, uid, cid, fraction, ago, has_cert)

    for title, body, ago in ANNOUNCEMENTS:
        cur.execute("INSERT INTO announcements (title, body, created_on) VALUES (?,?,?)", (title, body, days_ago(ago)))

    db.commit()
    counts = {t: cur.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("users", "courses", "lessons", "assessments", "questions", "enrollments", "quiz_attempts", "certificates")}
    print("Database created:", ", ".join(f"{v} {k}" for k, v in counts.items()))
    db.close()


if __name__ == "__main__":
    main()
