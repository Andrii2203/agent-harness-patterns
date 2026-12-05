# Стискає розшифровки подкасту для читання: сегменти з .json зливаються в абзаци, мітка часу [хв] раз на ~2 хв.
# Запуск: py -3 compact_transcripts.py <тека_json> <тека_виходу>
import json, sys  # стандартні модулі
from pathlib import Path  # шляхи

src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)  # вхід і вихід
for f in sorted(src.glob("*.json")):  # кожен епізод
    d = json.loads(f.read_text(encoding="utf-8"))  # сегменти
    parts, last = [f"# {d['title']} | {d['date']} | {d['url']}\n"], -999  # шапка
    for s in d["segments"]:
        if s["start"] - last >= 120:  # новий абзац із міткою раз на 2 хв
            parts.append(f"\n[{int(s['start']//60)}m] "); last = s["start"]
        parts.append(s["text"] + " ")  # текст сегмента
    (out / f"{f.stem}.txt").write_text("".join(parts), encoding="utf-8")  # запис
    print(f.stem, len("".join(parts)))
