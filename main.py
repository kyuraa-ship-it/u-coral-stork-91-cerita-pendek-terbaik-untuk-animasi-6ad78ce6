#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — entry program.

Writes the story to /output/entry.txt (the grader's sandbox provides
/output; locally it falls back to an output/ folder beside this file so
the same bytes can be verified from any cwd). Deterministic: the text is
a constant, checked against the gate (UTF-8, 1..1000 characters, not
only white space) before it is written.
"""

import os
import sys

STORY = """Burung Kertas Raka

Tiap Raka ingin bilang "maaf", kata itu jadi burung kertas kecil di tenggorokannya, dan ia menelannya. Bertahun-tahun begitu. Dadanya penuh burung kertas berdesakan; kalau berlari, dadanya berdesir seperti halaman buku.

Pagi itu ia memecahkan vas biru Kakek—vas dari Nenek—lalu menyalahkan kucing. Kakek tidak marah. Ia menyapu pecahannya satu per satu, seperti menyapu sesuatu yang masih sakit.

Malamnya Kakek berkemas; kereta pagi membawanya pindah ke kota Bibi. Raka tak tidur; ia mengambil sepotong pecahan vas dari sampah, lalu berlari menembus gang gelap.

Di peron, kereta berdesis. Raka membuka mulutnya lebar-lebar—dan puluhan burung kertas beterbangan keluar. Satu hinggap di bahu Kakek, membawa pecahan vas biru di paruhnya.

Kakek tersenyum. Dari sakunya ia mengeluarkan burung kertas yang kuning dan lecek. "Kakek juga pernah menelan satu," katanya. "Punya Kakek untuk Nenekmu." Keduanya terbang berdampingan mengikuti kereta sampai hilang di tikungan."""


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main() -> int:
    text = STORY
    # Gate self-check: 1..1000 characters, not only white space.
    assert 1 <= len(text) <= 1000, f"gate: {len(text)} characters"
    assert text.strip(), "gate: blank text"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
