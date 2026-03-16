import sqlite3

DB_NAME = "jobs.db"


def create_db():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_title TEXT,
        company TEXT,
        location TEXT,
        salary TEXT,
        experience TEXT,
        freshness TEXT,
        recruiter_name TEXT,
        recruiter_profile TEXT,
        recruiter_post TEXT,
        apply_link TEXT,
        email TEXT,
        remote TEXT,
        job_description TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_job(job):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO jobs (
        job_title, company, location, salary, experience,
        freshness, recruiter_name, recruiter_profile,
        recruiter_post, apply_link, email, remote, job_description
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        job.get("job_title"),
        job.get("company"),
        job.get("location"),
        job.get("salary"),
        job.get("experience"),
        job.get("freshness"),
        job.get("recruiter_name"),
        job.get("recruiter_profile"),
        job.get("recruiter_post"),
        job.get("apply_link"),
        job.get("email"),
        job.get("remote"),
        job.get("job_description")
    ))

    conn.commit()
    conn.close()


def job_exists(job_title, company):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT 1 FROM jobs WHERE job_title=? AND company=?",
        (job_title, company)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None