# 007 · Terbitkan dan verifikasi JWT transaksi lima klaim

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 003, 004, 005

**Acuan** Tugas 4 §1.1, §2.1–2.3, §3, §4.3

## Titik awal

`JWTService.py` sudah membatasi algoritma HS256 dan memeriksa panjang secret, tetapi token transaksi lama berisi token_type dan tx_hash tanpa sub atau amount.

## Kriteria selesai

- [ ] Gunakan pustaka JWT untuk menandatangani lima atribut. Siapkan generator lokal tepercaya untuk data demo dan uji, tanpa endpoint penerbit token publik.
- [ ] Batasi algoritma pada HS256. Verifikasi MAC, klaim wajib, tipe, iat dan exp sebelum memakai data. Gunakan jti unik, masa pendek (usulan 60 detik) dan kunci acak minimal 256 bit dari environment.
- [ ] Hapus kebutuhan access token dan role dari alur aktif. Jangan berikan secret ke HTML. Gunakan hasil verifikasi sebagai satu-satunya sumber transaksi B.

## Cara memeriksa

Uji token sintetis valid, klaim hilang, waktu tidak konsisten dan kedaluwarsa. Pastikan nilai hasil verifikasi sama dengan objek sumber dan konfigurasi kunci tidak memadai ditolak.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
