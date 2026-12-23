"""Periksa kartu JESON dan susun indeks berdasarkan folder status."""
import argparse
from collections import Counter
from pathlib import Path
import re

BOARD = Path(__file__).resolve().parent / "kanban"
STATES = ("not-started", "in-progress", "done")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read_cards():
    cards = {}
    for state in STATES:
        folder = BOARD / state
        require(folder.is_dir(), f"Folder hilang {folder}")
        for path in sorted(folder.glob("*.md")):
            name = path.name
            require(re.fullmatch(r"\d{3}-[a-z0-9-]+\.md", name), f"Nama keliru {name}")
            key = name[:3]
            require(key not in cards, f"Nomor ganda {key}")
            body = path.read_text(encoding="utf-8")
            title = re.search(rf"^# {key} · (.+)$", body, re.M)
            meta = re.search(r"^\*\*Tahap\*\* (M\d+) · \*\*PIC\*\* (.+)$", body, re.M)
            prereq = re.search(r"^\*\*Prasyarat\*\* (-|\d{3}(?:, \d{3})*) *$", body, re.M)
            require(title and meta and prereq, f"Periksa judul, tahap, PIC dan prasyarat {name}")
            deps = [] if prereq[1] == "-" else prereq[1].split(", ")
            checks = re.findall(r"^- \[([ xX])\] ", body, re.M)
            require(checks, f"Kriteria kosong {name}")
            if state == "done":
                require(" " not in checks, f"Kriteria belum selesai {name}")
                evidence = re.split(r"^## Bukti(?: penyelesaian)? *$", body, flags=re.M)
                require(len(evidence) == 2 and evidence[1].strip()
                        and "Isi saat selesai" not in evidence[1], f"Bukti belum diisi {name}")
            cards[key] = (state, name, title[1], meta[1], meta[2].strip(), deps)
    require(cards, "Papan kosong")
    for number, key in enumerate(sorted(cards), 1):
        require(key == f"{number:03}", f"Nomor terputus sebelum {key}")
        for dep in cards[key][-1]:
            require(dep in cards and dep < key, f"Prasyarat keliru {key} -> {dep}")
            if cards[key][0] == "done":
                require(cards[dep][0] == "done", f"{key} masih menunggu {dep}")
    return cards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--next", action="store_true", help="Tampilkan kartu siap berikutnya")
    parser.add_argument("--sync", action="store_true", help="Perbarui indeks KANBAN.md")
    args = parser.parse_args()
    cards = read_cards()
    counts = Counter(card[0] for card in cards.values())
    summary = " · ".join(f"{counts[state]} {state}" for state in STATES)
    rows, ready = [], []
    for key in sorted(cards):
        state, name, title, phase, pic, deps = cards[key]
        link = f"[{key} · {title}]({state}/{name})"
        if state != "done" and all(cards[dep][0] == "done" for dep in deps):
            ready.append((state != "in-progress", key, link, f"{state}/{name}"))
        rows.append(f"| {link} | {state} | {phase} | {pic} | {', '.join(deps) or '-'} |")
    first = min(ready) if ready else None
    lines = [
        "# JESON · Integritas request transaksi · Plain JSON vs JWT", "",
        "[Analisis dan kontrak](ANALISIS.md) · [Panduan kerja](../README.md) · "
        "[Tugas 4](../../Tugas4_JESON.pdf)", "",
        "**A** `POST /transaction-without-jwt` menerima plain JSON. "
        "**B** `POST /transaction` memverifikasi JWT HS256 (RFC 7519). "
        "Keduanya tanpa autentikasi pengguna.", "",
        f"**{len(cards)} kartu** · {summary}", "",
        f"**Berikutnya** {first[2]}" if first else "Semua kartu selesai.", "",
        "Prioritaskan kartu parsial yang prasyaratnya selesai, lalu ikuti nomor terkecil. "
        "M2 mencakup riset, M3 prototipe, M4 pengujian dan M5 laporan akhir.", "",
        "| Kartu | Status | Tahap | PIC | Prasyarat |",
        "|---|---|---|---|---|", *rows, "",
        "Indeks dibuat otomatis. Setelah memindahkan kartu, jalankan "
        "`python .agents/check-kanban.py --sync` dari akar proyek.", "",
    ]
    index = BOARD / "KANBAN.md"
    content = "\n".join(lines)
    if args.sync:
        index.write_text(content, encoding="utf-8")
    if args.next:
        print(first[3] if first else "Semua kartu selesai.")
    else:
        require(index.exists() and index.read_text(encoding="utf-8") == content,
                "Indeks perlu diperbarui dengan --sync")
        print(f"{len(cards)} kartu valid | {summary}")


if __name__ == "__main__":
    main()
