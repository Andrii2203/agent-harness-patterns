# Research behind the patterns

**English** · notes and map are in Ukrainian (`*.uk.md`).

This folder holds the working material from which [PATTERNS.md](../PATTERNS.md) was derived, so that any claim can be traced back and the process can be repeated.

| File | What it is |
|---|---|
| [notes.uk.md](notes.uk.md) | One section per source, written right after reading it: what was read (in full or which sections), key facts with numbers, verbatim quotes, quality and limits, and what it means for the map. |
| [map.uk.md](map.uk.md) | The map built from the notes: definitions, components, where sources agree and disagree, open questions, controlled measurements, candidate patterns. |
| [ID_MAP.md](ID_MAP.md) | Working IDs in the notes (S, P, T) → repository IDs in [SOURCES.md](../SOURCES.md). |
| [completeness.json](completeness.json) | The completeness record of the source set: what was taken, what was left out and why. |
| [scripts/](scripts/) | Download and transcription scripts. `fetch_all.py` re-downloads every source listed in SOURCES.md for local reading. |

**Not included:** the source texts and podcast transcripts. They belong to their authors, so they are linked, not copied. Run `scripts/fetch_all.py` to get them locally. For the podcast, run `scripts/transcribe_feed.py` on the RSS feed (local Whisper), then `scripts/compact_transcripts.py`.

## The process

The order was fixed before reading, and each step had to be complete before the next one started.

1. **Search first.** Our own knowledge of the field was out of date, so the source list came from searching, not from memory.
2. **Read everything on the list.** Each source got a note right away. A note says which parts were read and which were not.
3. **Record completeness before moving on.** For each source group: how many exist, how many were read, what was left out and why. Every gap is either closed by reading or left out by an explicit decision, with the reason written down.
4. **Map, then patterns.** A pattern needs at least three independent sources or one controlled measurement. A repost counts once.
5. **Check quotes and secondary figures.** Quotes are verbatim against the saved texts. Figures quoted by reviews were checked against the primary papers (two did not match and were corrected; see W2 in SOURCES.md).
6. **Publish.**

Two rounds were run. The first covered 22 articles and documents plus 14 podcast episodes. The second searched beyond the links in those sources and added 23 research papers, two reviews and one vendor report. The second round changed the patterns noticeably (section 0 of PATTERNS.md).

## Completeness at publication (2026-12-05)

- Podcast audio episodes: 14 of 14 transcribed and read.
- Wider: 4 of 6 source groups taken. Left out by decision: two paid books (Ian Johnson's *Harness Engineering*, kenimoto's book). The interview with Ian Johnson was read.
- Deeper: 4 of 5 taken. Left out by decision: about 65% of R6 (Jarmak's monograph), whose remaining chapters (benchmarks, model graders, factory scheduling, retrieval) are outside the patterns' topics.
