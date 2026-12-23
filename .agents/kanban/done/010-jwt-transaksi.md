# 010 · Implementasikan B · JWT transaksi HS256

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 007, 008

**Acuan** Tugas 4 §2.1, §4.1, §4.3

## Titik awal

`TransactionService.py` masih melempar NotImplementedError.

## Kriteria selesai

- [x] Terima tepat satu JWT pada POST `/transaction`. Verifikasi lewat service 007, lalu validasi hasilnya dengan skema yang sama seperti A.
- [x] Petakan token hilang, salah format, tidak valid atau kedaluwarsa ke 422. Jangan meneruskan input yang ditolak ke database.
- [x] Sediakan hasil verifikasi untuk penyimpanan 012. U1 menghasilkan 200, dengan struktur respons yang setara A.

## Cara memeriksa

Uji B valid dan tanpa token. Bandingkan nilai transaksi dengan A, tanpa mengembalikan token mentah. Uji penyimpanan lengkap pada 012.

## Bukti penyelesaian

- Berkas: `src/Services/TransactionService.py` (`verify_jwt_transaction`, `process_jwt_transaction`), `src/Controller/TransactionController.py` (rute B), `src/core/errors.py` (token hilang → kategori `token_missing`), `src/Services/Cryptograph/JWTService.py` (tambahan kecil `TokenExpiredError` turunan `TokenValidationError` agar kedaluwarsa dapat dibedakan; perilaku 007 tidak berubah), `tests/test_jwt_transaction.py`. Asersi 501 yang usang di `tests/test_transaction_contract.py` dihapus.
- B memverifikasi lewat service 007 (`verify_transaction_token`, HS256), lalu menerapkan `enforce_transaction_rules` yang sama dengan A. Hasil verifikasi menjadi satu-satunya sumber data; fungsi `verify_jwt_transaction` dipisah dari penyimpanan untuk kartu 012.
- Pemetaan 422: token hilang/kosong → `token_missing`; format rusak, tanda tangan/secret salah, payload diubah → `token_invalid`; kedaluwarsa → `token_expired`; field ekstra → `schema_invalid`. Respons tidak memuat token mentah dan tidak memantulkan input.
- Tes: `python -m pytest -q` → `65 passed`, 0 failed, 0 skipped. Respons B valid setara A (`{"status":"accepted","transaction":{...}}`, 5 kunci yang sama). Input tertolak tidak menulis ke tabel `transaction`. Penyimpanan lengkap dibuktikan pada 012.
