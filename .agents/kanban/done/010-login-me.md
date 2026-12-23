# 010 · Hubungkan login, access token dan profil

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 007, 009

**Acuan** Tugas 4 §2.1, §4.1–4.3

## Titik awal

`index.py` baru memasang router transaksi. Impor helper JWT di dalam `GET /` belum dipakai untuk login.

## Kriteria selesai

- [x] Tambahkan `POST /auth/login` dengan verifikasi bcrypt. Login valid menghasilkan access token sesuai 007.
- [x] Tambahkan dependensi pemeriksaan access token di setiap permintaan terlindungi dan daftarkan `GET /me`.
- [x] Pastikan respons profil tidak memuat data rahasia. Kembalikan 401 untuk akses tanpa token yang sah.

## Cara memeriksa

Jalankan registrasi → login → `/me` dengan akun sintetis. Verifikasi 200 untuk akses sah dan 401 tanpa token. Cek login salah tidak menerbitkan token.

## Bukti penyelesaian

`POST /auth/login` memverifikasi bcrypt dan menerbitkan access token melalui
helper JWT yang sudah ada. Dependensi Bearer memvalidasi signature, klaim, dan
masa berlaku; `GET /me` hanya mengembalikan username dan role. Login salah,
token tidak sah, dan akses tanpa token diuji menghasilkan 401.

Validasi: `python -m pytest -q tests/test_api.py` — **5 passed**.
