# 017 · Arahkan k6 ke skenario A, B dan C lokal

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 016

**Acuan** Tugas 4 §4.4, §5.3

## Titik awal

`test_transaction.js` menjalankan GET ke QuickPizza dengan 10 VU selama 30 detik. Kode itu belum mengukur proyek JESON.

## Kriteria selesai

- [ ] Gunakan alamat API tim yang dapat diatur. Kirim POST dengan data sintetis setara ke A/B/C, tanpa permintaan ke situs contoh.
- [ ] Pisahkan pembuatan dan pembaruan token dari sampel yang diukur. Pastikan token tetap berlaku sepanjang pengukuran.
- [ ] Sediakan variasi beban dan pengulangan. Contoh dari PDF adalah 10, 50 dan 100 VU, sekitar 60 detik per tahap. Aktifkan ringkasan p95 serta p99.

## Cara memeriksa

Jalankan uji singkat tiap skenario. Periksa status dan respons, label metrik, RPS, rata-rata, p95, p99 serta persentase error sebelum uji penuh.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
