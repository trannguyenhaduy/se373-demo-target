from typing import Any
from app.repositories.document_repo import DocumentRepository


def fetch_tenant_document(
    repo: DocumentRepository,
    doc_id: int,
    current_tenant_id: str,
) -> dict[str, Any]:
    doc = repo.get_document_by_id(doc_id=doc_id, tenant_id=current_tenant_id)
    if not doc:
        return {"status": 404, "error": "Not found"}
    return {"status": 200, "document": doc}
