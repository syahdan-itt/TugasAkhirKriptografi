# 019 · Ukur overhead dan rangkum median hasil k6

**Tahap** M4 · **PIC** Mahardika dan Fadella

**Prasyarat** 017, 018

**Acuan** Tugas 4 §4.4, §5.3

## Titik awal

Belum ada berkas hasil pengukuran A/B/C untuk aplikasi ini.

## Kriteria selesai

- [ ] Ulangi setiap kombinasi skenario dan beban beberapa kali di lingkungan yang sama. Catat jumlah pengulangan dan simpan data per percobaan.
- [ ] Laporkan median antarpercobaan untuk RPS, latensi rata-rata, p95, p99 dan persentase error. Bedakan median hasil pengulangan dari p95 dan p99 per percobaan.
- [ ] Untuk beban dan ukuran latensi yang sama, hitung overhead B dan C dengan `(B − A) / A` dan `(C − A) / A`. Kalikan 100 bila dilaporkan sebagai persen.

## Cara memeriksa

Cocokkan satu baris rekap dengan data mentah dan hitung ulang persentasenya. Pisahkan hasil yang gagal atau tidak sebanding beserta alasannya.

## Bukti penyelesaian

**Berkas:** `benchmark/summarize.py`, `tests/test_summarize.py`.

**Selesai (alat).** Skrip menghitung median antarpercobaan (RPS, rata-rata, p95, p99, error) dan overhead (B-A)/A, (C-A)/A dari ekspor `--summary-export`. Diuji dengan data sintetis (median tahan pencilan, overhead 30% terhitung benar).

**Belum.** Pengukuran nyata belum ada karena 017 dan 018 belum selesai. Kriteria belum dicentang.

