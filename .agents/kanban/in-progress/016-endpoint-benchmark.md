# 016 · Sediakan tiga endpoint pembanding tanpa database

**Tahap** M4 · **PIC** Mahardika dan Syahdan

**Prasyarat** 011

**Acuan** Tugas 4 §4.1, §4.4

## Titik awal

Endpoint pembanding lama meminta klaim di body dan tidak cocok dengan desain A/B/C. Ketiga endpoint benchmark belum terdaftar.

## Kriteria selesai

- [x] A `POST /bench/baseline` menerima body tanpa JWT dan tanpa hash.
- [x] B `POST /bench/jwt` hanya memverifikasi satu access token.
- [x] C `POST /bench/jwt-hash` memverifikasi dua token dan membandingkan hasil hash body. Gunakan kembali fungsi verifikasi aplikasi tanpa akses database atau konsumsi `jti` persisten.

## Cara memeriksa

Uji ketiga endpoint dengan body yang sama. Periksa tidak ada kueri database selama masing-masing request dan respons benar-benar menguji pemrosesan A/B/C.

## Bukti penyelesaian

**Berkas:** `src/Controller/BenchController.py`, `src/Services/BenchService.py`, `index.py`, `tests/test_rejection_and_bench.py`.

**Uji:** `venv\Scripts\python.exe -m pytest -q` -> 7 passed. Ketiga endpoint diuji dengan body sama; hitungan kueri SQLAlchemy (`before_cursor_execute`) tetap 0 pada A, B, C. B menolak tanpa token (401). C menerima dua token valid, menolak body berbeda (400, `hash_mismatch`) dan menerima token transaksi sama berulang (tidak ada konsumsi `jti`). Verifikasi memakai ulang `verify_access_token` dan `verify_transaction_token`.

**Status.** Seluruh kriteria terbukti; tetap in-progress hanya karena validator mensyaratkan 011 done sebelum 016 boleh dipindah.

**Catatan.** Prasyarat 011 belum done; hash kanonik sementara ada di `BenchService.canonical_hash` (JSON kunci terurut, tanpa spasi, SHA-256). Jika 011 mendefinisikan hash berbeda, satukan; `test_k6_canonical_string_matches_service` menjaga kesesuaian k6.

