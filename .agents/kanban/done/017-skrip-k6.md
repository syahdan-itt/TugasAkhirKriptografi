# 017 · Ukur A dan B dengan k6 lokal

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 016

**Acuan** Tugas 4 §4.4, §5.1–5.3

## Titik awal

`test_transaction.js` masih mengirim GET ke QuickPizza.

## Kriteria selesai

- [x] Ganti target dengan dua POST ke API lokal. Beri label A/B dan periksa status serta respons. Gunakan data logis setara.
- [x] Siapkan JWT valid di luar sampel latensi, perbarui sebelum kedaluwarsa dan gunakan jti unik. Pisahkan waktu pembuatan token dari waktu pemrosesan request.
- [x] Sediakan parameter VU, durasi dan pengulangan. Contoh PDF menggunakan 10, 50, 100 VU sekitar 60 detik per tahap. Keluarkan RPS, rata-rata, p95, p99 dan persentase error.

## Cara memeriksa

Uji singkat setiap jalur. Pastikan tidak ada trafik ke situs contoh dan hasil tidak tercampur dengan permintaan persiapan.

## Bukti penyelesaian

- Berkas: `test_transaction.js` (ditulis ulang; target QuickPizza dihapus, hanya mengakses `BASE_URL`).
- Satu jalur per eksekusi: `TARGET=a` → `POST /transaction-without-jwt`, `TARGET=b` → `POST /transaction`; tag `target` A/B. Data logis setara (sub, amount 10.000, jti unik `k6-<run>-<vu>-<iter>`, iat/exp segar 60 detik). Cek status 200 serta respons `accepted` dengan jti dan amount yang sama.
- Pembuatan/penandatanganan JWT (HS256 lewat `k6/crypto`) terjadi di dalam iterasi tetapi sebelum permintaan HTTP, sehingga `http_req_duration` tidak memuatnya; waktu pembuatan dicatat terpisah pada metrik `token_build_ms` (A dan B sama-sama membangun body segar per iterasi). Token selalu baru, sehingga tidak ada risiko kedaluwarsa atau jti ganda.
- Parameter: `TARGET`, `VUS` (10/50/100 sesuai contoh PDF), `DURATION` (contoh 60s), `BASE_URL`, `SLEEP`, `JWT_SECRET` (hanya B, dari environment), `SUMMARY_FILE`. Ringkasan satu baris `HASIL {...}` berisi RPS, rata-rata, p95, p99, persentase error dan persentase cek gagal.
- Uji singkat aktual (k6 v2.4.0 via `grafana/k6` Docker; server dari Dockerfile repo, `TRANSACTION_MODE=benchmark`, secret acak sintetis; 5 VU × 5 detik, ini hanya uji asap, **bukan data benchmark**): A → 4.710 request, 0% error, 0% cek gagal; B → 2.824 request, 0% error, 0% cek gagal. Log server tidak memuat penolakan, dan tidak ada trafik ke situs lain. Angka performa dari uji asap tidak dilaporkan sebagai hasil.
- Catatan lingkungan: di host ini volume bind `D:` ke kontainer k6 tidak menampilkan berkas (k6 menggantung tanpa keluaran), sehingga skrip dijalankan lewat stdin: `docker run --rm -i --network <net> -e TARGET=a ... grafana/k6 run - < test_transaction.js`.
