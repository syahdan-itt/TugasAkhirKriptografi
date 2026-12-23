# 012 · Simpan transaksi valid dan cegah pemakaian ulang jti

**Tahap** M3 · **PIC** Sirojul dan Syahdan

**Prasyarat** 006, 010

**Acuan** Tugas 4 §1.1, §2.1, §4.3 U11

## Titik awal

Tabel jti sudah ada. Service penyimpanan masih berupa placeholder.

## Kriteria selesai

- [ ] Dalam mode fungsional B, simpan transaksi dan jti unik secara atomik hanya setelah validasi berhasil.
- [ ] Tolak penggunaan kedua termasuk saat permintaan bersamaan. Catat penolakan tanpa menambah transaksi. Pulihkan kedua tabel jika salah satu penulisan gagal.
- [ ] Pisahkan penyimpanan dari verifikasi agar pengukuran 016 dapat berjalan tanpa database.

## Cara memeriksa

Uji satu transaksi valid, duplikasi, dua pengiriman bersamaan dan kegagalan tulis. Verifikasi jumlah baris di kedua tabel dan ulangi uji integrasi di MySQL.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
