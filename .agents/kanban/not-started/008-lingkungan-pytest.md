# 008 · Siapkan fixture A/B dan data sintetis

**Tahap** M3 · **PIC** Mahardika

**Prasyarat** 004, 005

**Acuan** Tugas 4 §2.2–2.3, §5.1

## Titik awal

Belum ada suite pytest di main.

## Kriteria selesai

- [ ] Gunakan pytest dan klien FastAPI dengan secret sementara dan database terisolasi. Pastikan startup tidak mengakses data tim.
- [ ] Sediakan pembuat transaksi sintetis yang dapat diulang dengan waktu terkontrol. Gunakan data logis setara untuk A dan B serta jti baru untuk tiap transaksi independen.

## Cara memeriksa

Jalankan python -m pytest dua kali. Pastikan tidak ada ketergantungan pada .env tim, akun atau database produksi.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
