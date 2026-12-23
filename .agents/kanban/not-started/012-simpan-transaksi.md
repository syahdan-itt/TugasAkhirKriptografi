# 012 · Verifikasi dan simpan transaksi satu kali

**Tahap** M3 · **PIC** Syahdan dan Sirojul

**Prasyarat** 006, 011

**Acuan** Tugas 4 §2.1, §4.1–4.3

## Titik awal

`transactions_with_jwt()` masih mengembalikan `{}`. Belum ada pembandingan hash, pencatatan pemakaian token atau penyimpanan transaksi.

## Kriteria selesai

- [ ] Pada `POST /transactions`, validasi access token dan token transaksi beserta masa berlakunya.
- [ ] Hitung ulang SHA-256 body kanonik, lalu cocokkan dengan `tx_hash` memakai `hmac.compare_digest`. Tolak bila berbeda.
- [ ] Catat `jti` terpakai dan simpan transaksi dalam satu transaksi database. Tangani konflik duplikat serta rollback bila gagal.

## Cara memeriksa

Uji prepare → transaksi sukses → pengiriman ulang ditolak. Pastikan hanya ada satu transaksi dan satu catatan `jti`. Uji kegagalan tidak menyimpan sebagian data.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
