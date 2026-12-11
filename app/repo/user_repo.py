def find_user(cursor, uid: int):
    return cursor.fetchone()
