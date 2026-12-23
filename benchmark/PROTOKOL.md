# Protokol eksperimen A/B (kartu 018)

Tujuan: membandingkan biaya pemrosesan `POST /transaction-without-jwt` (A, JSON langsung) dan `POST /transaction` (B, JWT HS256) pada mesin yang sama. Server berjalan dalam **mode benchmark** (`TRANSACTION_MODE=benchmark`): tidak ada akses database pada kedua jalur. Hasilnya tidak boleh dipakai untuk menyimpulkan biaya penyimpanan.

## Lingkungan (dicatat dari host yang dipakai)

| Item | Nilai |
|---|---|
| Host | Laptop Windows 11 Home 10.0.26300 (host tunggal untuk server dan generator beban) |
| CPU | Intel Core 7 150U, 10 core / 12 thread logis |
| RAM | 15,6 GB fisik; VM Docker Desktop melaporkan ±1,9 GB |
| Docker | Engine 29.10.2 (Docker Desktop), 12 CPU terlihat oleh VM |
| Batas sumber daya kontainer | Tidak ada (`Memory=0`, `NanoCpus=0`) |
| Image server | Dibangun dari `Dockerfile` repo: `python:3.15-slim`, Python 3.15.3 |
| Pustaka | FastAPI 0.165.2, uvicorn 0.56.0, pydantic 2.14.4, PyJWT 2.10.1 |
| Worker | 1 proses uvicorn (tanpa `--workers`, tanpa `--reload`) |
| Jaringan | Bridge Docker `jeson-net`; server dan k6 pada jaringan yang sama, bukan loopback host |
| Generator beban | k6 v2.4.0 (`grafana/k6`), kontainer pada host yang sama |
| Database | Tidak dipakai di mode benchmark; kontainer MySQL lain dihentikan selama pengukuran |

Spesifikasi host memengaruhi angka mutlak. Bandingkan hanya angka dari eksekusi pada host dan kondisi yang sama.

## Parameter

| Parameter | Nilai |
|---|---|
| Beban | 10, 50, 100 VU |
| Durasi per percobaan | 60 detik (contoh PDF §5) |
| Pemanasan | 10 detik per jalur pada 10 VU sebelum pengukuran, hasil dibuang |
| Pengulangan | 3 percobaan per kombinasi (beban × jalur) |
| Urutan | Bergantian per pengulangan: ganjil A lalu B, genap B lalu A, agar efek urutan/drift tidak sepihak |
| Jeda | 5 detik antar-percobaan, `SLEEP=0` (tanpa think time, beban maksimum per VU) |
| Ukuran payload | A ±101 byte, B ±234 byte (JSON `{"transaction":"<JWT>"}`); perbedaan ukuran bagian dari overhead |
| Data | Sintetis: `sub=rekening-k6`, `amount=10000`, jti unik, `iat/exp` segar 60 detik |
| Pembuatan token | Di luar sampel `http_req_duration` (metrik terpisah `token_build_ms`) |

## Percobaan gagal

Sebuah percobaan ditandai **tidak valid** jika `error_pct > 1` atau `check_fail_pct > 0` (status bukan 200 atau respons tidak sama dengan yang dikirim). Percobaan tidak valid tetap disimpan di data mentah, tetapi dikeluarkan dari median dan ditandai pada tabel.

## Memeriksa kesetaraan A dan B sebelum mengumpulkan data

- Image, mode, jumlah worker, jaringan, dan generator beban sama untuk kedua jalur; satu server melayani A dan B bergantian.
- Aturan data (`enforce_transaction_rules`), bentuk respons, dan tanpa database identik (uji `tests/test_benchmark_mode.py`: nol kueri SQL).
- A dan B sama-sama membangun body segar per iterasi; hanya B menandatangani.

## Reproduksi

```bash
REPEATS=3 LOADS="10 50 100" DURATION=60s WARMUP=10s PAUSE=5 bash benchmark/run-ab.sh
python benchmark/summarize.py benchmark/results/raw.jsonl > benchmark/results/ringkasan.md
```

`run-ab.sh` membangun image, membuat secret acak sementara (tidak ditulis ke berkas), menjalankan pemanasan, lalu menulis hasil mentah per percobaan ke `benchmark/results/raw.jsonl`.
