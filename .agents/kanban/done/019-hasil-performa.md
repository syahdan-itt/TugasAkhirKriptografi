# 019 · Hitung median hasil dan overhead JWT

**Tahap** M4 · **PIC** Mahardika dan Fadella

**Prasyarat** 017, 018

**Acuan** Tugas 4 §4.4, §5.3

## Titik awal

Belum ada hasil A/B untuk aplikasi lokal.

## Kriteria selesai

- [x] Ulangi tiap kombinasi beban dan jalur beberapa kali. Simpan hasil mentah per percobaan serta jumlah sampel.
- [x] Laporkan median antarpercobaan untuk RPS, rata-rata latensi, p95, p99 dan persentase error. Nyatakan satuan dan bedakan persentil per run dari median antar-run.
- [x] Untuk metrik latensi dan beban yang sama, hitung overhead (%) = (B − A) / A × 100 dengan A > 0. Tandai run gagal atau tidak sebanding.

## Cara memeriksa

Hitung ulang satu baris dari data mentah. Sajikan tabel A/B dan jelaskan variasi hasil serta dampak ukuran request.

## Bukti penyelesaian

- Berkas: `benchmark/summarize.py`, `tests/test_summarize.py`, data mentah `benchmark/results/raw.jsonl` (18 percobaan), tabel `benchmark/results/ringkasan.md`.
- Eksperimen aktual mengikuti `benchmark/PROTOKOL.md` (`bash benchmark/run-ab.sh`): server dari Dockerfile repo dalam mode benchmark (1 worker uvicorn), k6 v2.4.0 di kontainer pada host yang sama, pemanasan 10 detik per jalur dibuang, 10/50/100 VU × 60 detik × 3 pengulangan per jalur, urutan A/B bergantian, jeda 5 detik. Seluruh 18 percobaan valid (0% error, 0 cek gagal); tidak ada yang dikeluarkan.
- Hasil (median antar-3-percobaan; persentil p95/p99 per percobaan dihitung k6, yang dilaporkan adalah median antar-percobaan; satuan ms dan req/s):

| VU | Metrik | A | B | Overhead B vs A |
|---:|---|---:|---:|---:|
| 10 | RPS | 1039,85 | 647,33 | −37,7% |
| 10 | Rata-rata | 9,39 | 15,15 | +61,3% |
| 10 | p95 | 13,07 | 20,47 | +56,6% |
| 10 | p99 | 16,25 | 25,14 | +54,7% |
| 50 | RPS | 1096,78 | 661,24 | −39,7% |
| 50 | Rata-rata | 45,35 | 75,29 | +66,0% |
| 50 | p95 | 57,48 | 97,92 | +70,3% |
| 50 | p99 | 73,66 | 139,18 | +88,9% |
| 100 | RPS | 982,32 | 619,26 | −37,0% |
| 100 | Rata-rata | 101,48 | 161,03 | +58,7% |
| 100 | p95 | 130,55 | 211,49 | +62,0% |
| 100 | p99 | 176,88 | 262,83 | +48,6% |

  Error 0,00% pada semua kombinasi. Overhead (%) = (B − A) / A × 100 dengan A > 0 (untuk RPS bernilai negatif karena throughput B lebih rendah).
- Hitung ulang satu baris dari data mentah: 10 VU, rata-rata latensi. A = 9,43; 9,39; 9,28 → median 9,39. B = 15,15; 15,06; 15,18 → median 15,15. (15,15 − 9,39) / 9,39 × 100 = 61,3%, sama dengan tabel.
- Variasi dan batasan: A dan B sama-sama berada di host laptop yang juga menjalankan k6, sehingga angka mutlak hanya berlaku untuk host ini. Antar-percobaan relatif stabil, kecuali p99 pada 100 VU yang berayun (satu percobaan B memiliki p95 358,97 ms vs 201–211 ms pada dua lainnya, sehingga median p99 B lebih rendah dari rata-rata sampel). Karena server memakai 1 worker, RPS mencerminkan kapasitas satu proses pada beban tertutup (tanpa think time), bukan perkiraan kapasitas produksi. Overhead mencakup tidak hanya HMAC-SHA256 tetapi juga ukuran request (±234 vs ±101 byte), decode JWT, dan validasi klaim; angka ini tidak memisahkan komponen-komponen tersebut. Hasil tidak menyatakan biaya penyimpanan (mode benchmark tanpa database).
- Tes: `python -m pytest -q` → 116 passed, 7 skipped in 2.41s (skip = varian MySQL tanpa `TEST_MYSQL_URL`); `tests/test_summarize.py` memeriksa rumus overhead, median antar-percobaan, penandaan percobaan gagal, dan A ≤ 0.
