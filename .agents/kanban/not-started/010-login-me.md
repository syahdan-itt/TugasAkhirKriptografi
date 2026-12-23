# 010 · Hubungkan login, access token dan profil

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 007, 009

**Acuan** Tugas 4 §2.1, §4.1–4.3

## Titik awal

`index.py` baru memasang router transaksi. Impor helper JWT di dalam `GET /` belum dipakai untuk login.

## Kriteria selesai

- [ ] Tambahkan `POST /auth/login` dengan verifikasi bcrypt. Login valid menghasilkan access token sesuai 007.
- [ ] Tambahkan dependensi pemeriksaan access token di setiap permintaan terlindungi dan daftarkan `GET /me`.
- [ ] Pastikan respons profil tidak memuat data rahasia. Kembalikan 401 untuk akses tanpa token yang sah.

## Cara memeriksa

Jalankan registrasi → login → `/me` dengan akun sintetis. Verifikasi 200 untuk akses sah dan 401 tanpa token. Cek login salah tidak menerbitkan token.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
