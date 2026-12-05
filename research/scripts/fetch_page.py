# Скачує веб-сторінку як текст у text3/<ім'я>.txt — для мапи харнесу (05.12). Запуск: py -3 fetch_page.py <ім'я> <url>
import html, re, sys, urllib.request  # стандартні модулі
from pathlib import Path  # шляхи
name, url = sys.argv[1], sys.argv[2]  # аргументи
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research-notes)"})  # без особистих даних
page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")  # сторінка
page = re.sub(r"(?is)<(script|style|nav|footer)[^>]*>.*?</\1>", " ", page)  # прибрати службове
page = re.sub(r"(?i)<(br|/p|/div|/h[1-6]|/li|/tr|/pre)[^>]*>", "\n", page)  # переноси
text = re.sub(r"\n\s*\n+", "\n\n", re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))).strip()  # текст
out = Path(__file__).with_name("text3") / f"{name}.txt"; out.write_text(f"# {url}\n\n{text}", encoding="utf-8")  # запис
print(name, len(text))  # звіт
