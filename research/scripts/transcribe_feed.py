# Скачує всі епізоди подкасту з RSS і розшифровує їх локально (faster-whisper large-v3-turbo на GPU).
# Запуск: WHISPER_HOME=<тека з моделлю і .venv> python transcribe_feed.py <feed.xml> <тека_виходу>
# Результат на епізод: <slug>.mp3 (видаляється після розшифровки), <slug>.txt (текст з мітками часу), <slug>.json (сегменти).
import json, os, re, sys, time, urllib.request, xml.etree.ElementTree as ET  # стандартні модулі
from pathlib import Path  # шляхи

CALL = Path(os.environ.get("WHISPER_HOME", "."))  # тека, де лежить модель whisper і бібліотеки CUDA
CUBLAS = CALL / ".venv" / "Lib" / "site-packages" / "nvidia" / "cublas" / "bin"  # cuBLAS для GPU
os.add_dll_directory(str(CUBLAS)); os.environ["PATH"] = f"{CUBLAS}{os.pathsep}{os.environ['PATH']}"  # як у app/ears.py
os.environ["HF_HUB_OFFLINE"] = "1"  # модель уже скачана
from faster_whisper import WhisperModel  # розпізнавач

def slug(title: str) -> str:  # ім'я файлу з назви епізоду
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:70]

def main() -> None:  # головна функція
    feed, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)  # вхід і вихід
    items = ET.parse(feed).getroot().findall(".//item")  # епізоди
    model = WhisperModel("large-v3-turbo", device="cuda", compute_type="int8_float16",
                         download_root=str(CALL / "models" / "whisper"))  # модель
    for it in reversed(items):  # від найстаршого
        title = it.findtext("title")  # назва
        enc = next((e for e in it.findall("enclosure") if (e.get("type") or "").startswith("audio")), None)  # лише аудіо
        if enc is None:
            print("no audio", title, flush=True); continue
        s = slug(title); txt = out / f"{s}.txt"  # імена
        if txt.exists():
            print("skip", s, flush=True); continue  # уже розшифровано
        mp3 = out / f"{s}.mp3"  # аудіо
        t0 = time.time()
        try:
            one(model, it, title, enc, s, mp3, txt, out, t0)  # один епізод
        except Exception as e:  # збій одного епізоду не зупиняє решту
            print(f"FAIL {s}: {e}", flush=True); mp3.unlink(missing_ok=True)
    print("ALL DONE", flush=True)

def one(model, it, title, enc, s, mp3, txt, out, t0) -> None:  # скачати й розшифрувати один епізод
    if True:
        req = urllib.request.Request(enc.get("url"), headers={"User-Agent": "Mozilla/5.0"})  # запит
        with urllib.request.urlopen(req, timeout=300) as r, open(mp3, "wb") as f:
            f.write(r.read())  # скачування
        head = open(mp3, "rb").read(3)  # сигнатура: ID3 або кадр MPEG (перший байт 0xFF)
        if head != b"ID3" and head[:1] != bytes([0xFF]):
            raise ValueError("не аудіо (сигнатура файлу)")  # картинка чи сторінка замість mp3
        segs, info = model.transcribe(str(mp3), language="en", vad_filter=True)  # розшифровка
        rows = [{"start": round(x.start, 1), "end": round(x.end, 1), "text": x.text.strip()} for x in segs]  # сегменти
        with open(out / f"{s}.json", "w", encoding="utf-8") as f:
            json.dump({"title": title, "date": it.findtext("pubDate"), "url": it.findtext("link"),
                       "audio_s": round(info.duration), "segments": rows}, f, ensure_ascii=False)  # сегменти
        with open(txt, "w", encoding="utf-8") as f:
            f.write(f"# {title}\n# {it.findtext('pubDate')} | {it.findtext('link')}\n\n")  # шапка
            f.writelines(f"[{int(r['start']//60):02d}:{int(r['start']%60):02d}] {r['text']}\n" for r in rows)  # текст з часом
        mp3.unlink()  # аудіо більше не треба
        print(f"done {s}: audio {info.duration/60:.0f} min, took {(time.time()-t0)/60:.1f} min", flush=True)

if __name__ == "__main__":
    main()
