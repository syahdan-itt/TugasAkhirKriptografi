# 010 · Implementasikan B · JWT transaksi HS256

**Tahap** M3 · **PIC** Syahdan dan Mahardika

**Prasyarat** 007, 008

**Acuan** Tugas 4 §2.1, §4.1, §4.3

## Titik awal

`TransactionService.py` masih melempar NotImplementedError.

## Kriteria selesai

- [ ] Terima tepat satu JWT pada POST `/transaction`. Verifikasi lewat service 007, lalu validasi hasilnya dengan skema yang sama seperti A.
- [ ] Petakan token hilang, salah format, tidak valid atau kedaluwarsa ke 422. Jangan meneruskan input yang ditolak ke database.
- [ ] Sediakan hasil verifikasi untuk penyimpanan 012. U1 menghasilkan 200, dengan struktur respons yang setara A.

## Cara memeriksa

Uji B valid dan tanpa token. Bandingkan nilai transaksi dengan A, tanpa mengembalikan token mentah. Uji penyimpanan lengkap pada 012.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
