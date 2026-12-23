# 004 · Tetapkan kontrak lima atribut untuk A dan B

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 002

**Acuan** Tugas 4 §2.3, §4.1, §4.3, §5.2

## Titik awal

`TransactionController.py` masih menyediakan dua rute plural dengan status 501. `TransactionRequest.py` dan kedua contoh JSON memakai sender, recipient dan amount.

## Kriteria selesai

- [ ] Buat skema bersama persis `sub`, `jti`, `iat`, `exp`, `amount` sesuai [analisis](../ANALISIS.md). Tetapkan tipe, batas nominal dan contoh waktu UTC.
- [ ] Ganti router lama dengan POST `/transaction-without-jwt` (objek langsung) dan POST `/transaction` (usulan pembungkus JSON `{"transaction":"<JWT>"}`). Hilangkan persyaratan Bearer, dua token dan prepare.
- [ ] Selaraskan parameter service, OpenAPI, contoh JSON dan README. Pastikan field tambahan di luar kontrak ditolak. Implementasi pemrosesan ada di 009–010.

## Cara memeriksa

Periksa skema OpenAPI, kedua file contoh, validasi tipe data dan ketiadaan parameter autentikasi. Jangan kembalikan sukses palsu untuk operasi yang belum berfungsi.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
