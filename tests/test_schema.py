import sqlite3

import pytest


def add_user(conn, login="alice", role="etudiant"):
    cur = conn.execute(
        "INSERT INTO utilisateur (nom, prenom, role, login, mot_de_passe_hash, sel) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        ("Ben", "Ali", role, login, "hash", "salt"),
    )
    return cur.lastrowid


def add_course(conn, teacher_id):
    cur = conn.execute(
        "INSERT INTO cours (titre, description, id_enseignant, fichier, date_publication) "
        "VALUES (?, ?, ?, ?, ?)",
        ("Python", "Intro", teacher_id, "c.pdf", "2026-12-02"),
    )
    return cur.lastrowid


def add_task(conn, course_id):
    cur = conn.execute(
        "INSERT INTO consigne (id_cours, titre, enonce, date_limite) VALUES (?, ?, ?, ?)",
        (course_id, "TP1", "Do it", "2026-12-20T23:59:00"),
    )
    return cur.lastrowid


def add_submission(conn, course_id, student_id, task_id, note=None):
    return conn.execute(
        "INSERT INTO devoir (id_cours, id_etudiant, id_consigne, fichier, note, date_depot) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (course_id, student_id, task_id, "d.pdf", note, "2026-12-03T10:00:00"),
    ).lastrowid


def test_all_tables_exist(conn):
    rows = conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall()
    names = {r["name"] for r in rows}
    assert {"utilisateur", "cours", "inscription", "consigne",
            "devoir", "notification", "message"} <= names


def test_duplicate_login_rejected(conn):
    add_user(conn, "alice")
    with pytest.raises(sqlite3.IntegrityError):
        add_user(conn, "alice")


def test_invalid_role_rejected(conn):
    with pytest.raises(sqlite3.IntegrityError):
        add_user(conn, "bob", role="admin")


def test_foreign_keys_are_enforced(conn):
    with pytest.raises(sqlite3.IntegrityError):
        add_course(conn, teacher_id=999)  # no such user


@pytest.mark.parametrize("bad_note", [-1, 25])
def test_note_out_of_range_rejected(conn, bad_note):
    teacher = add_user(conn, "prof", "enseignant")
    student = add_user(conn, "stud")
    course = add_course(conn, teacher)
    task = add_task(conn, course)
    with pytest.raises(sqlite3.IntegrityError):
        add_submission(conn, course, student, task, note=bad_note)


def test_deleting_course_cascades(conn):
    teacher = add_user(conn, "prof", "enseignant")
    student = add_user(conn, "stud")
    course = add_course(conn, teacher)
    task = add_task(conn, course)
    add_submission(conn, course, student, task)

    conn.execute("DELETE FROM cours WHERE id_cours = ?", (course,))

    assert conn.execute("SELECT COUNT(*) FROM consigne").fetchone()[0] == 0
    assert conn.execute("SELECT COUNT(*) FROM devoir").fetchone()[0] == 0