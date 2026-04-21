import sqlite3


DB_NAME = "tasks.db"


def create_connection():
    return sqlite3.connect(DB_NAME)


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()


def add_task(conn, title, status="pending"):
    conn.execute(
        "INSERT INTO tasks (title, status) VALUES (?, ?)",
        (title, status)
    )
    conn.commit()


def list_tasks(conn):
    cursor = conn.execute("SELECT id, title, status FROM tasks")
    for row in cursor:
        print(f"{row[0]}. {row[1]} [{row[2]}]")


def main():
    conn = create_connection()

    create_table(conn)

    add_task(conn, "Learn SQLite")
    add_task(conn, "Build a project")
    add_task(conn, "Push to GitHub", "done")

    print("\nYour Tasks:\n")
    list_tasks(conn)

    conn.close()


if __name__ == "__main__":
    main()
