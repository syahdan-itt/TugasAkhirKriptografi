# 014 · Otomatiskan U1–U8 untuk POST /transaction

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 010, 013

**Acuan** Tugas 4 §4.3

## Titik awal

Gunakan fixture lokal dan profil JWT transaksi yang sama dengan demo.

## Kriteria selesai

- [x] U1 token valid menghasilkan 200. U2 tanpa JWT dan U3 format rusak menghasilkan 422.
- [x] U4 signature tidak valid, U5 payload berubah, U6 alg=none, U7 secret berbeda dan U8 token kedaluwarsa masing-masing menghasilkan 422.
- [x] Catat hasil aktual, log penolakan dan ketiadaan penulisan pada kasus gagal. Pisahkan kontrol A yang valid dari U2.

## Cara memeriksa

Jalankan pytest dengan ID U1–U8. Pastikan setiap kasus menguji alasan yang dituju, bukan sekadar kesalahan struktur request.

## Bukti penyelesaian

- Berkas: `tests/test_transaction_u1_u8.py` (ID kasus U1–U8, memakai fixture 008 dan log 013).
- Hasil aktual per kasus (POST /transaction): U1 token valid → 200 dan tersimpan 1 transaksi + 1 jti. U2 tanpa JWT → 422 `token_missing`. U3 format rusak → 422 `token_invalid`. U4 signature tidak valid → 422 `token_invalid`. U5 payload berubah (amount 10.000→15.000, signature asli) → 422 `token_invalid`. U6 `alg=none` → 422 `token_invalid`. U7 secret berbeda → 422 `token_invalid`. U8 kedaluwarsa → 422 `token_expired`.
- Setiap kasus tolak terlebih dahulu membuktikan dengan PyJWT langsung bahwa input memang gagal karena alasan yang dituju (`DecodeError`, `InvalidSignatureError`, `InvalidAlgorithmError`, `ExpiredSignatureError`), bukan sekadar salah struktur request. Setiap kasus juga memeriksa tepat satu log penolakan dengan kategori yang sesuai dan 0 baris di tabel `transaction` dan `used_transaction_jti`.
- Kontrol A valid (200) dipisahkan dari U2 pada `test_a_valid_plain_control_is_separate_from_u2`.
- Tes: `python -m pytest -q` → 94 passed, 7 skipped in 1.63s (skip = varian MySQL tanpa `TEST_MYSQL_URL`); `tests/test_transaction_u1_u8.py` → 10 passed.
