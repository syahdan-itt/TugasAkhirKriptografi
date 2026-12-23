# 006 · Sesuaikan penyimpanan transaksi dan jti di MySQL

**Tahap** M3 · **PIC** Sirojul

**Prasyarat** 004, 005

**Acuan** Tugas 4 §2.3, §4.3, §5.1

## Titik awal

SQLModel menggunakan SQLAlchemy. `UsedTransactionJTI.jti` sudah primary key, tetapi `Transaction` masih memiliki kolom lama dan `init_db()` memigrasikan sender serta recipient.

## Kriteria selesai

- [ ] Petakan lima nilai transaksi ke tipe kolom yang sesuai di MySQL. Pertahankan keunikan jti dan batas nominal yang konsisten.
- [ ] Sesuaikan inisialisasi serta migrasi untuk data lama tanpa menghapus tabel atau mengarang nilai historis. Lepaskan ketergantungan pada model pengguna dari jalur transaksi.
- [ ] Verifikasi sesi per request dan dokumentasikan SQLite sebagai alternatif pengujian.

## Cara memeriksa

Uji database kosong dan salinan data sintetis lama. Periksa kelima nilai setelah simpan dan baca, serta penolakan jti duplikat.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
