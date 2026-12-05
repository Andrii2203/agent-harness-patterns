# Скачує повні тексти статей arXiv (HTML-версія, інакше анотація) у text3/<id>.txt — для мапи харнесу (05.12).
# Запуск: py -3 fetch_arxiv.py <id> [<id> ...]   (пауза 5 с між запитами — правила arXiv для ботів)
import html, re, sys, time, urllib.request  # стандартні модулі
from pathlib import Path  # шляхи

OUT = Path(__file__).with_name("text3"); OUT.mkdir(exist_ok=True)  # тека результатів
UA = {"User-Agent": "research-notes/0.1 (personal reading list)"}  # чесний агент без особистих даних

def get(url: str) -> str:  # завантажити сторінку як текст
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read().decode("utf-8", "replace")

def to_text(page: str) -> str:  # HTML → простий текст
    page = re.sub(r"(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", page)  # прибрати службове
    page = re.sub(r"(?i)<(br|/p|/div|/h[1-6]|/li|/tr|/section)[^>]*>", "\n", page)  # переноси
    text = html.unescape(re.sub(r"<[^>]+>", " ", page))  # без тегів
    return re.sub(r"\n\s*\n+", "\n\n", re.sub(r"[ \t]+", " ", text)).strip()  # стиснути пробіли

for aid in sys.argv[1:]:  # кожна стаття
    out = OUT / f"{aid}.txt"
    if out.exists():
        print("skip", aid); continue  # уже є
    kind, text = "html", ""
    try:
        text = to_text(get(f"https://arxiv.org/html/{aid}"))  # повний текст
    except Exception as e:
        kind = f"abs ({e.__class__.__name__})"
    if len(text) < 5000:  # HTML-версії немає → анотація
        time.sleep(5); kind = "abs"; text = to_text(get(f"https://arxiv.org/abs/{aid}"))
    out.write_text(f"# arXiv {aid} [{kind}]\n\n{text}", encoding="utf-8")
    print(aid, kind, len(text), flush=True); time.sleep(5)
