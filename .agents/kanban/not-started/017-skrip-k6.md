# 017 · Ukur A dan B dengan k6 lokal

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 016

**Acuan** Tugas 4 §4.4, §5.1–5.3

## Titik awal

`test_transaction.js` masih mengirim GET ke QuickPizza.

## Kriteria selesai

- [ ] Ganti target dengan dua POST ke API lokal. Beri label A/B dan periksa status serta respons. Gunakan data logis setara.
- [ ] Siapkan JWT valid di luar sampel latensi, perbarui sebelum kedaluwarsa dan gunakan jti unik. Pisahkan waktu pembuatan token dari waktu pemrosesan request.
- [ ] Sediakan parameter VU, durasi dan pengulangan. Contoh PDF menggunakan 10, 50, 100 VU sekitar 60 detik per tahap. Keluarkan RPS, rata-rata, p95, p99 dan persentase error.

## Cara memeriksa

Uji singkat setiap jalur. Pastikan tidak ada trafik ke situs contoh dan hasil tidak tercampur dengan permintaan persiapan.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
