# 014 · Otomatiskan U1–U8 pada profil

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 010, 013

**Acuan** Tugas 4 §4.3

## Titik awal

Belum ada suite uji akses. Gunakan akun dan token sintetis dari lingkungan uji 008.

## Kriteria selesai

- [ ] U1 mengharapkan 200 pada `GET /me` dengan token valid.
- [ ] U2 tanpa token, U3 format rusak, U4 tanda tangan tidak sah dan U5 payload tidak sah masing-masing mengharapkan 401.
- [ ] U6 `alg=none`, U7 secret berbeda dan U8 kedaluwarsa masing-masing mengharapkan 401. Periksa catatan penolakan.

## Cara memeriksa

Jalankan pytest dengan ID kasus U1 sampai U8 yang terlihat di hasil. Simpan ekspektasi, status aktual dan hasil tiap kasus.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
