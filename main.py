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

Malam itu, di tengah perang, Bayu berhenti bertarung. Pedang menusuknya; ia jatuh. Pak Wira mengangkatnya lagi. Pedang menusuk lagi—pose sama persis. Ia menoleh ke lampu, melompat keluar layar.

Tangan Pak Wira membeku, bambu terangkat. Bayu bayangan setipis kertas. Ia meraih cangkir teh—teh menembus tangannya. Kipas meniupnya seperti layang-layang menempel di tiang, tertawa sunyi.

"Sekali saja, biarkan aku melihat pagi."

Tangan Pak Wira meraih menangkap Bayu—berhenti, gemetar. Penonton bergumam menunggu adegan mati. Ia mematikan lampu; pertunjukan gagal tanpa akhir. Ia mengangkatnya ke matahari terbit—bayangannya membesar melintasi halaman, sawah, gunung. Raksasa hitam melambai, tersenyum. Matahari naik, bayangannya menyusut pulang—cahaya fajar tertinggal di tangannya.

Esoknya perang lagi. Bayu jatuh—cahaya di tangannya menyala; ia bangkit. Pak Wira mengecat tangan itu emas agar cahayanya awet. Bayu pulang mengangkat matahari kecil di tangannya."""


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
