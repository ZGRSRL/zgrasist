from fastapi import APIRouter
from app.scheduler import job_pull_sample

router = APIRouter(prefix="/jobs", tags=["jobs"])

@router.post("/pull-onenote-now")
def pull_now():
    """OneNote'dan manuel olarak veri çek"""
    try:
        job_pull_sample()
        return {"triggered": True, "message": "OneNote çekme işlemi başlatıldı"}
    except Exception as e:
        return {"triggered": False, "error": str(e)}
