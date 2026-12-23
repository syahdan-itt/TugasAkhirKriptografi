# 012 · Verifikasi dan simpan transaksi satu kali

**Tahap** M3 · **PIC** Syahdan dan Sirojul

**Prasyarat** 006, 011

**Acuan** Tugas 4 §2.1, §4.1–4.3

## Titik awal

`transactions_with_jwt()` masih mengembalikan `{}`. Belum ada pembandingan hash, pencatatan pemakaian token atau penyimpanan transaksi.

## Kriteria selesai

- [x] Pada `POST /transactions`, validasi access token dan token transaksi beserta masa berlakunya.
- [x] Hitung ulang SHA-256 body kanonik, lalu cocokkan dengan `tx_hash` memakai `hmac.compare_digest`. Tolak bila berbeda.
- [x] Catat `jti` terpakai dan simpan transaksi dalam satu transaksi database. Tangani konflik duplikat serta rollback bila gagal.

## Cara memeriksa

Uji prepare → transaksi sukses → pengiriman ulang ditolak. Pastikan hanya ada satu transaksi dan satu catatan `jti`. Uji kegagalan tidak menyimpan sebagian data.

## Bukti penyelesaian

`POST /transactions` mewajibkan access token dan token transaksi yang valid.
Server menghitung ulang hash body kanonik, membandingkannya dengan
`hmac.compare_digest`, lalu menyimpan transaksi dan `jti` dalam satu transaksi
database. Token kedaluwarsa ditolak, body yang berubah menghasilkan 400,
penggunaan ulang menghasilkan 409, dan uji kegagalan setelah insert `jti`
membuktikan rollback tanpa data parsial.

Validasi: `python -m pytest -q` dijalankan dua kali — **11 passed** pada setiap
eksekusi. `app.sqlite` tidak dibuat dan tidak ada akses ke database tim.

**Blocker publikasi:** push branch ditolak GitHub dengan HTTP 403, sehingga
Draft PR belum dapat dibuat. Owner perlu memberi akses tulis kepada akun Git
yang digunakan atau mendorong branch ini dari akun yang berwenang; setelah
branch tersedia di origin, buat Draft PR menuju `main`.
