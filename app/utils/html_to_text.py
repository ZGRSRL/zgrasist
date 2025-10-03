from bs4 import BeautifulSoup

def html_to_lines(html: str) -> list[str]:
    soup = BeautifulSoup(html, "lxml")
    lines = []
    for el in soup.select("p, li, table td"):
        t = el.get_text(" ", strip=True)
        if t:
            lines.append(t)
    return lines
