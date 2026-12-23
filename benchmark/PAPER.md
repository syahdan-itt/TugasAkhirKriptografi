# Verifikasi paper rujukan dan tabel penelitian (kartu 020)

## 1. Paper rujukan

Aal Hibsy dan Arief Wibowo, "Implementasi Fitur Keamanan dengan JSON Web Token dan Fitur Geo-tagging pada Aplikasi Web Service Training From Home", *Jurnal RESTI* 4(4), 2020, hlm. 618–626. DOI: <https://doi.org/10.29207/resti.v4i4.1973>. Diperiksa langsung dari PDF jurnal (bukan hanya abstrak).

| Pertanyaan | Temuan | Lokasi |
|---|---|---|
| Algoritma | HS256, diatur lewat `JWT_ALGO=HS256` pada `.env` (pustaka `tymon/jwt-auth` di Laravel/PHP). | hlm. 621 |
| Jenis pengukuran | Waktu respons satu permintaan HTTP per endpoint, dibaca dari klien uji (contoh login: "kode 200 dengan waktu 37 ms", respons 565 B). Pengujian disebut metode BlackBox untuk fungsionalitas dan keamanan. | hlm. 621, 624 |
| Alat | Nama alat ukur tidak disebut dalam teks; nilai tampil pada tangkapan layar klien. Tidak dilaporkan. | – |
| Jumlah request | Satu nilai waktu per endpoint (5 endpoint). Tidak ada pengulangan, persentil, atau pengujian beban. Pengujian fungsional melibatkan 11 atlet pada lokasi berbeda. | hlm. 624 (Tabel 2) |
| Arti 44,8 ms | Rata-rata aritmetika lima waktu respons endpoint dengan JWT: login 37, status presensi 88, buat presensi 36, daftar presensi 26, profil 37 ms; (37+88+36+26+37)/5 = 44,8. Bukan overhead JWT dan bukan perbandingan dengan jalur tanpa JWT. | hlm. 624 (Tabel 2); abstrak hlm. 1 |
| Kondisi (perangkat, jaringan, beban) | Tidak dilaporkan. | – |

Akibatnya angka 44,8 ms **tidak dipakai sebagai ambang kelulusan** dan tidak sebanding dengan hasil kita. Paper mengukur latensi endpoint aplikasi lengkap (database, geo-tagging, jaringan) tanpa jalur pembanding, sedangkan eksperimen JESON mengukur selisih biaya pemrosesan antara dua representasi request pada mesin yang sama dengan beban terkontrol. Angka paper hanya konteks bahwa JWT HS256 dipakai pada layanan web nyata dengan waktu respons puluhan milidetik.

## 2. Replikasi vs pengembangan tim

| Aspek | Paper | Proyek JESON |
|---|---|---|
| Replikasi | Penggunaan JWT HS256 pada web service REST | Penggunaan JWT HS256 (PyJWT) |
| Pengembangan tim | – | Dua jalur A (JSON) dan B (JWT) dengan lima atribut identik; uji integritas U1–U11; k6 10/50/100 VU, 3 pengulangan, median dan overhead (B−A)/A |
| Perbedaan | Autentikasi pengguna (login, access token), Laravel/PHP, tanpa pembanding | Tanpa autentikasi pengguna, FastAPI/Python, ada jalur kontrol, replay `jti` |

## 3. Rujukan primer

- RFC 7519, JSON Web Token: <https://www.rfc-editor.org/rfc/rfc7519> (klaim terdaftar `iat`, `exp`, `jti`, `sub`: §4.1; JWS compact: §7).
- RFC 7518, JSON Web Algorithms: HS256 = HMAC-SHA-256, §3.2: <https://www.rfc-editor.org/rfc/rfc7518#section-3.2>.
- RFC 7515, JSON Web Signature: <https://www.rfc-editor.org/rfc/rfc7515>.
- Rujukan [2] pada PDF mengarah ke jwt.io, yaitu situs, bukan pustaka; implementasi aktual: PyJWT 2.10.1 (`requirements.txt`).

## 4. Ketidaksesuaian dengan PDF (dari ANALISIS.md, ditinjau terhadap implementasi)

| Referensi PDF | Status pada implementasi |
|---|---|
| Hash SHA-256 terpisah (`tx_hash`) | Tidak diimplementasikan: B memverifikasi payload JWT itu sendiri. Uji hash terpisah **tidak diklaim lulus**. |
| Skenario benchmark ketiga (C) dan rute tambahan | Tidak ada; hanya A dan B, mode lewat konfigurasi server. |
| Alur akun, dua token, prepare | Tidak ada. |
| U9/U10 dengan body terpisah dan recipient | Diadaptasi ke perubahan `amount` dan `sub`; uji recipient asli tidak berlaku. |
| U11 replay → 422 | Kode 422 adalah usulan (kategori `jti_reused`). |

## 5. Tabel kasus fungsional (hasil aktual `python -m pytest -q`)

| Kasus | Jalur | Ekspektasi | Hasil aktual | Berkas uji |
|---|---|---|---|---|
| U1 token valid | B | 200, tersimpan | 200, 1 transaksi + 1 jti | `test_transaction_u1_u8.py` |
| U2 tanpa JWT | B | 422 | 422 `token_missing` | idem |
| U3 format rusak | B | 422 | 422 `token_invalid` | idem |
| U4 signature tidak valid | B | 422 | 422 `token_invalid` | idem |
| U5 payload berubah | B | 422 | 422 `token_invalid` | idem |
| U6 `alg=none` | B | 422 | 422 `token_invalid` | idem |
| U7 secret berbeda | B | 422 | 422 `token_invalid` | idem |
| U8 kedaluwarsa | B | 422 | 422 `token_expired` | idem |
| U9 amount diubah | A / B | 200 / 422 | 200 / 422 | `test_integrity_comparison.py` |
| U10 sub diubah | A / B | 200 / 422 | 200 / 422 | idem |
| U11 token dipakai dua kali | B | 200 lalu 422 | 200 lalu 422 `jti_reused`, 1 baris | idem |

## 6. Tabel hasil A/B

Median antar-3-percobaan, 60 detik per percobaan, mode benchmark, host tunggal; rincian, data mentah, dan keterbatasan: [results/ringkasan.md](results/ringkasan.md), [PROTOKOL.md](PROTOKOL.md).

| VU | Rata-rata A / B (ms) | Overhead | p95 A / B (ms) | Overhead | RPS A / B | Perubahan RPS |
|---:|---|---:|---|---:|---|---:|
| 10 | 9,39 / 15,15 | +61,3% | 13,07 / 20,47 | +56,6% | 1039,85 / 647,33 | −37,7% |
| 50 | 45,35 / 75,29 | +66,0% | 57,48 / 97,92 | +70,3% | 1096,78 / 661,24 | −39,7% |
| 100 | 101,48 / 161,03 | +58,7% | 130,55 / 211,49 | +62,0% | 982,32 / 619,26 | −37,0% |
