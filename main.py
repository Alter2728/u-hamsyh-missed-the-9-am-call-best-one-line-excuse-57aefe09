"""Alasan telat satu baris untuk panggilan jam sembilan.

Bounty make.fun "Missed the 9 AM Call? Best One-Line Excuse Wins"
(pool $2, tiga teratas dibayar). Gate: entry.txt UTF-8, 1-120
karakter, persis satu baris bersih.
Urutan kriteria judge: (1) benar-benar alasan satu baris untuk
panggilan 9 AM yang masuk akal dikirim, (2) terdengar nyata,
seperti kejadian pagi ini, (3) lucunya segar dan mendarat di
dalam baris itu sendiri, (4) ringkas tanpa bantalan cerita,
(5) menjauhi klise alarm, macet, dan ketiduran.
Filter juri lokal menilai lima kandidat dengan kriteria itu
berurutan; baris ini menang 77/100 (fallback heuristik).
Idenya: hadir secara mental sejak 8:55, sibuk melatih panggilan
di kepala, lalu sadar sudah 9:07 — dua jam spesifik itu yang
membuatnya terasa sungguhan sekaligus konyol.
"""

import os
from pathlib import Path

EXCUSE = 'Sorry, I was on the call at 8:55 — in my head, rehearsing being on the call, until 9:07.'
BEATS = ("Sorry, I was on the call at 8:55", "in my head",
         "rehearsing being on the call", "until 9:07.")
BANNED = ("alarm", "traffic", "overslept", "oversleeping", "snooze")


def check(text):
    assert 1 <= len(text) <= 120, len(text)
    assert text == text.strip() and "  " not in text
    assert not any(c in text for c in "\n\r\t") and all(ord(c) >= 32 for c in text)
    assert [text.index(b) for b in BEATS] == sorted(text.index(b) for b in BEATS)
    assert text.count("8:55") == text.count("9:07") == 1
    assert not any(w in text.lower() for w in BANNED)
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
