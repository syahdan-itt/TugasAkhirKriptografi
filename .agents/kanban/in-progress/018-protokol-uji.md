# 018 · Tetapkan HTTPS lokal dan catat lingkungan pengukuran

**Tahap** M4 · **PIC** Sirojul

**Prasyarat** 002

**Acuan** Tugas 4 §2.3, §3, §5.1–5.3

## Titik awal

README menjelaskan HTTP lokal. Belum ada keterangan HTTPS atau spesifikasi laptop pengukuran.

## Kriteria selesai

- [ ] Siapkan HTTPS lokal dengan mkcert atau sertifikat lokal lain. Bila hanya HTTP lokal tersedia, tulis keterbatasannya sesuai alternatif PDF.
- [x] Catat CPU, RAM, OS, versi perangkat lunak, konfigurasi server, protokol dan lokasi generator beban. Gunakan laptop yang sama untuk semua skenario.

## Cara memeriksa

Cek koneksi API dari klien uji dengan protokol yang dipilih dan dokumentasikan cara reproduksi tanpa menyimpan kunci privat di repo.

## Bukti penyelesaian

**Berkas:** `benchmark/PENGUKURAN.md`.

**Selesai.** Spesifikasi laptop (CPU, RAM, OS), versi, konfigurasi server dan lokasi generator beban dicatat. Versi k6 diisi saat pengukuran.

**Belum.** mkcert tidak terpasang, jadi HTTPS belum disiapkan atau diuji; langkahnya didokumentasikan dan keterbatasan HTTP loopback ditulis. Kriteria HTTPS dan cek koneksi klien tetap terbuka.

