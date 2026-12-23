# 004 · Selaraskan rute dan skema transaksi

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 002

**Acuan** Tugas 4 §2.1, §4.1–4.2

## Titik awal

Cek `src/Controller/TransactionController.py`, `src/Requests/` dan `src/Services/TransactionService.py`. Prefix dan nama rute tersambung tanpa pemisah. Request JWT hanya berisi `transaction`. Request lain memakai `StringConstraints` sebagai tipe `sub` dan `jti`. Controller mengirim satu argumen ke fungsi yang menerima nol.

## Kriteria selesai

- [x] Tetapkan `POST /transactions/prepare` dan `POST /transactions`. Gunakan satu skema body untuk pengirim, penerima dan nominal rupiah bulat. Contoh nama yang diusulkan adalah `sender`, `recipient`, `amount`.
- [x] Pisahkan data bisnis dari klaim JWT. Dokumentasikan cara mengirim access token dan token transaksi serta samakan parameter controller dan service. Hapus rute gabungan yang salah. Endpoint pembanding masuk kartu 016.
- [x] Perbarui contoh request dengan JSON valid di dokumentasi. Dua contoh lokal `transaction-*.json` memuat teks di luar JSON dan diabaikan Git.

## Cara memeriksa

Periksa `app.openapi()['paths']`, uji penerimaan body sintetis dan penolakan tipe nominal yang keliru. Pastikan operasi yang belum menyimpan data tidak melaporkan sukses kosong.

## Bukti penyelesaian

**Berkas:** `src/Controller/TransactionController.py`, `src/Requests/TransactionRequest.py` (menggantikan DTO JWT lama), `src/Services/TransactionService.py`, `README.md`, kedua `transaction-*.json`, `.gitignore`.

**Uji:** `app.openapi()['paths']` berisi `/transactions/prepare` dan `/transactions`; request schema menerima integer dan menolak float/string/bool. `TestClient` mendapat HTTP 501 untuk operasi yang belum diimplementasikan; body rusak mendapat 422. Kedua contoh berhasil di-parse sebagai JSON. Rute prepare dan simpan sengaja belum menjalankan alur bisnis sampai kartu-kartu berikutnya.
