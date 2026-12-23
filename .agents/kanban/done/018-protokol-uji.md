# 018 · Dokumentasikan lingkungan dan protokol eksperimen

**Tahap** M4 · **PIC** Sirojul dan Mahardika

**Prasyarat** 005

**Acuan** Tugas 4 §2.3, §4.4, §5.3

## Titik awal

Docker membantu menyamakan konfigurasi. Spesifikasi host tetap memengaruhi pengukuran.

## Kriteria selesai

- [x] Catat CPU, RAM, OS, versi Python, k6, image, batas sumber daya Docker, jumlah worker, jaringan dan lokasi generator beban.
- [x] Gunakan host yang sama. Tetapkan pemanasan, urutan A/B, jumlah pengulangan, ukuran payload, jeda dan cara menandai percobaan gagal.

## Cara memeriksa

Simpan perintah reproduksi dan tabel konfigurasi. Periksa kesetaraan kondisi A dan B sebelum mengumpulkan data.

## Bukti penyelesaian

- Berkas: `benchmark/PROTOKOL.md` (tabel konfigurasi dan parameter), `benchmark/run-ab.sh` (perintah reproduksi).
- Spesifikasi dicatat dari host aktual (PowerShell/Docker): CPU Intel Core 7 150U (10 core/12 thread), RAM 15,6 GB, Windows 11 10.0.26300, Docker Engine 29.10.2 (VM Docker Desktop ±1,9 GB, 12 CPU), kontainer tanpa batas CPU/memori, Python 3.15.3, FastAPI 0.165.2, uvicorn 0.56.0 (1 worker), PyJWT 2.10.1, k6 v2.4.0, jaringan bridge `jeson-net`, generator beban k6 di host yang sama.
- Parameter ditetapkan: pemanasan 10 detik per jalur (dibuang), beban 10/50/100 VU, 60 detik, 3 pengulangan per kombinasi, urutan A/B bergantian, jeda 5 detik, payload ±101 byte (A) dan ±234 byte (B), aturan penandaan percobaan gagal (error > 1% atau ada cek gagal).
- Kesetaraan A/B diperiksa sebelum pengumpulan data: server, mode (nol kueri SQL, diuji di `tests/test_benchmark_mode.py`), validasi bisnis, bentuk respons dan jaringan sama; uji asap 5 VU × 5 detik A dan B sama-sama 0% error (kartu 017).
