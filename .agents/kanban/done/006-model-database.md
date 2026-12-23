# 006 · Lengkapi model pengguna, transaksi dan jti terpakai

**Tahap** M3 · **PIC** Sirojul

**Prasyarat** 004, 005

**Acuan** Tugas 4 §2.3, §4.2, §5.1

## Titik awal

`src/core/database.py` memakai SQLite saat `DB_HOST` tidak diatur dan MySQL pada Compose. `src/Entities/__init__.py` hanya memuat `Transaction`. Model saat ini berisi `id`, `name`, `description`, `ammount`.

## Kriteria selesai

- [x] Selaraskan model transaksi dengan 004. Rancang penyesuaian kolom `ammount` tanpa membuang data yang sudah ada.
- [x] Tambahkan model pengguna dengan identitas unik, hash password dan role, serta penyimpanan `jti` transaksi dengan batasan unik. Daftarkan semua model sebelum `create_all`.
- [x] Siapkan sesi database per permintaan. Dokumentasikan pilihan SQLite untuk pengujian atau alasan memakai MySQL yang berbeda dari rancangan PDF.

## Cara memeriksa

Pada database uji kosong periksa tabel dan kolom yang terbentuk, simpan dan baca transaksi sintetis, lalu buktikan duplikasi `jti` ditolak.

## Bukti penyelesaian

**Berkas:** `src/Entities/Transaction.py`, `src/Entities/User.py`, `src/Entities/UsedTransactionJTI.py`, `src/Entities/__init__.py`, `src/core/database.py`, `README.md`.

**Uji:** database SQLite berisi skema lama dimigrasikan secara aditif; data lama terbaca sebagai `sender`/`recipient`/`amount`, lalu transaksi baru tersimpan dan terbaca. Tabel user dan jti terbentuk; duplikasi jti ditolak. Session disediakan per permintaan melalui `get_session`; SQLite dipakai untuk pengujian dan Compose tetap menggunakan MySQL.
