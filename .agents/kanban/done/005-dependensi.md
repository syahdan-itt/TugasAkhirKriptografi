# 005 · Tetapkan versi pustaka dan lingkungan uji

**Tahap** M3 · **PIC** Sirojul dan Mahardika

**Prasyarat** 002

**Acuan** Tugas 4 §2.2–2.3

## Titik awal

`requirements.txt` berisi tujuh dependensi tanpa versi. Di `venv` proyek ada httpx, sedangkan modul jwt, bcrypt dan pytest belum ditemukan. Dockerfile menggunakan Python 3.15.

## Kriteria selesai

- [x] Lengkapi dependensi runtime dan pengujian sesuai PDF, termasuk PyJWT, bcrypt, pytest dan httpx. Catat versi teruji di `requirements.txt`.
- [x] Pastikan versi Python yang dipakai kompatibel dan setidaknya 3.11. Dokumentasikan cara instalasi lokal dan Docker.
- [x] Periksa instalasi bersih dan catat versi Python serta k6 untuk reproduksi.

## Cara memeriksa

Jalankan `python -m pip check`, impor aplikasi dan pustaka uji di lingkungan baru, lalu cek build Docker jika digunakan. Simpan hasilnya tanpa nilai `.env`.

## Bukti penyelesaian

**Berkas:** `requirements.txt`, `Dockerfile`, `README.md`.

**Uji:** instalasi di virtual environment baru berhasil; `pip check` bersih dan impor FastAPI, SQLModel, Pydantic, PyJWT, bcrypt, pytest, serta httpx berhasil. Host tercatat Python 3.15.3 dan k6 v2.4.0 (Windows AMD64). Build Docker Python 3.12 dan startup aplikasi di dalam container berhasil.
