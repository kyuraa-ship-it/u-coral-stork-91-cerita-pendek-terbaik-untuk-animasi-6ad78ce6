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

STORY = """Wayang yang Minta Pagi

Malam itu, di tengah perang, Bayu berhenti bertarung. Ia menoleh ke lampu minyak, lalu melompat keluar dari layar.

Tangan Pak Wira membeku, dua bilah bambu terangkat. Di lantai, Bayu hanya bayangan setipis kertas. Ia mencoba mengangkat cangkir teh—teh tumpah menembus tangannya. Kipas meniupnya berputar seperti layang-layang hingga menempel di tiang, tertawa tanpa suara.

"Tiga puluh tahun aku mati di adegan yang sama," kata Bayu. "Sekali saja, biarkan aku melihat pagi."

Pak Wira bisa menangkapnya. Ia justru mematikan lampu. Fajar menyentuh ujung genteng. Pak Wira mengangkat Bayu ke matahari terbit, dan bayangannya membesar—melintasi halaman, sawah, sampai kaki gunung. Bayu melambai. Desa melihat raksasa hitam itu tersenyum. Ketika matahari naik, bayangannya menyusut pulang ke tangan Pak Wira.

Malam berikutnya perang dimulai lagi, tetapi Bayu tidak mati. Pak Wira mengecatnya emas; di akhir cerita, Bayu pulang membawa matahari kecil di tangannya."""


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
