"""Satu baris alasan melewatkan panggilan pukul sembilan.

Entry bounty make.fun "Missed the 9 AM Call? Best One-Line Excuse
Wins" (pool $2, tiga teratas dibayar). Gate: entry.txt UTF-8,
1-120 karakter, tepat satu baris bersih tanpa spasi tepi.

Kriteria juri berurutan: (1) alasan satu baris layak kirim soal
panggilan 9 AM, (2) terasa nyata seperti pagi ini, (3) humor segar
yang tuntas dalam barisnya, (4) ringkas tanpa bantalan, (5) bebas
klise alarm, macet, dan ketiduran. Filter juri lokal menilai lima
kandidat dengan kriteria itu; baris ini menang skor 77/100
(fallback heuristik): merasa hadir sejak 8:55 karena berlatih di
kepala, lalu tersadar 9:07 — spesifik, jujur, agak memalukan.
"""

import os
from pathlib import Path

EXCUSE = "Sorry, I was on the call at 8:55 — in my head, rehearsing being on the call, until 9:07."
BEATS = ("Sorry, I was on the call at 8:55", "in my head",
         "rehearsing being on the call", "until 9:07.")
CLICHES = ("alarm", "traffic", "overslept", "snooze", "stuck in")


def check(text):
    assert 1 <= len(text) <= 120, len(text)
    assert text == text.strip() and "  " not in text
    assert not any(c in text for c in "\n\r\t")
    assert all(ord(c) >= 32 for c in text)
    positions = [text.index(beat) for beat in BEATS]
    assert positions == sorted(positions)
    assert not any(word in text.lower() for word in CLICHES)
    assert text.count("8:55") == 1 and text.count("9:07") == 1
    assert text.index("8:55") < text.index("9:07")
    assert text.startswith("Sorry,")


def main():
    check(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    check(back)
    assert back == EXCUSE
    print(back)


if __name__ == "__main__":
    main()
