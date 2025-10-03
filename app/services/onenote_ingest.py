from app.services.graph_client import graph_get

def find_page_by_title(title: str, section_name: str | None = None):
    r = graph_get("https://graph.microsoft.com/v1.0/me/onenote/pages",
                  params={"search": title, "$expand": "parentSection"})
    for p in r.json().get("value", []):
        if section_name:
            if (p.get("parentSection", {}).get("displayName","").strip().lower()
                != section_name.strip().lower()):
                continue
        return p
    return None

def get_page_html(page_id: str) -> str:
    r = graph_get(f"https://graph.microsoft.com/v1.0/me/onenote/pages/{page_id}/content")
    return r.text
