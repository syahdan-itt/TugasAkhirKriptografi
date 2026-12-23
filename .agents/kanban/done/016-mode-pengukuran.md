# 016 · Pisahkan pengukuran A/B dari penyimpanan

**Tahap** M4 · **PIC** Syahdan dan Mahardika

**Prasyarat** 009, 010, 012

**Acuan** Tugas 4 §4.4, §5.1

## Titik awal

Tujuan pengukuran adalah biaya pemrosesan dua representasi request.

## Kriteria selesai

- [x] Gunakan dua rute yang sama dalam konfigurasi benchmark terisolasi. Pilih mode di konfigurasi server saat startup, tanpa sakelar dari klien.
- [x] Samakan validasi bisnis, bentuk respons dan kondisi server. A memproses JSON, B memverifikasi JWT. Nonaktifkan akses database pada keduanya selama pengukuran.
- [x] Dokumentasikan bahwa uji jti persisten berjalan di mode fungsional. Jangan gunakan hasil benchmark untuk menyimpulkan biaya penyimpanan.

## Cara memeriksa

Periksa nol kueri SQL per request di kedua jalur dan pastikan B tetap menolak JWT tidak sah. Ulangi U11 di mode fungsional.

## Bukti penyelesaian

- Berkas: `src/core/config.py` (`TRANSACTION_MODE`), `index.py` (lifespan), `src/Controller/TransactionController.py` (dependensi sesi), `src/Services/TransactionService.py`, `tests/test_benchmark_mode.py`.
- Mode dipilih lewat environment server saat startup: `TRANSACTION_MODE=functional` (default) atau `benchmark`. Nilai tidak valid menghentikan startup. Rute tetap sama (`POST /transaction-without-jwt`, `POST /transaction`); klien tidak punya sakelar (header/query `mode` diabaikan, diuji). Di mode benchmark `init_db` tidak dipanggil, dependensi sesi mengembalikan `None`, dan kedua jalur tidak membuka sesi database.
- Kesetaraan: validasi bisnis (`enforce_transaction_rules`), bentuk respons dan penanganan error identik di kedua jalur; A memproses JSON, B memverifikasi JWT HS256. B tetap menolak token tidak sah di mode benchmark (diubah, rusak, hilang → 422).
- Bukti nol kueri: tes memasang listener `before_cursor_execute` pada engine dan membuat `database.get_session` gagal bila dipanggil; setelah request A dan B valid serta B ditolak, daftar statement SQL kosong (0 kueri per request).
- Uji jti persisten (U11) tetap berjalan di mode fungsional (`tests/test_integrity_comparison.py`, `tests/test_transaction_storage.py`, juga di MySQL). Hasil benchmark tidak boleh dipakai menyimpulkan biaya penyimpanan, karena mode benchmark tidak menyimpan apa pun.
- Tes: SQLite `python -m pytest -q` → 108 passed, 7 skipped in 1.86s; dengan MySQL sementara → 115 passed in 4.39s. 0 failed.
