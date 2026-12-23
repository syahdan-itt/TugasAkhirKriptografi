# 015 · Bandingkan perubahan data dan uji replay U9–U11

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 009, 012, 013

**Acuan** Tugas 4 §4.3 dengan penyesuaian §2.3

## Titik awal

U9 dan U10 versi lama memakai body terpisah. Catat adaptasi sebelum melaporkan hasil.

## Kriteria selesai

- [ ] U9 membandingkan perubahan amount yang tetap valid secara skema pada A dan B. Kaitkan hasil B dengan U5 tanpa menghitungnya dua kali sebagai bukti independen.
- [ ] U10 membandingkan perubahan sub pada A dan B. Tandai uji recipient asli tidak berlaku dalam kontrak lima atribut. Gunakan data yang belum pernah dikirim.
- [ ] A menerima perubahan valid (200), B menolak perubahan tanpa MAC sah (422). U11 mengirim dua kali token valid yang sama. Hanya yang pertama berhasil, kedua ditolak (usulan 422).

## Cara memeriksa

Verifikasi log alasan, satu transaksi dan satu jti untuk U11 serta nol penulisan B untuk U9–U10. Catat ekspektasi dan hasil aktual terpisah.

## Bukti penyelesaian

Isi saat selesai dengan berkas, perintah dan hasil aktual.
