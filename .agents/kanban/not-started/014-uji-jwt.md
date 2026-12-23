# 014 · Otomatiskan U1–U8 untuk POST /transaction

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 010, 013

**Acuan** Tugas 4 §4.3

## Titik awal

Gunakan fixture lokal dan profil JWT transaksi yang sama dengan demo.

## Kriteria selesai

- [ ] U1 token valid menghasilkan 200. U2 tanpa JWT dan U3 format rusak menghasilkan 422.
- [ ] U4 signature tidak valid, U5 payload berubah, U6 alg=none, U7 secret berbeda dan U8 token kedaluwarsa masing-masing menghasilkan 422.
- [ ] Catat hasil aktual, log penolakan dan ketiadaan penulisan pada kasus gagal. Pisahkan kontrol A yang valid dari U2.

## Cara memeriksa

Jalankan pytest dengan ID U1–U8. Pastikan setiap kasus menguji alasan yang dituju, bukan sekadar kesalahan struktur request.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
