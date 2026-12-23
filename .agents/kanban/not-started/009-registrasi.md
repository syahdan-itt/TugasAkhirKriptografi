# 009 · Implementasikan registrasi akun

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 006, 008

**Acuan** Tugas 4 §2.1, §3, §4.1

## Titik awal

Router autentikasi dan penyimpanan akun belum ada di proyek.

## Kriteria selesai

- [ ] Daftarkan `POST /auth/register` tanpa autentikasi. Validasi identitas, beri role awal dan tangani akun ganda.
- [ ] Simpan hash bcrypt dengan salt. Hindari mengembalikan atau mencatat password maupun hash.

## Cara memeriksa

Uji pendaftaran sintetis dan duplikasi. Periksa bahwa nilai tersimpan dapat diverifikasi dengan bcrypt dan respons tidak memuat kredensial.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
