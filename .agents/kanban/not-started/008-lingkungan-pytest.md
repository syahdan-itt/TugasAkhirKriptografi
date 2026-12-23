# 008 · Siapkan data sintetis dan pengujian API terisolasi

**Tahap** M3 · **PIC** Mahardika

**Prasyarat** 005

**Acuan** Tugas 4 §2.2–2.3, §4.3

## Titik awal

Belum ada direktori pengujian Python. `test_transaction.js` adalah contoh k6 dan tidak menjalankan pytest.

## Kriteria selesai

- [ ] Buat fixture pytest dengan httpx atau TestClient, secret uji sementara dan SQLite terisolasi. Gunakan akun serta nominal sintetis.
- [ ] Sediakan cara membuat ulang kondisi awal untuk tiap uji dan perintah menjalankan suite dari akar repo.

## Cara memeriksa

Jalankan `python -m pytest` dua kali. Pastikan uji dasar lulus tanpa memakai kredensial lokal, mengubah `app.sqlite`, atau menulis ke MySQL tim.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
