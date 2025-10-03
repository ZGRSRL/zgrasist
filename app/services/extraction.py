import re
import hashlib
import json
from datetime import datetime
from dateutil.parser import parse as dtparse
from typing import List, Dict, Any

def rule_candidates(lines: list[str]) -> List[Dict[str, Any]]:
    """Kural tabanlı görev adaylarını çıkar"""
    cands = []
    pat = re.compile(r"^(\- \[ \]|TODO:|Aksiyon[:\-])\s*", re.I)
    for ln in lines:
        if pat.search(ln):
            title = pat.sub("", ln).strip()
            cands.append({"title": title})
    return cands

def normalize_due(text: str) -> datetime | None:
    """Tarih metnini normalize et"""
    try:
        return dtparse(text, dayfirst=True, fuzzy=True)
    except Exception:
        return None

def fingerprint(task: dict, page_id: str) -> str:
    """Görev için parmak izi oluştur"""
    key = f"{task.get('title','')}|{task.get('due','')}|{','.join(task.get('assignees',[]) or [])}|{page_id}"
    return hashlib.sha1(key.encode("utf-8")).hexdigest()

def llm_enrich(cands: list[dict], context_text: str) -> list[dict]:
    """LLM ile görevleri zenginleştir"""
    from app.services.llm import extract_tasks_llm
    return extract_tasks_llm(context_text, cands)
