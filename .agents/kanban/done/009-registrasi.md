# 009 · Implementasikan registrasi akun

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 006, 008

**Acuan** Tugas 4 §2.1, §3, §4.1

## Titik awal

Router autentikasi dan penyimpanan akun belum ada di proyek.

## Kriteria selesai

- [x] Daftarkan `POST /auth/register` tanpa autentikasi. Validasi identitas, beri role awal dan tangani akun ganda.
- [x] Simpan hash bcrypt dengan salt. Hindari mengembalikan atau mencatat password maupun hash.

## Cara memeriksa

Uji pendaftaran sintetis dan duplikasi. Periksa bahwa nilai tersimpan dapat diverifikasi dengan bcrypt dan respons tidak memuat kredensial.

## Bukti penyelesaian

`POST /auth/register` memvalidasi username dan password, menetapkan role `user`,
menangani username duplikat dengan 409, dan menyimpan hash bcrypt bersalt.
Respons hanya berisi id, username, dan role. Uji sintetis memverifikasi hash
dengan bcrypt serta ketiadaan kredensial pada respons.

Validasi: `python -m pytest -q tests/test_api.py` — **3 passed**.
