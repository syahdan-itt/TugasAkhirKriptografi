# 003 · Uji fungsi dasar Base64URL dan tanda tangan HS256

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 001

**Acuan** Tugas 4 §3

## Hasil

`src/Services/JSONService.py` menyediakan encode/decode JSON. `src/Services/Cryptograph/JWTService.py` memuat secret dari environment dan menyediakan fungsi tanda tangan serta pembandingan dengan `hmac.compare_digest`.

## Kriteria selesai

- [x] Contoh JSON yang dienkode lalu didekode menghasilkan data awal.
- [x] Token yang dibuat dari klaim sintetis valid dapat dibaca kembali oleh helper yang sama.

## Bukti

Dua uji putar balik dengan secret sementara menghasilkan `True`. Uji ini hanya mencakup input valid. Kebijakan verifikasi dan integrasi endpoint ada di 007 dan 010.
