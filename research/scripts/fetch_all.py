# Re-downloads the source texts listed in ../../SOURCES.md for local reading (the texts themselves are not in this repository: copyright).
# arXiv links go through fetch_arxiv.py (HTML full text, else abstract); other links through fetch_page.py. Output: scripts/text3/.
# Podcast episodes: use transcribe_feed.py with the RSS feed (https://extractdata.substack.com/feed), then compact_transcripts.py.
# Usage: python fetch_all.py        (5-second pause between arXiv requests, as arXiv asks of automated clients)
import re, subprocess, sys  # standard library
from pathlib import Path  # paths

HERE = Path(__file__).parent
links = re.findall(r"\]\((https?://[^)\s]+)\)", (HERE.parent.parent / "SOURCES.md").read_text(encoding="utf-8"))  # markdown links
arxiv = sorted({m.group(1) for u in links if (m := re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", u))})
pages = sorted({u for u in links if "arxiv.org" not in u and "substack.com" not in u})
subprocess.run([sys.executable, str(HERE / "fetch_arxiv.py"), *arxiv], check=False)  # skips files that already exist
for u in pages:
    name = re.sub(r"[^a-z0-9]+", "_", re.sub(r"^https?://(www\.)?", "", u).lower()).strip("_")[:60]
    if not (HERE / "text3" / f"{name}.txt").exists():
        subprocess.run([sys.executable, str(HERE / "fetch_page.py"), name, u], check=False)
print(f"arXiv: {len(arxiv)}, pages: {len(pages)}")
