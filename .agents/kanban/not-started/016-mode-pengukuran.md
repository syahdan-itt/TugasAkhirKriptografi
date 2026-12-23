# 016 · Pisahkan pengukuran A/B dari penyimpanan

**Tahap** M4 · **PIC** Syahdan dan Mahardika

**Prasyarat** 009, 010, 012

**Acuan** Tugas 4 §4.4, §5.1

## Titik awal

Tujuan pengukuran adalah biaya pemrosesan dua representasi request.

## Kriteria selesai

- [ ] Gunakan dua rute yang sama dalam konfigurasi benchmark terisolasi. Pilih mode di konfigurasi server saat startup, tanpa sakelar dari klien.
- [ ] Samakan validasi bisnis, bentuk respons dan kondisi server. A memproses JSON, B memverifikasi JWT. Nonaktifkan akses database pada keduanya selama pengukuran.
- [ ] Dokumentasikan bahwa uji jti persisten berjalan di mode fungsional. Jangan gunakan hasil benchmark untuk menyimpulkan biaya penyimpanan.

## Cara memeriksa

Periksa nol kueri SQL per request di kedua jalur dan pastikan B tetap menolak JWT tidak sah. Ulangi U11 di mode fungsional.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
