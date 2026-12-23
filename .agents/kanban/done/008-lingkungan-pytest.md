# 008 · Siapkan data sintetis dan pengujian API terisolasi

**Tahap** M3 · **PIC** Mahardika

**Prasyarat** 005

**Acuan** Tugas 4 §2.2–2.3, §4.3

## Titik awal

Belum ada direktori pengujian Python. `test_transaction.js` adalah contoh k6 dan tidak menjalankan pytest.

## Kriteria selesai

- [x] Buat fixture pytest dengan httpx atau TestClient, secret uji sementara dan SQLite terisolasi. Gunakan akun serta nominal sintetis.
- [x] Sediakan cara membuat ulang kondisi awal untuk tiap uji dan perintah menjalankan suite dari akar repo.

## Cara memeriksa

Jalankan `python -m pytest` dua kali. Pastikan uji dasar lulus tanpa memakai kredensial lokal, mengubah `app.sqlite`, atau menulis ke MySQL tim.

## Bukti penyelesaian

Fixture di `tests/conftest.py` memakai `TestClient`, secret acak per uji, dan
SQLite memori dengan skema yang dibuat ulang. `README.md` mendokumentasikan
`python -m pytest`. Suite dijalankan dua kali: **1 passed** setiap kali.
`app.sqlite` tidak dibuat; database MySQL tidak diakses.
