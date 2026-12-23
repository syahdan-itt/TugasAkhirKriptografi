# 002 · Siapkan kerangka FastAPI dan konfigurasi Docker

**Tahap** M3 · **PIC** Sirojul

**Prasyarat** 001

**Acuan** Tugas 4 §2.3, §5.1

## Hasil

`index.py` membuat aplikasi FastAPI, memasang router dan memanggil `init_db()` dalam lifespan. Ada `Dockerfile`, `docker-compose.yaml`, `.env.example` dan petunjuk di `README.md`.

## Kriteria selesai

- [x] Aplikasi dapat diimpor dan skema OpenAPI dapat dibaca.
- [x] Konfigurasi Compose untuk API dan MySQL lolos validasi.

## Bukti

`app.openapi()` menampilkan tiga path termasuk `/`. `docker compose config --quiet` selesai dengan kode 0. Build image dan koneksi MySQL belum diuji.
