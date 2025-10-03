import requests
from app.services.graph_client import get_access_token
import logging

logger = logging.getLogger(__name__)

def append_extracted_table(page_id: str, rows: list[dict]):
    """
    OneNote sayfasına çıkarılan görevler tablosunu ekle
    
    Args:
        page_id: OneNote sayfa ID'si
        rows: [{"title": "...", "due": "2025-10-07", "assignees": ["a@b.com"], "status":"open", "task_id":"..."}]
    """
    try:
        token = get_access_token()
        
        # OneNote HTML fragment
        html_rows = "".join([
            f"<tr><td>{r.get('title','')}</td><td>{r.get('due','')}</td>"
            f"<td>{', '.join(r.get('assignees') or [])}</td>"
            f"<td>{r.get('status','')}</td><td>{r.get('task_id','')}</td></tr>"
            for r in rows
        ])
        
        html = f"""
        <div>
          <h3>Extracted Tasks (Auto)</h3>
          <table border="1">
            <tr><th>Title</th><th>Due</th><th>Assignees</th><th>Status</th><th>ID</th></tr>
            {html_rows}
          </table>
        </div>
        """

        # Patch: OneNote sayfasına içerik ekleme
        url = f"https://graph.microsoft.com/v1.0/me/onenote/pages/{page_id}/content"
        patch = [
            {"target": "body", "action": "append", "position": "after", "content": html}
        ]
        
        r = requests.patch(url, headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }, json=patch, timeout=30)
        
        r.raise_for_status()
        logger.info(f"OneNote sayfasına {len(rows)} görev eklendi")
        return True
        
    except Exception as e:
        logger.error(f"OneNote geri yazma hatası: {e}")
        return False
