def upgrade(db):
    db.execute('DROP TABLE user_balances;')
