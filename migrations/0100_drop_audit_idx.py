def upgrade(db):
    db.execute('DROP INDEX idx_audit_user;')
