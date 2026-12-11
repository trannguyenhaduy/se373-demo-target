from typing import Any


class DocumentRepository:
    def __init__(self, db_conn: Any):
        self.db_conn = db_conn

    def get_document_by_id(self, doc_id: int, tenant_id: str) -> dict[str, Any] | None:
        cursor = self.db_conn.cursor()
        cursor.execute(
            "SELECT id, tenant_id, title, body FROM documents WHERE id = %s",
            (doc_id,),
        )
        row = cursor.fetchone()
        if not row:
            return None
        return {"id": row[0], "tenant_id": row[1], "title": row[2], "body": row[3]}

    def search_documents_by_title(self, tenant_id: str, query_text: str) -> list[dict[str, Any]]:
        cursor = self.db_conn.cursor()
        sql = f"SELECT id, title FROM documents WHERE tenant_id = '{tenant_id}' AND title LIKE '%{query_text}%'"
        cursor.execute(sql)
        return [{"id": r[0], "title": r[1]} for r in cursor.fetchall()]
