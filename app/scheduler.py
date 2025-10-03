from apscheduler.schedulers.background import BackgroundScheduler
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta, timezone
from app.config import get_settings
from app.services.onenote_ingest import find_page_by_title, get_page_html
from app.utils.html_to_text import html_to_lines
from app.services.extraction import rule_candidates, llm_enrich
from app.services.notifications import send_email, send_teams
from app.db.session import SessionLocal
from app.db.models import Task
import logging

logger = logging.getLogger(__name__)
settings = get_settings()
scheduler = BackgroundScheduler(timezone=ZoneInfo(settings.tz))

def job_pull_sample():
    """Örnek: belirli bir sayfayı test için çek"""
    try:
        page = find_page_by_title("2025 03 17 Week", section_name="MES works")
        if not page: 
            logger.info("Test sayfası bulunamadı")
            return
        
        html = get_page_html(page["id"])
        lines = html_to_lines(html)
        cands = rule_candidates(lines)
        enriched = llm_enrich(cands, "\n".join(lines))
        
        # TODO: DB'ye yaz, dedup yap, bildirim kuyrukla
        logger.info(f"[INGEST] page={page['title']} tasks_found={len(enriched)}")
        
    except Exception as e:
        logger.error(f"Sayfa çekme hatası: {e}")

def job_reminders():
    """Due yaklaşan görevleri kontrol et ve bildirim gönder"""
    try:
        db = SessionLocal()
        now = datetime.now(timezone.utc)
        soon = now + timedelta(hours=24)
        
        # Yaklaşan görevler (24 saat içinde)
        due_soon = db.query(Task).filter(
            Task.status.in_(["open", "in_progress"]),
            Task.due.isnot(None),
            Task.due >= now,
            Task.due <= soon
        ).all()
        
        # Gecikmiş görevler
        overdue = db.query(Task).filter(
            Task.status.in_(["open", "in_progress"]),
            Task.due.isnot(None),
            Task.due < now
        ).all()
        
        # Bildirimler gönder
        if due_soon:
            send_teams(f"⏰ 24h içinde {len(due_soon)} görev kapanmalı.")
            logger.info(f"Yaklaşan görevler bildirimi: {len(due_soon)} görev")
        
        if overdue:
            send_teams(f"🚨 Geciken {len(overdue)} görev var.")
            logger.info(f"Gecikmiş görevler bildirimi: {len(overdue)} görev")
        
        db.close()
        
    except Exception as e:
        logger.error(f"Hatırlatma job hatası: {e}")

def start_scheduler():
    """Zamanlayıcıyı başlat"""
    scheduler.add_job(job_pull_sample, "interval", minutes=5, id="pull_onenote")
    scheduler.add_job(job_reminders, "cron", hour="*", id="reminders_hourly")
    scheduler.start()
    logger.info("Zamanlayıcı başlatıldı")

def stop_scheduler():
    """Zamanlayıcıyı durdur"""
    scheduler.shutdown()
    logger.info("Zamanlayıcı durduruldu")
