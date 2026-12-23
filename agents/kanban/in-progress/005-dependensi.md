# 005 · Tetapkan versi pustaka dan lingkungan uji

**Tahap** M3 · **PIC** Sirojul dan Mahardika

**Prasyarat** 002

**Acuan** Tugas 4 §2.2–2.3

## Titik awal

`requirements.txt` berisi tujuh dependensi tanpa versi. Di `venv` proyek ada httpx, sedangkan modul jwt, bcrypt dan pytest belum ditemukan. Dockerfile menggunakan Python 3.15.

## Kriteria selesai

- [ ] Lengkapi dependensi runtime dan pengujian sesuai PDF, termasuk PyJWT, bcrypt, pytest dan httpx. Catat versi teruji di `requirements.txt`.
- [ ] Pastikan versi Python yang dipakai kompatibel dan setidaknya 3.11. Dokumentasikan cara instalasi lokal dan Docker.
- [ ] Periksa instalasi bersih dan catat versi Python serta k6 untuk reproduksi.

## Cara memeriksa

Jalankan `python -m pip check`, impor aplikasi dan pustaka uji di lingkungan baru, lalu cek build Docker jika digunakan. Simpan hasilnya tanpa nilai `.env`.

## Bukti penyelesaian

Isi saat selesai dengan berkas yang berubah, perintah atau langkah uji, dan hasil aktual.
