# 009 · Implementasikan A · plain JSON

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 004, 008

**Acuan** Tugas 4 §2.1, §4.1, §5.2

## Titik awal

Belum ada `POST /transaction-without-jwt`.

## Kriteria selesai

- [x] Terima JSON langsung tanpa token atau verifikasi kriptografis. Terapkan aturan skema dan bisnis yang sama dengan B.
- [x] Kembalikan 200 untuk input valid dan 422 untuk skema salah. Batasi jalur ini untuk demo dan eksperimen, tanpa efek pada transaksi riil.
- [x] Tunjukkan bahwa nominal lain yang tetap valid secara skema juga diterima. Catat bahwa A tidak dapat membuktikan keutuhan data asal.

## Cara memeriksa

Uji nilai valid, nominal berubah tetapi positif, atribut hilang dan tipe salah. Pastikan jalur A tidak memanggil pemeriksa JWT.

## Bukti penyelesaian

- Berkas: `src/Controller/TransactionController.py` (rute A), `src/Services/TransactionService.py` (aturan bersama + `process_plain_transaction`), `src/Responses/TransactionResponse.py`, `src/core/errors.py` (422 seragam tanpa mengembalikan input), `index.py`, `tests/test_plain_json.py`. `tests/test_transaction_contract.py` disesuaikan: asersi 501 untuk A dihapus karena A kini berfungsi.
- Jalur A hanya memakai skema `TransactionRequest` dan `enforce_transaction_rules` (kedaluwarsa, iat di masa depan, masa berlaku maksimal 60 detik) — aturan yang sama dipakai B di kartu 010. Tidak ada token atau verifikasi kriptografis; respons `{"status":"accepted","transaction":{...}}`.
- Tes: `python -m pytest -q` → `52 passed`, 0 failed, 0 skipped. `tests/test_plain_json.py` mencakup nilai valid (200), nominal diubah tetap positif (200, A tidak dapat membuktikan keutuhan), atribut hilang (5 kasus), tipe/nilai salah (7 kasus), atribut ekstra, payload kedaluwarsa, body error tidak memantulkan input, dan jalur A tidak memanggil verifier JWT (verifier dan `jwt.decode` diganti penjebak yang gagal bila dipanggil).
- Catatan: A tidak menyimpan apa pun ke database (kontrol sintetis tanpa transaksi riil).
