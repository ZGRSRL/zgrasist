from fastapi import APIRouter
from app.services.graph_client import graph_get

router = APIRouter(prefix="/integrations/graph", tags=["integrations"])

@router.get("/status")
def graph_status():
    """Basit bir ping: toplam page sayısı (ilk 1 sayfa)"""
    try:
        r = graph_get("https://graph.microsoft.com/v1.0/me/onenote/pages", params={"top": 1})
        return {"ok": True, "sample_count": len(r.json().get("value", []))}
    except Exception as e:
        return {"ok": False, "error": str(e)}
