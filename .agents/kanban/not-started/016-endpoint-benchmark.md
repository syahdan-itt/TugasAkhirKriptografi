# 016 · Sediakan tiga endpoint pembanding tanpa database

**Tahap** M4 · **PIC** Mahardika dan Syahdan

**Prasyarat** 011

**Acuan** Tugas 4 §4.1, §4.4

## Titik awal

Endpoint pembanding lama meminta klaim di body dan tidak cocok dengan desain A/B/C. Ketiga endpoint benchmark belum terdaftar.

## Kriteria selesai

- [ ] A `POST /bench/baseline` menerima body tanpa JWT dan tanpa hash.
- [ ] B `POST /bench/jwt` hanya memverifikasi satu access token.
- [ ] C `POST /bench/jwt-hash` memverifikasi dua token dan membandingkan hasil hash body. Gunakan kembali fungsi verifikasi aplikasi tanpa akses database atau konsumsi `jti` persisten.

## Cara memeriksa

Uji ketiga endpoint dengan body yang sama. Periksa tidak ada kueri database selama masing-masing request dan respons benar-benar menguji pemrosesan A/B/C.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
