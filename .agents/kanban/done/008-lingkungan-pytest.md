# 008 · Siapkan fixture A/B dan data sintetis

**Tahap** M3 · **PIC** Mahardika

**Prasyarat** 004, 005

**Acuan** Tugas 4 §2.2–2.3, §5.1

## Titik awal

Belum ada suite pytest di main.

## Kriteria selesai

- [x] Gunakan pytest dan klien FastAPI dengan secret sementara dan database terisolasi. Pastikan startup tidak mengakses data tim.
- [x] Sediakan pembuat transaksi sintetis yang dapat diulang dengan waktu terkontrol. Gunakan data logis setara untuk A dan B serta jti baru untuk tiap transaksi independen.

## Cara memeriksa

Jalankan python -m pytest dua kali. Pastikan tidak ada ketergantungan pada .env tim, akun atau database produksi.

## Bukti penyelesaian

- Berkas: `tests/conftest.py`, `tests/factories.py`, `tests/test_environment.py`.
- `conftest.py` mengosongkan `DB_HOST` dan membuat `JWT_SECRET` acak per sesi/per tes sebelum aplikasi diimpor, sehingga `.env` tim tidak terpakai. Database uji berupa SQLite in-memory (`StaticPool`). `TestClient` dibuat tanpa lifespan sehingga startup tidak menyentuh database tim.
- `factories.py` menyediakan `make_payload(now=...)` dengan waktu terkontrol, `make_pair()` (body A dan body B dari payload logis yang sama), `next_jti()` (jti baru per transaksi), serta pembantu U4–U6 (`tamper_payload`, `corrupt_signature`, `alg_none_token`).
- Perintah: `python -m pytest -q`, dijalankan dua kali berturut-turut → keduanya `34 passed` (27 tes bawaan + 7 tes lingkungan), 0 failed, 0 skipped. Tidak ada berkas `app.sqlite` yang dibuat.
