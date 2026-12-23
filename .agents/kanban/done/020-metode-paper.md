# 020 · Verifikasi paper dan siapkan tabel penelitian

**Tahap** M4 · **PIC** Fadella

**Prasyarat** 001

**Acuan** Tugas 4 §1, §4.4, §5.1

## Titik awal

Angka 44,8 ms masih dikutip dari abstrak [paper](https://doi.org/10.29207/resti.v4i4.1973).

## Kriteria selesai

- [x] Periksa algoritma, jenis pengukuran, alat, jumlah request dan arti 44,8 ms. Sertakan halaman atau tandai jika tidak dilaporkan.
- [x] Pisahkan replikasi dari pengembangan tim. Gunakan angka paper hanya sebagai konteks. Siapkan tabel kasus fungsional dan hasil A/B.
- [x] Tambahkan rujukan primer RFC 7519 dan HS256 pada laporan. Tinjau ketidaksesuaian dokumen yang dicatat di ANALISIS.md.

## Cara memeriksa

Cocokkan setiap klaim dengan sumber. Jangan gunakan angka paper sebagai ambang kelulusan.

## Bukti penyelesaian

- Berkas: `benchmark/PAPER.md`.
- Paper dibaca dari PDF jurnal (ekstraksi teks per halaman), bukan hanya abstrak. Algoritma HS256 (hlm. 621, `JWT_ALGO=HS256`, `tymon/jwt-auth`); pengukuran berupa satu waktu respons per endpoint (lima endpoint), tanpa pengulangan atau persentil; alat ukur, perangkat, jaringan dan beban tidak dilaporkan. 44,8 ms = rata-rata Tabel 2 (hlm. 624): (37+88+36+26+37)/5 = 44,8, dihitung ulang dan cocok. Angka itu bukan overhead JWT, sehingga hanya konteks dan tidak menjadi ambang kelulusan.
- Replikasi dan pengembangan tim dipisahkan (bagian 2), rujukan primer RFC 7519, RFC 7518 §3.2 dan RFC 7515 ditambahkan, ketidaksesuaian dengan PDF ditinjau terhadap implementasi (bagian 4, termasuk bahwa uji hash terpisah tidak diklaim lulus). Tabel kasus fungsional U1–U11 (hasil pytest aktual) dan tabel hasil A/B (kartu 019) disiapkan.
- Batasan: nomor halaman memakai penomoran cetak jurnal (618–626); tidak ada akses ke tangkapan layar alat ukur, sehingga nama alat ditandai tidak dilaporkan.
