# 007 · Lengkapi penerbitan dan verifikasi JWT

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 003, 005

**Acuan** Tugas 4 §2.1–2.3, §3, §4.1

## Titik awal

`JWTService.py` membuat tanda tangan HMAC secara manual. `verify_token` memeriksa `exp` hanya bila ada. Header tidak divalidasi dan klaim wajib belum dibedakan menurut fungsi token.

## Kriteria selesai

- [x] Gunakan PyJWT sesuai rancangan atau catat alasan memilih alternatif yang disebut PDF. Tetapkan HS256 pada sisi server. Gunakan secret acak minimal 256 bit dari environment dan periksa konfigurasi saat mulai.
- [x] Wajibkan `sub`, `role`, `iat`, `exp`, `jti` untuk access token berumur pendek. Untuk token transaksi wajibkan `tx_hash`, `jti` dan `exp` sekitar 60 detik.
- [x] Tolak token tanpa tanda tangan yang sah, salah algoritma, klaim wajib hilang atau kedaluwarsa. Bedakan kedua jenis token agar tidak tertukar.

## Cara memeriksa

Uji fungsi dengan token sintetis, jam terkontrol dan konfigurasi uji. Pastikan klaim wajib dicek dan penolakan dapat dipetakan ke respons serta log.

## Bukti penyelesaian

**Berkas:** `src/Services/Cryptograph/JWTService.py`, `index.py`, `requirements.txt`.

**Uji:** access token HS256 dengan klaim wajib dan token transaksi 60 detik berhasil dibuat/diverifikasi. Token tanpa klaim, expired, salah secret, `alg=none`, format rusak, dan tipe token tertukar ditolak. Startup menolak secret di bawah 32 byte; startup Docker dengan secret uji berhasil. Kegagalan verifikasi diberikan sebagai `TokenValidationError` agar pemetaan penolakan konsisten; pencatatan log endpoint tetap berada di luar lingkup kartu aktif ini.
