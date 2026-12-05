# Витягує з feed.xml пости подкасту без аудіо в text3/post_<n>.txt (05.12). Запуск: py -3 text_posts.py
import html, re, xml.etree.ElementTree as ET  # стандартні модулі
from pathlib import Path  # шляхи
HERE = Path(__file__).parent; NS = {"content": "http://purl.org/rss/1.0/modules/content/"}  # простір імен RSS
items = ET.parse(HERE / "feed.xml").getroot().findall(".//item")  # усі пости
n = 0
for it in items:  # кожен пост
    if any((e.get("type") or "").startswith("audio") for e in it.findall("enclosure")): continue  # аудіо вже є
    n += 1; body = it.findtext("content:encoded", default="", namespaces=NS) or it.findtext("description", default="")
    text = re.sub(r"\n\s*\n+", "\n\n", html.unescape(re.sub(r"<[^>]+>", "\n", body))).strip()  # текст
    (HERE / "text3" / f"post_{n}.txt").write_text(f"# {it.findtext('title')} | {it.findtext('pubDate')} | {it.findtext('link')}\n\n{text}", encoding="utf-8")
    print(n, it.findtext("pubDate")[:16], it.findtext("title"), len(text))
