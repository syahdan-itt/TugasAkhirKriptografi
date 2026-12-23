# 005 · Selaraskan Docker dan pustaka dengan revisi

**Tahap** M3 · **PIC** Sirojul dan Mahardika

**Prasyarat** 002

**Acuan** Tugas 4 §2.2–2.3

## Titik awal

Dockerfile memakai Python 3.12. Versi dependensi sudah dikunci dan pip check lokal lulus.

## Kriteria selesai

- [ ] Gunakan Python 3.15+ di Docker dan periksa kompatibilitas semua versi terkunci.
- [ ] Catat bahwa proyek memakai PyJWT untuk JWT dan cryptography tersedia. Dokumentasikan keputusan pustaka terhadap §2.3. Tinjau pemakaian bcrypt sebelum menghapus dependensi akun yang tak terpakai.
- [ ] Dokumentasikan konfigurasi MySQL, alternatif SQLite dan secret acak minimal 256 bit dari environment. Jangan menyimpan nilainya di repo.

## Cara memeriksa

Bangun image bersih, catat versi Python dalam container, jalankan pip check, validasi Compose dan uji startup dengan konfigurasi sintetis.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
