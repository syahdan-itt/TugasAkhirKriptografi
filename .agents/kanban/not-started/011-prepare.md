# 011 · Terbitkan token transaksi dari body kanonik

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 004, 010

**Acuan** Tugas 4 §3, §4.1–4.2

## Titik awal

Belum ada fungsi kanonisasi body dan penerbit token transaksi. SHA-256 yang dipakai di `_sign` saat ini digunakan untuk tanda tangan JWT.

## Kriteria selesai

- [ ] Wajibkan access token pada `POST /transactions/prepare`. Validasi tiga kolom transaksi sesuai 004.
- [ ] Tetapkan aturan serialisasi deterministik, termasuk urutan kunci, encoding dan spasi. Gunakan fungsi yang sama pada prepare, submit dan benchmark C.
- [ ] Hitung SHA-256 body kanonik dan kembalikan token transaksi bertanda tangan berisi `tx_hash`, `jti` unik dan `exp` sekitar 60 detik.

## Cara memeriksa

Uji dua body setara dengan urutan kunci berbeda. Hash harus sama dan tiap prepare menghasilkan `jti` baru. Belum ada transaksi yang tersimpan.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
