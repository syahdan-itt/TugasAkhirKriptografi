# 005 · Selaraskan Docker dan pustaka dengan revisi

**Tahap** M3 · **PIC** Sirojul dan Mahardika

**Prasyarat** 002

**Acuan** Tugas 4 §2.2–2.3

## Titik awal

Dockerfile memakai Python 3.12. Versi dependensi sudah dikunci dan pip check lokal lulus.

## Kriteria selesai

- [x] Gunakan Python 3.15+ di Docker dan periksa kompatibilitas semua versi terkunci.
- [x] Catat bahwa proyek memakai PyJWT untuk JWT dan cryptography tersedia. Dokumentasikan keputusan pustaka terhadap §2.3. Tinjau pemakaian bcrypt sebelum menghapus dependensi akun yang tak terpakai.
- [x] Dokumentasikan konfigurasi MySQL, alternatif SQLite dan secret acak minimal 256 bit dari environment. Jangan menyimpan nilainya di repo.

## Cara memeriksa

Bangun image bersih, catat versi Python dalam container, jalankan pip check, validasi Compose dan uji startup dengan konfigurasi sintetis.

## Bukti penyelesaian

- `Dockerfile` memakai `python:3.15-slim`; image baru dibangun dengan `docker build --pull --no-cache -t jeson-kanban-005-validation .`.
- Container hasil build melaporkan Python 3.15.3; `python -m pip check` menghasilkan `No broken requirements found`. PyJWT 2.10.1 dan cryptography 51.0.1 terpasang, sedangkan bcrypt tidak terpasang.
- `docker compose --env-file .env.example config --quiet` berhasil. Startup terisolasi dengan SQLite dan JWT secret sintetis berhasil; `GET /openapi.json` mengembalikan HTTP 200.
- `.\venv\Scripts\python.exe -m pytest tests\test_transaction_contract.py -q`: 13 passed.
- `README.md` menjelaskan PyJWT, cryptography, rujukan jwt.io versus RFC, penghapusan bcrypt, MySQL Compose, SQLite lokal, dan secret environment acak minimal 256 bit. `bcrypt` dihapus setelah pencarian memastikan tidak ada import/pemakaian source.
