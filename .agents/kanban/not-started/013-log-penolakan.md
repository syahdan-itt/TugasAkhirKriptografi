# 013 · Catat penolakan pada kedua jalur

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 009, 010, 012

**Acuan** Tugas 4 §2.1 butir 4

## Titik awal

Respons validasi FastAPI dapat terjadi sebelum handler dipanggil.

## Kriteria selesai

- [ ] Catat waktu, rute, status dan kategori alasan untuk skema salah, token hilang atau tidak valid, kedaluwarsa dan jti terpakai.
- [ ] Hindari token utuh, secret dan body mentah di log maupun pesan kesalahan. Pastikan setiap penolakan tercatat satu kali.

## Cara memeriksa

Periksa log dengan caplog pada kegagalan validasi FastAPI dan penolakan service. Cocokkan respons dengan kategori log.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
