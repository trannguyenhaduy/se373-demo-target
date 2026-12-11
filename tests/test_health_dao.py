from app.db.health_dao import check_pg_ready

def test_health_callable() -> None:
    assert callable(check_pg_ready)
