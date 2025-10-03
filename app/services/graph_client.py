import msal
import requests
import time
from app.config import get_settings

settings = get_settings()

AUTHORITY = f"https://login.microsoftonline.com/{settings.azure_tenant_id}"
SCOPES = [f"https://graph.microsoft.com/{s}" for s in settings.graph_scopes.split()]

_token_cache = None

def acquire_token_device_code():
    global _token_cache
    app = msal.PublicClientApplication(settings.azure_client_id, authority=AUTHORITY)
    flow = app.initiate_device_flow(scopes=SCOPES)
    if "user_code" not in flow:
        raise RuntimeError("Device code akışı başlatılamadı")
    # Bu mesajı log'a yaz, ilk çalıştırmada terminalde gözüksün
    print(flow["message"])
    result = app.acquire_token_by_device_flow(flow)  # bloklar
    if "access_token" not in result:
        raise RuntimeError(f"Token alınamadı: {result}")
    _token_cache = result
    return result["access_token"]

def get_access_token():
    if _token_cache and _token_cache.get("expires_in", 0) > 60:
        return _token_cache["access_token"]
    return acquire_token_device_code()

def graph_get(url, params=None):
    token = get_access_token()
    r = requests.get(url, headers={"Authorization": f"Bearer {token}"}, params=params, timeout=30)
    if r.status_code == 429:
        time.sleep(int(r.headers.get("Retry-After","2")))
        return graph_get(url, params)
    r.raise_for_status()
    return r
