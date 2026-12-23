# 007 · Lengkapi penerbitan dan verifikasi JWT

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 003, 005

**Acuan** Tugas 4 §2.1–2.3, §3, §4.1

## Titik awal

`JWTService.py` membuat tanda tangan HMAC secara manual. `verify_token` memeriksa `exp` hanya bila ada. Header tidak divalidasi dan klaim wajib belum dibedakan menurut fungsi token.

## Kriteria selesai

- [ ] Gunakan PyJWT sesuai rancangan atau catat alasan memilih alternatif yang disebut PDF. Tetapkan HS256 pada sisi server. Gunakan secret acak minimal 256 bit dari environment dan periksa konfigurasi saat mulai.
- [ ] Wajibkan `sub`, `role`, `iat`, `exp`, `jti` untuk access token berumur pendek. Untuk token transaksi wajibkan `tx_hash`, `jti` dan `exp` sekitar 60 detik.
- [ ] Tolak token tanpa tanda tangan yang sah, salah algoritma, klaim wajib hilang atau kedaluwarsa. Bedakan kedua jenis token agar tidak tertukar.

## Cara memeriksa

Uji fungsi dengan token sintetis, jam terkontrol dan konfigurasi uji. Pastikan klaim wajib dicek dan penolakan dapat dipetakan ke respons serta log.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
