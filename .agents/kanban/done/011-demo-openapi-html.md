# 011 · Demonstrasikan perbedaan A/B di Swagger dan HTML statis

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 009, 010

**Acuan** Tugas 4 §2.3, §5.2 M3

## Titik awal

FastAPI menyediakan OpenAPI. Halaman perbandingan statis belum tersedia.

## Kriteria selesai

- [x] Sediakan contoh A/B yang dapat dicoba di Swagger tanpa login. Jelaskan cara mendapatkan JWT sintetis yang masih berlaku dari generator lokal.
- [x] Buat halaman statis dengan dua panel yang menampilkan request, hasil validasi dan status HTTP. Tunjukkan perbedaan antara membaca payload dan memverifikasinya di server.
- [x] Peragakan data awal dan nominal berubah pada kedua jalur. Hindari secret dalam browser dan gunakan jti segar agar hasil tidak tercampur replay. Sertakan aset dalam image Docker.

## Cara memeriksa

Jalankan kedua demo dari Docker. Pastikan A dapat menerima perubahan yang valid secara skema dan B menolak perubahan tanpa tanda tangan sah.

## Bukti penyelesaian

- Berkas: `src/static/demo/index.html` dan `src/static/demo/demo.js` (dilayani di `/demo/` lewat `StaticFiles` di `index.py`), deskripsi OpenAPI pada `src/Controller/TransactionController.py`, `Dockerfile` (menambahkan `generate_transaction_token.py` ke image; `src/` yang berisi aset demo sudah disalin), `tests/test_demo_page.py`.
- Swagger (`/docs`): kedua rute dapat dicoba tanpa login atau parameter autentikasi. Deskripsi rute B menjelaskan cara mendapat JWT sintetis segar dari generator lokal (`python generate_transaction_token.py`, berlaku 60 detik, jti baru); tidak ada endpoint penerbit token.
- Halaman statis: dua panel (A dan B) menampilkan request, status HTTP dan respons; menampilkan payload hasil pembacaan Base64URL dengan catatan bahwa membaca bukan memverifikasi. Demo mengirim data awal dan nominal berubah ke kedua jalur; di B payload diubah dengan header dan signature asli dipertahankan. Tidak ada secret atau kode penandatanganan di browser (diuji: tidak ada `JWT_SECRET`, HMAC, `crypto.subtle`). Setiap token dipakai sekali; halaman mengingatkan untuk membuat token baru agar tidak tercampur replay.
- Dijalankan dari Docker (image dibangun dari Dockerfile repo, Python 3.15.3 di dalam kontainer, secret acak sintetis, SQLite internal kontainer): `/demo/` → 200. Logika `demo.js` dijalankan lewat Node terhadap kontainer dengan token dari generator di kontainer: A data awal 200 (amount 10000); A nominal diubah 200 (amount 15000, diterima); B token asli 200; B payload diubah 422 `token_invalid`. Log kontainer mencatat satu penolakan `token_invalid`. Tampilan HTML di browser tidak diuji secara visual; hanya logika JavaScript dan penyajian berkas yang diverifikasi.
- Tes: `python -m pytest -q` → 111 passed, 7 skipped in 3.56s (skip = varian MySQL tanpa `TEST_MYSQL_URL`), 0 failed.
