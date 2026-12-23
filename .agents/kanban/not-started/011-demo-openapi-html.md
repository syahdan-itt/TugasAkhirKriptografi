# 011 · Demonstrasikan perbedaan A/B di Swagger dan HTML statis

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 009, 010

**Acuan** Tugas 4 §2.3, §5.2 M3

## Titik awal

FastAPI menyediakan OpenAPI. Halaman perbandingan statis belum tersedia.

## Kriteria selesai

- [ ] Sediakan contoh A/B yang dapat dicoba di Swagger tanpa login. Jelaskan cara mendapatkan JWT sintetis yang masih berlaku dari generator lokal.
- [ ] Buat halaman statis dengan dua panel yang menampilkan request, hasil validasi dan status HTTP. Tunjukkan perbedaan antara membaca payload dan memverifikasinya di server.
- [ ] Peragakan data awal dan nominal berubah pada kedua jalur. Hindari secret dalam browser dan gunakan jti segar agar hasil tidak tercampur replay. Sertakan aset dalam image Docker.

## Cara memeriksa

Jalankan kedua demo dari Docker. Pastikan A dapat menerima perubahan yang valid secara skema dan B menolak perubahan tanpa tanda tangan sah.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
