# 011 · Terbitkan token transaksi dari body kanonik

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 004, 010

**Acuan** Tugas 4 §3, §4.1–4.2

## Titik awal

Belum ada fungsi kanonisasi body dan penerbit token transaksi. SHA-256 yang dipakai di `_sign` saat ini digunakan untuk tanda tangan JWT.

## Kriteria selesai

- [x] Wajibkan access token pada `POST /transactions/prepare`. Validasi tiga kolom transaksi sesuai 004.
- [x] Tetapkan aturan serialisasi deterministik, termasuk urutan kunci, encoding dan spasi. Gunakan fungsi yang sama pada prepare, submit dan benchmark C.
- [x] Hitung SHA-256 body kanonik dan kembalikan token transaksi bertanda tangan berisi `tx_hash`, `jti` unik dan `exp` sekitar 60 detik.

## Cara memeriksa

Uji dua body setara dengan urutan kunci berbeda. Hash harus sama dan tiap prepare menghasilkan `jti` baru. Belum ada transaksi yang tersimpan.

## Bukti penyelesaian

`POST /transactions/prepare` mewajibkan access token dan memakai satu helper
kanonisasi (kunci terurut, tanpa spasi, UTF-8) serta SHA-256. Helper hash
tersedia untuk dipakai ulang oleh submit dan benchmark C. Token berisi hash,
`jti` unik, dan `exp` 60 detik; prepare tidak menyimpan transaksi.

Validasi: `python -m pytest -q tests/test_api.py` — **7 passed**, termasuk body
setara dengan urutan kunci berbeda dan token dengan `jti` berbeda.
