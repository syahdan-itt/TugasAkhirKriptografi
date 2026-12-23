# 003 · Periksa helper Base64URL dan HS256 yang tersedia

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 001

**Acuan** Tugas 4 §2.2, §5.1

## Hasil

`src/Services/JSONService.py` menangani Base64URL dan `src/Services/Cryptograph/JWTService.py` menggunakan PyJWT.

## Kriteria selesai

- [x] Periksa encode dan decode JSON sederhana.
- [x] Periksa pembuatan dan verifikasi token sintetis pada helper lama.

## Bukti

Kedua pemeriksaan di venv menghasilkan True dengan secret sementara. Pengujian kontrak baru dilakukan melalui 007 dan 014.
