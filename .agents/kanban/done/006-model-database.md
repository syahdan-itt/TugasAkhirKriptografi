# 006 · Sesuaikan penyimpanan transaksi dan jti di MySQL

**Tahap** M3 · **PIC** Sirojul

**Prasyarat** 004, 005

**Acuan** Tugas 4 §2.3, §4.3, §5.1

## Titik awal

SQLModel menggunakan SQLAlchemy. `UsedTransactionJTI.jti` sudah primary key, tetapi `Transaction` masih memiliki kolom lama dan `init_db()` memigrasikan sender serta recipient.

## Kriteria selesai

- [x] Petakan lima nilai transaksi ke tipe kolom yang sesuai di MySQL. Pertahankan keunikan jti dan batas nominal yang konsisten.
- [x] Sesuaikan inisialisasi serta migrasi untuk data lama tanpa menghapus tabel atau mengarang nilai historis. Lepaskan ketergantungan pada model pengguna dari jalur transaksi.
- [x] Verifikasi sesi per request dan dokumentasikan SQLite sebagai alternatif pengujian.

## Cara memeriksa

Uji database kosong dan salinan data sintetis lama. Periksa kelima nilai setelah simpan dan baca, serta penolakan jti duplikat.

## Bukti penyelesaian

- `Transaction` menyimpan `sub` (`VARCHAR(255)`), `jti` (`VARCHAR(36)`), `iat`/`exp` (`BIGINT`) dan `amount` (`INTEGER`). Amount dibatasi ke signed MySQL INTEGER pada kontrak request. Transaksi serta `used_transaction_jti` menolak `jti` duplikat.
- Migrasi menambah kolom secara aditif, mengisi `amount` dari kolom historis `ammount` hanya bila nilai baru kosong, dan mempertahankan nilai/kolom lama. `sub`, `jti`, `iat`, dan `exp` historis tetap NULL karena tidak tersedia; tidak ada tabel yang dihapus. Model `User` tidak lagi diregistrasikan oleh `src.Entities`, sehingga tabel pengguna lama tidak dibuat ulang atau dihapus.
- Uji integrasi pada container MySQL 8.4 sementara tanpa volume memverifikasi skema kosong, round-trip lima nilai, penolakan jti duplikat, dan migrasi data sintetis lama. Container dihapus setelah pengujian.
- `.\venv\Scripts\python.exe -m pytest tests\test_transaction_persistence.py -q`: 5 passed; uji mencakup migrasi SQLite sintetis, tipe DDL MySQL, unique jti, serta sesi baru per dependency.
- `.\venv\Scripts\python.exe -m pytest -q`: 18 passed. `pip check`, `compileall`, dan `git diff --check` berhasil.
- `README.md` menjelaskan MySQL Compose, SQLite terisolasi, dan sesi SQLModel baru per request.
