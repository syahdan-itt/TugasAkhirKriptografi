# 013 · Catat penolakan pada kedua jalur

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 009, 010, 012

**Acuan** Tugas 4 §2.1 butir 4

## Titik awal

Respons validasi FastAPI dapat terjadi sebelum handler dipanggil.

## Kriteria selesai

- [x] Catat waktu, rute, status dan kategori alasan untuk skema salah, token hilang atau tidak valid, kedaluwarsa dan jti terpakai.
- [x] Hindari token utuh, secret dan body mentah di log maupun pesan kesalahan. Pastikan setiap penolakan tercatat satu kali.

## Cara memeriksa

Periksa log dengan caplog pada kegagalan validasi FastAPI dan penolakan service. Cocokkan respons dengan kategori log.

## Bukti penyelesaian

- Berkas: `src/core/rejection_log.py` (logger `jeson.rejections`), `src/core/errors.py` (pemanggilan log di handler `TransactionRejected` dan `RequestValidationError`), `tests/test_rejection_log.py`.
- Setiap penolakan memicu tepat satu baris log `rejected ts=<UTC ISO ms> route=<rute> status=422 category=<kategori>`. Karena kedua handler pengecualian adalah satu-satunya titik pencatatan, penolakan validasi FastAPI (sebelum handler rute) dan penolakan service sama-sama tercatat sekali. Kategori: `schema_invalid`, `token_missing`, `token_invalid`, `token_expired`, `transaction_expired`, `jti_reused`.
- Log hanya berisi waktu, rute, status, kategori. Token utuh, secret, dan body mentah tidak pernah diteruskan ke logger; respons 422 juga tidak memantulkan input.
- Tes: `python -m pytest -q` → `84 passed, 7 skipped` (skip = varian MySQL tanpa `TEST_MYSQL_URL`), 0 failed. `tests/test_rejection_log.py` memakai `caplog` untuk 9 kasus penolakan (A dan B), jti terpakai, memastikan sukses tidak dicatat, dan memastikan token/secret/body mentah tidak ada pada log maupun respons; kategori log dicocokkan dengan kategori respons.
