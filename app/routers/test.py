from fastapi import APIRouter, Depends
from app.db.session import SessionLocal
from app.db.repo_tasks import create_task
from app.services.notifications import send_email, send_teams
from app.services.backwrite import append_extracted_table
import uuid

router = APIRouter(prefix="/test", tags=["test"])

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally: 
        db.close()

@router.post("/create-sample-task")
def create_sample_task(db=Depends(get_db)):
    """Örnek görev oluştur"""
    sample_task = {
        "title": "Test görevi - API testi",
        "assignees": ["test@example.com"],
        "priority": "high",
        "status": "open",
        "confidence": 0.9,
        "tags": ["test", "api"],
        "source": {"page_id": "test-page", "page_title": "Test Sayfası"},
        "fingerprint": "test-fingerprint-123"
    }
    
    task = create_task(db, sample_task)
    return {"message": "Örnek görev oluşturuldu", "task_id": str(task.id)}

@router.post("/send-test-notification")
def send_test_notification():
    """Test bildirimi gönder"""
    try:
        # E-posta testi
        email_success = send_email(
            ["test@example.com"], 
            "Test Bildirimi", 
            "Bu bir test bildirimidir."
        )
        
        # Teams testi
        teams_success = send_teams("🧪 Test bildirimi - Proje Asistanı çalışıyor!")
        
        return {
            "email_sent": email_success,
            "teams_sent": teams_success,
            "message": "Test bildirimleri gönderildi"
        }
    except Exception as e:
        return {"error": str(e)}

@router.post("/test-backwrite/{page_id}")
def test_backwrite(page_id: str):
    """OneNote geri yazma testi"""
    try:
        sample_rows = [
            {
                "title": "Test Görevi 1",
                "due": "2025-01-15",
                "assignees": ["ali@example.com"],
                "status": "open",
                "task_id": str(uuid.uuid4())
            },
            {
                "title": "Test Görevi 2", 
                "due": "2025-01-20",
                "assignees": ["ayse@example.com"],
                "status": "in_progress",
                "task_id": str(uuid.uuid4())
            }
        ]
        
        success = append_extracted_table(page_id, sample_rows)
        return {
            "success": success,
            "message": f"OneNote sayfasına {len(sample_rows)} test görevi eklendi"
        }
    except Exception as e:
        return {"error": str(e)}
