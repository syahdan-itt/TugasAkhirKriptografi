# 012 · Simpan transaksi valid dan cegah pemakaian ulang jti

**Tahap** M3 · **PIC** Sirojul dan Syahdan

**Prasyarat** 006, 010

**Acuan** Tugas 4 §1.1, §2.1, §4.3 U11

## Titik awal

Tabel jti sudah ada. Service penyimpanan masih berupa placeholder.

## Kriteria selesai

- [x] Dalam mode fungsional B, simpan transaksi dan jti unik secara atomik hanya setelah validasi berhasil.
- [x] Tolak penggunaan kedua termasuk saat permintaan bersamaan. Catat penolakan tanpa menambah transaksi. Pulihkan kedua tabel jika salah satu penulisan gagal.
- [x] Pisahkan penyimpanan dari verifikasi agar pengukuran 016 dapat berjalan tanpa database.

## Cara memeriksa

Uji satu transaksi valid, duplikasi, dua pengiriman bersamaan dan kegagalan tulis. Verifikasi jumlah baris di kedua tabel dan ulangi uji integrasi di MySQL.

## Bukti penyelesaian

- Berkas: `src/Services/TransactionService.py` (`store_transaction`, `process_jwt_transaction(token, session)`), `src/Controller/TransactionController.py` (B memakai `Depends(get_transaction_session)`; rute A/B kini `def` sinkron agar kedua jalur diproses dengan cara yang sama), `tests/test_transaction_storage.py`.
- Transaksi dan jti ditulis dalam satu transaksi database (`commit` tunggal), hanya setelah verifikasi berhasil. Keunikan ditegakkan database (primary key `used_transaction_jti.jti` dan indeks unik `transaction.jti`), sehingga pemakaian ganda termasuk yang bersamaan ditolak `jti_reused` (422) tanpa baris baru. Kegagalan tulis → `rollback`, kedua tabel kembali 0 baris, respons 500, dan percobaan ulang token yang sama berhasil.
- Verifikasi (`verify_jwt_transaction`) dipisah dari penyimpanan (`store_transaction`) sehingga kartu 016 dapat melewati database.
- Tes SQLite (file sementara): `python -m pytest -q` → `72 passed, 7 skipped` (7 skip = varian MySQL tanpa `TEST_MYSQL_URL`).
- Tes MySQL 8.4 (kontainer Docker sementara `jeson-test-mysql`, database `jeson_test`, kredensial acak sintetis, bukan database tim): `TEST_MYSQL_URL=... python -m pytest -q` → `79 passed`, 0 skipped. Kasus: satu transaksi valid (1 baris di kedua tabel, lima nilai sama setelah dibaca), duplikasi, 8 pengiriman bersamaan (tepat 1 sukses, 7 `jti_reused`), kegagalan tulis, A tidak menulis, input tertolak tidak menulis.
