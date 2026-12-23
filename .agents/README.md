# Panduan kerja JESON

Buka [papan Kanban](../agents/kanban/KANBAN.md) dan [analisis awal](../agents/kanban/ANALISIS.md). Kartu hanya berada di `agents/kanban/`. Folder `.agents/` berisi petunjuk dan alat bantu.

## Menjalankan satu kartu

1. Dari akar repo, jalankan perintah pertama di bawah. Pilih kartu yang direkomendasikan atau kartu lain dengan seluruh prasyarat di `done`.
2. Pindahkan berkas dari `not-started` ke `in-progress` saat mulai. Pertahankan nomor dan nama berkas. Kartu yang sejak awal parsial sudah ada di `in-progress`.
3. Baca acuan PDF, periksa kondisi kode terbaru dan kerjakan kriteria dalam kartu. Jika terhambat, tulis penyebab dan langkah untuk melanjutkan di kartu itu.
4. Centang kriteria yang sudah dibuktikan. Ganti teks contoh pada bagian bukti dengan hasil aktual, lalu pindahkan kartu ke `done` bila semua prasyarat selesai.
5. Setelah memindahkan atau menambah kartu, jalankan perintah kedua untuk memperbarui indeks dan perintah ketiga untuk memeriksanya. Tambahkan kartu baru dengan nomor berikutnya dan prasyarat bernomor lebih kecil.

```powershell
.\venv\Scripts\python.exe .agents/check-kanban.py --next
.\venv\Scripts\python.exe .agents/check-kanban.py --sync
.\venv\Scripts\python.exe .agents/check-kanban.py
```

Skrip hanya memakai pustaka standar Python 3.11+. Gunakan `python` sebagai pengganti path venv bila sesuai. Opsi `--sync` menulis ulang `KANBAN.md` dari kartu. Simpan catatan kerja di kartu masing-masing.

## Pembagian peran

Mengacu pada §5.1, Sirojul Millah menangani koordinasi, database dan lingkungan. Muhamad Syahdan Farisqi menangani API dan layanan. Mahardika Rafi Adiwidya menangani pengujian. Fadella Aly Ramadani menangani paper, tabel dan presentasi. PIC per kartu adalah usulan berdasarkan peran tersebut.

Gunakan akun sintetis dan database terpisah untuk uji. Jangan menyertakan nilai `.env`, kredensial atau token dalam bukti. Cek perubahan lokal sebelum mengedit karena beberapa file awal belum masuk Git.
