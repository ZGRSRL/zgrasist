import json
import requests
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()

SCHEMA_HINT = """\
Return a JSON array of tasks with fields:
- title (string, required)
- assignees (array of emails or names, optional)
- due (ISO date YYYY-MM-DD or null)
- priority (low|medium|high or null)
- tags (array of strings)
- confidence (0..1 float)
"""

def extract_tasks_llm(context_text: str, candidates: list[dict]) -> list[dict]:
    """LLM ile görevleri çıkar ve zenginleştir"""
    try:
        if settings.llm_provider == "openai":
            return _extract_with_openai(context_text, candidates)
        elif settings.llm_provider == "ollama":
            return _extract_with_ollama(context_text, candidates)
        else:
            # fallback: candidates 그대로
            logger.warning(f"Bilinmeyen LLM provider: {settings.llm_provider}")
            return candidates
    except Exception as e:
        logger.error(f"LLM görev çıkarma hatası: {e}")
        return candidates

def _extract_with_openai(context_text: str, candidates: list[dict]) -> list[dict]:
    """OpenAI ile görev çıkarma"""
    try:
        import openai
        openai.api_key = settings.openai_api_key
        
        prompt = f"{SCHEMA_HINT}\n\nContext:\n{context_text}\n\nCandidates:\n{json.dumps(candidates, ensure_ascii=False)}"
        
        resp = openai.chat.completions.create(
            model=settings.openai_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        
        payload = json.loads(resp.choices[0].message.content)
        return payload if isinstance(payload, list) else payload.get("tasks", [])
        
    except Exception as e:
        logger.error(f"OpenAI hatası: {e}")
        return candidates

def _extract_with_ollama(context_text: str, candidates: list[dict]) -> list[dict]:
    """Ollama ile görev çıkarma"""
    try:
        prompt = f"{SCHEMA_HINT}\nContext:\n{context_text}\nCandidates:\n{json.dumps(candidates, ensure_ascii=False)}\nOnly JSON."
        
        r = requests.post(
            f"{settings.ollama_base_url}/api/generate", 
            json={
                "model": settings.ollama_model, 
                "prompt": prompt
            }
        )
        r.raise_for_status()
        
        # Ollama response is streamed lines; extract last JSON block:
        text = r.text.splitlines()[-1]
        try:
            return json.loads(text)
        except Exception:
            logger.warning("Ollama'dan geçersiz JSON döndü")
            return candidates
            
    except Exception as e:
        logger.error(f"Ollama hatası: {e}")
        return candidates
