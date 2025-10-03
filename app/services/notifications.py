import smtplib
from email.mime.text import MIMEText
import json
import requests
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

def send_email(to_addrs: list[str], subject: str, body: str):
    """E-posta gönder"""
    if not (settings.smtp_host and settings.smtp_from and to_addrs):
        logger.warning("SMTP ayarları eksik, e-posta gönderilemedi")
        return False
    
    try:
        msg = MIMEText(body, "plain", "utf-8")
        msg["Subject"] = subject
        msg["From"] = settings.smtp_from
        msg["To"] = ", ".join(to_addrs)
        
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port or 25) as s:
            if settings.smtp_user and settings.smtp_pass:
                s.starttls()
                s.login(settings.smtp_user, settings.smtp_pass)
            s.sendmail(settings.smtp_from, to_addrs, msg.as_string())
        
        logger.info(f"E-posta gönderildi: {to_addrs}")
        return True
        
    except Exception as e:
        logger.error(f"E-posta gönderme hatası: {e}")
        return False

def send_teams(text: str):
    """Teams webhook bildirimi gönder"""
    if not settings.teams_webhook_url:
        logger.warning("Teams webhook URL eksik")
        return False
    
    try:
        payload = {"text": text}
        r = requests.post(
            settings.teams_webhook_url, 
            data=json.dumps(payload), 
            headers={"Content-Type": "application/json"}
        )
        
        if r.ok:
            logger.info("Teams mesajı gönderildi")
            return True
        else:
            logger.error(f"Teams webhook hatası: {r.status_code}")
            return False
            
    except Exception as e:
        logger.error(f"Teams mesaj gönderme hatası: {e}")
        return False
