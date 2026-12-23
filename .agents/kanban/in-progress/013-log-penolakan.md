# 013 · Catat alasan penolakan API

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 010, 012

**Acuan** Tugas 4 §2.1 butir 6, §4.2

## Titik awal

Belum ditemukan pencatatan penolakan pada controller maupun service.

## Kriteria selesai

- [ ] Samakan pencatatan penolakan untuk autentikasi, validasi request, token, hash tidak cocok dan pemakaian ulang `jti`.
- [x] Sertakan waktu, endpoint, status dan kategori alasan. Hindari password, secret, token utuh dan isi transaksi sensitif.

## Cara memeriksa

Gunakan penangkapan log pytest untuk memeriksa penolakan tercatat dengan alasan yang sesuai dan nilai rahasia sintetis tidak muncul.

## Bukti penyelesaian

**Berkas:** `src/core/rejection_log.py`, `index.py`, `tests/test_rejection_and_bench.py`.

**Selesai.** Handler global mencatat penolakan 4xx (logger `jeson.rejection`: waktu dari formatter, endpoint, status, kategori) dan 422 tanpa input mentah. `Rejection(status, kategori, detail)` tersedia untuk kategori `auth_failed`, `validation_failed`, `token_invalid`, `hash_mismatch`, `jti_reused`. Uji `test_rejections_logged_with_category` (caplog) lulus: kategori token/validasi/hash tercatat; token utuh, nilai rahasia sintetis dan nominal tidak muncul.

**Belum.** Kriteria pertama tetap terbuka: jalur autentikasi, `jti` ganda dan penyimpanan ada di kartu 010-012 (kontributor lain) dan belum ada. Setelah selesai, penulisnya cukup `raise Rejection(...)` (login gagal -> `auth_failed`, `jti` ulang -> `jti_reused`) lalu menambah uji log.

