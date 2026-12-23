# 004 · Selaraskan rute dan skema transaksi

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 002

**Acuan** Tugas 4 §2.1, §4.1–4.2

## Titik awal

Cek `src/Controller/TransactionController.py`, `src/Requests/` dan `src/Services/TransactionService.py`. Prefix dan nama rute tersambung tanpa pemisah. Request JWT hanya berisi `transaction`. Request lain memakai `StringConstraints` sebagai tipe `sub` dan `jti`. Controller mengirim satu argumen ke fungsi yang menerima nol.

## Kriteria selesai

- [ ] Tetapkan `POST /transactions/prepare` dan `POST /transactions`. Gunakan satu skema body untuk pengirim, penerima dan nominal rupiah bulat. Contoh nama yang diusulkan adalah `sender`, `recipient`, `amount`.
- [ ] Pisahkan data bisnis dari klaim JWT. Dokumentasikan cara mengirim access token dan token transaksi serta samakan parameter controller dan service. Hapus rute gabungan yang salah. Endpoint pembanding masuk kartu 016.
- [ ] Perbarui contoh request dengan JSON valid di dokumentasi. Dua contoh lokal `transaction-*.json` memuat teks di luar JSON dan diabaikan Git.

## Cara memeriksa

Periksa `app.openapi()['paths']`, uji penerimaan body sintetis dan penolakan tipe nominal yang keliru. Pastikan operasi yang belum menyimpan data tidak melaporkan sukses kosong.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
