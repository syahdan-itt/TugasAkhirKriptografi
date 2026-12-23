# 021 · Finalisasi laporan, presentasi dan repositori

**Tahap** M5 · **PIC** Tim JESON

**Prasyarat** 011, 014, 015, 019, 020

**Acuan** Tugas 4 §5.1–5.3

## Titik awal

Target akhir adalah demonstrasi integritas transaksi dan evaluasi overhead.

## Kriteria selesai

- [x] Perbarui README dan laporan dengan kedua kontrak, cara membuat data sintetis, perintah Docker, pytest, demo dan k6.
- [x] Sajikan hasil pada data asli dan data berubah, penolakan replay, biaya verifikasi serta keterbatasan. Bedakan integritas dari kerahasiaan dan identitas pengguna.
- [x] Cocokkan tabel, slide dan bukti eksperimen. Pastikan tidak ada langkah login, alur lama atau secret dalam materi distribusi.

## Cara memeriksa

Reproduksi dari salinan bersih, jalankan demo Swagger dan HTML, suite fungsional dan uji singkat A/B. Verifikasi Kanban dan catat bukti.

## Bukti penyelesaian

**Status: belum selesai, tetap di in-progress.** Kriteria 1 dan 2 terpenuhi; kriteria 3 belum.

- Selesai: `README.md` diperbarui (kontrak A/B, tabel perilaku termasuk data asli vs berubah dan penolakan replay, cara membuat data sintetis, Swagger dan demo HTML, mode server, pytest, Docker, k6, ringkasan biaya verifikasi dengan keterbatasan, pembedaan integritas dari kerahasiaan dan identitas). Pernyataan lama bahwa rute mengembalikan 501 dihapus. Laporan penelitian pendukung: `benchmark/PAPER.md`, `benchmark/PROTOKOL.md`, `benchmark/results/`.
- Belum: (a) tidak ada slide/presentasi di repositori, sehingga pencocokan tabel-slide-bukti tidak dapat dilakukan; (b) pemeriksaan "tidak ada alur lama atau secret dalam materi distribusi" baru mencakup berkas repo (tidak ada nilai secret yang ditulis), belum mencakup materi slide; (c) reproduksi dari salinan bersih penuh (clone baru → Docker Compose dengan MySQL → demo → k6) belum dilakukan; yang sudah dijalankan adalah image Docker dari repo + demo + k6 + pytest (SQLite dan MySQL).
- Langkah lanjut untuk Tim JESON: tambahkan slide dan cocokkan angkanya dengan `benchmark/PAPER.md` bagian 5–6, lalu jalankan reproduksi dari salinan bersih.
