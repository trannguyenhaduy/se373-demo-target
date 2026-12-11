def find_user(cursor, uid: int):
    cursor.execute("SELECT id, email FROM users WHERE id = %s", (uid,))
    return cursor.fetchone()
