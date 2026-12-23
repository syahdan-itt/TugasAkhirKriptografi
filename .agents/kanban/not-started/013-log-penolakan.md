# 013 · Catat alasan penolakan API

**Tahap** M3 · **PIC** Syahdan

**Prasyarat** 010, 012

**Acuan** Tugas 4 §2.1 butir 6, §4.2

## Titik awal

Belum ditemukan pencatatan penolakan pada controller maupun service.

## Kriteria selesai

- [ ] Samakan pencatatan penolakan untuk autentikasi, validasi request, token, hash tidak cocok dan pemakaian ulang `jti`.
- [ ] Sertakan waktu, endpoint, status dan kategori alasan. Hindari password, secret, token utuh dan isi transaksi sensitif.

## Cara memeriksa

Gunakan penangkapan log pytest untuk memeriksa penolakan tercatat dengan alasan yang sesuai dan nilai rahasia sintetis tidak muncul.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
