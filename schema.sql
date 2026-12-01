-- Nexora Academy database (SQLite)

DROP TABLE IF EXISTS certificates;
DROP TABLE IF EXISTS quiz_attempts;
DROP TABLE IF EXISTS lesson_progress;
DROP TABLE IF EXISTS enrollments;
DROP TABLE IF EXISTS questions;
DROP TABLE IF EXISTS assessments;
DROP TABLE IF EXISTS lessons;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS announcements;
DROP TABLE IF EXISTS users;

-- Everyone who logs in: admin (L&D team), manager, or employee
CREATE TABLE users (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    email       TEXT NOT NULL UNIQUE,
    password    TEXT NOT NULL,              -- hashed, never plain text
    role        TEXT NOT NULL DEFAULT 'employee',
    department  TEXT NOT NULL,
    designation TEXT,
    joined_on   TEXT
);

CREATE TABLE courses (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    title         TEXT NOT NULL,
    category      TEXT NOT NULL,
    level         TEXT DEFAULT 'Beginner',
    short_intro   TEXT,
    description   TEXT,
    cover         TEXT,                     -- image file in static/img/courses
    instructor_id INTEGER REFERENCES users(id),
    is_mandatory  INTEGER DEFAULT 0,        -- compliance course?
    has_certificate INTEGER DEFAULT 1,
    created_on    TEXT
);

CREATE TABLE lessons (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    position  INTEGER NOT NULL,
    module    TEXT,                         -- section heading, e.g. "Week 1"
    title     TEXT NOT NULL,
    content   TEXT,                         -- HTML
    minutes   INTEGER DEFAULT 5
);

-- Each course has a Mock Quiz (practice), a Unit Test (graded) and a Final Exam
CREATE TABLE assessments (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id  INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    title      TEXT NOT NULL,
    kind       TEXT NOT NULL,               -- 'mock', 'test' or 'final'
    pass_mark  INTEGER DEFAULT 60,          -- % needed to pass
    time_limit INTEGER,                     -- minutes, NULL = no timer
    position   INTEGER DEFAULT 1
);

CREATE TABLE questions (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    assessment_id INTEGER NOT NULL REFERENCES assessments(id) ON DELETE CASCADE,
    question      TEXT NOT NULL,
    option_a      TEXT, option_b TEXT, option_c TEXT, option_d TEXT,
    answer        TEXT NOT NULL,            -- 'a', 'b', 'c' or 'd'
    marks         INTEGER DEFAULT 1         -- marks for a correct answer
);

-- A course assigned to (or joined by) an employee
CREATE TABLE enrollments (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    course_id    INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    enrolled_on  TEXT NOT NULL,
    due_date     TEXT,                      -- only for assigned/mandatory courses
    completed_on TEXT,
    UNIQUE (user_id, course_id)
);

CREATE TABLE lesson_progress (
    user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    lesson_id    INTEGER NOT NULL REFERENCES lessons(id) ON DELETE CASCADE,
    completed_on TEXT NOT NULL,
    PRIMARY KEY (user_id, lesson_id)
);

CREATE TABLE quiz_attempts (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id       INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    assessment_id INTEGER NOT NULL REFERENCES assessments(id) ON DELETE CASCADE,
    course_id     INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    marks         INTEGER NOT NULL,         -- marks obtained
    total_marks   INTEGER NOT NULL,         -- maximum marks
    score         INTEGER NOT NULL,         -- percentage
    passed        INTEGER NOT NULL,
    attempted_on  TEXT NOT NULL
);

CREATE TABLE certificates (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    cert_no   TEXT NOT NULL UNIQUE,
    user_id   INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
    issued_on TEXT NOT NULL,
    UNIQUE (user_id, course_id)
);

CREATE TABLE announcements (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT NOT NULL,
    body       TEXT,
    created_on TEXT NOT NULL
);
