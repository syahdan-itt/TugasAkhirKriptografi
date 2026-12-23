# 009 · Implementasikan A · plain JSON

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 004, 008

**Acuan** Tugas 4 §2.1, §4.1, §5.2

## Titik awal

Belum ada `POST /transaction-without-jwt`.

## Kriteria selesai

- [ ] Terima JSON langsung tanpa token atau verifikasi kriptografis. Terapkan aturan skema dan bisnis yang sama dengan B.
- [ ] Kembalikan 200 untuk input valid dan 422 untuk skema salah. Batasi jalur ini untuk demo dan eksperimen, tanpa efek pada transaksi riil.
- [ ] Tunjukkan bahwa nominal lain yang tetap valid secara skema juga diterima. Catat bahwa A tidak dapat membuktikan keutuhan data asal.

## Cara memeriksa

Uji nilai valid, nominal berubah tetapi positif, atribut hilang dan tipe salah. Pastikan jalur A tidak memanggil pemeriksa JWT.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
