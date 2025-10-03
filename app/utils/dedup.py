import hashlib
from rapidfuzz.distance import Levenshtein
from typing import List, Dict, Any

def make_fingerprint(title: str, due: str | None, assignees: list[str] | None, page_id: str):
    """Görev için benzersiz parmak izi oluştur"""
    norm = f"{(title or '').strip().lower()}|{(due or '').strip()}|{','.join(assignees or [])}|{page_id}"
    return hashlib.sha1(norm.encode("utf-8")).hexdigest()

def is_similar(a: str, b: str, threshold: float = 0.85) -> bool:
    """İki metin benzer mi kontrol et (Levenshtein tabanlı)"""
    a, b = (a or "").lower().strip(), (b or "").lower().strip()
    if not a or not b: 
        return False
    dist = Levenshtein.normalized_distance(a, b)  # 0=aynı, 1=farklı
    return (1 - dist) >= threshold

def find_duplicates(tasks: List[Dict[str, Any]], existing_fingerprints: set) -> tuple[List[Dict[str, Any]], set]:
    """
    Görevler arasında tekrarları bul ve yeni parmak izlerini döndür
    
    Returns:
        tuple: (yeni_görevler, yeni_parmak_izleri)
    """
    new_tasks = []
    new_fingerprints = set()
    
    for task in tasks:
        page_id = task.get('source', {}).get('page_id', '')
        fp = make_fingerprint(
            task.get('title', ''),
            task.get('due'),
            task.get('assignees'),
            page_id
        )
        
        if fp not in existing_fingerprints and fp not in new_fingerprints:
            new_tasks.append(task)
            new_fingerprints.add(fp)
    
    return new_tasks, new_fingerprints
