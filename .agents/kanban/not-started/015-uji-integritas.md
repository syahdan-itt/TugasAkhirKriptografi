# 015 · Otomatiskan U9–U11 dan kontrol transaksi valid

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 012, 013

**Acuan** Tugas 4 §4.3

## Titik awal

Belum ada pengujian integritas body dan pemakaian ulang token transaksi.

## Kriteria selesai

- [ ] Sertakan kontrol transaksi valid yang berhasil disimpan tepat sekali.
- [ ] U9 untuk nominal berbeda dan U10 untuk pengirim atau penerima berbeda harus ditolak karena hash tidak cocok. Periksa keduanya tanpa ada penambahan transaksi.
- [ ] U11 mengharapkan pemakaian pertama sukses dan kedua ditolak. Periksa jumlah baris dan log penolakan.

## Cara memeriksa

Jalankan pytest dua kali dengan kondisi awal bersih. Catat status aktual dan alasan. PDF tidak menentukan kode HTTP khusus untuk U9–U11.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
