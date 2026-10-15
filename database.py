import sqlite3
import os

DB_FOLDER = "database"
DB_PATH = os.path.join(DB_FOLDER, "resume_analyzer.db")


def get_connection():
    os.makedirs(DB_FOLDER, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_name TEXT,
            email TEXT,
            ats_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
def save_analysis(candidate_name, email, ats_score,
                  matched_skills, missing_skills):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO analysis_history
        (candidate_name, email, ats_score,
         matched_skills, missing_skills)
        VALUES (?, ?, ?, ?, ?)
    """, (
        candidate_name,
        email,
        ats_score,
        ", ".join(matched_skills),
        ", ".join(missing_skills)
    ))


    conn.commit()
    conn.close()
def get_analysis_history():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, candidate_name, email, ats_score, created_at
        FROM analysis_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()

    return records
if __name__ == "__main__":
    create_table()
    print("Database and table created successfully.")