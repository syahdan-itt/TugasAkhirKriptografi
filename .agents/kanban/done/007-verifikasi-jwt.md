# 007 · Terbitkan dan verifikasi JWT transaksi lima klaim

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 003, 004, 005

**Acuan** Tugas 4 §1.1, §2.1–2.3, §3, §4.3

## Titik awal

`JWTService.py` sudah membatasi algoritma HS256 dan memeriksa panjang secret, tetapi token transaksi lama berisi token_type dan tx_hash tanpa sub atau amount.

## Kriteria selesai

- [x] Gunakan pustaka JWT untuk menandatangani lima atribut. Siapkan generator lokal tepercaya untuk data demo dan uji, tanpa endpoint penerbit token publik.
- [x] Batasi algoritma pada HS256. Verifikasi MAC, klaim wajib, tipe, iat dan exp sebelum memakai data. Gunakan jti unik, masa pendek (usulan 60 detik) dan kunci acak minimal 256 bit dari environment.
- [x] Hapus kebutuhan access token dan role dari alur aktif. Jangan berikan secret ke HTML. Gunakan hasil verifikasi sebagai satu-satunya sumber transaksi B.

## Cara memeriksa

Uji token sintetis valid, klaim hilang, waktu tidak konsisten dan kedaluwarsa. Pastikan nilai hasil verifikasi sama dengan objek sumber dan konfigurasi kunci tidak memadai ditolak.

## Bukti penyelesaian

- `JWTService.py` hanya menyediakan pembuatan/verifikasi JWT transaksi HS256. Pembuatan menghasilkan tepat `sub`, `jti`, `iat`, `exp`, `amount`, dengan UUID4 dan masa 60 detik. Secret wajib berasal dari environment/`.env` dan minimal 32 byte UTF-8.
- Verifikasi memeriksa signature HS256, klaim wajib, expiry, issued-at, kontrak tipe/batas lima atribut, klaim tambahan, urutan waktu, dan durasi maksimal. Hasilnya `TransactionRequest` tervalidasi, bukan payload mentah.
- `generate_transaction_token.py` menghasilkan transaksi demo sintetis secara lokal; tidak ada endpoint penerbit JWT. Pencarian file HTML tidak menemukan `JWT_SECRET`.
- `.\venv\Scripts\python.exe -m pytest tests\test_jwt_service.py -q`: 9 passed. Generator lokal dijalankan dengan secret sintetis dan token hasilnya berhasil diverifikasi tanpa menampilkan token/secret.
- `.\venv\Scripts\python.exe -m pytest -q`: 27 passed; `pip check`, `compileall`, dan diagnostik Pylance pada service/generator/test bersih. Pylance memeriksa keenam call site dan semuanya kompatibel.
- Endpoint B tetap HTTP 501 sampai task endpoint berikutnya sesuai urutan Kanban; task ini menyediakan verifier yang mengembalikan satu-satunya model tervalidasi untuk konsumsi endpoint tersebut.
