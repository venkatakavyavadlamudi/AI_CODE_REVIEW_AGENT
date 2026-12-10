
import sqlite3


DB_NAME = "code_review.db"


# CREATE DATABASE CONNECTION

def get_connection():

    return sqlite3.connect(DB_NAME)


# CREATE TABLES

def create_tables():

    conn = get_connection()

    cursor = conn.cursor()


    # PROJECT TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            project_title TEXT NOT NULL,

            requirements TEXT NOT NULL

        )
    """)


    # CODE REVIEW TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS code_reviews (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            project_id INTEGER,

            file_name TEXT,

            language TEXT,

            code TEXT,

            quality_score INTEGER,

            coverage_score INTEGER,

            decision TEXT,

            recommendation TEXT,

            full_report TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(project_id) REFERENCES projects(id)

        )
    """)


    conn.commit()

    conn.close()


# SAVE PROJECT REQUIREMENTS

def save_project(project_title, requirements):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO projects(project_title, requirements)
        VALUES(?, ?)
        """,
        (project_title, requirements)
    )

    project_id = cursor.lastrowid

    conn.commit()

    conn.close()

    return project_id


# GET ONE PROJECT

def get_project(project_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, project_title, requirements
        FROM projects
        WHERE id = ?
        """,
        (project_id,)
    )

    project = cursor.fetchone()

    conn.close()

    return project


# GET ALL PROJECTS

def get_all_projects():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, project_title
        FROM projects
        ORDER BY id
        """
    )

    projects = cursor.fetchall()

    conn.close()

    return projects


# SAVE CODE REVIEW REPORT

def save_review(
    project_id,
    file_name,
    language,
    code,
    result
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO code_reviews (

            project_id,
            file_name,
            language,
            code,
            quality_score,
            coverage_score,
            decision,
            recommendation,
            full_report

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,

        (
            project_id,
            file_name,
            language,
            code,

            result["code_quality"]["quality_score"],

            result["requirement_coverage"]["coverage_score"],

            result["decision"],

            result["recommendation"],

            str(result)
        )
    )

    conn.commit()

    review_id = cursor.lastrowid

    conn.close()

    return review_id
