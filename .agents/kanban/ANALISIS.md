# JESON · Integritas request transaksi

[Papan Kanban](KANBAN.md) · [Tugas 4 revisi](../../Tugas4_JESON.pdf) · [Panduan](../README.md)

**Pertanyaan riset.** Jika nominal transaksi diubah setelah pengirim menyusun request, apakah server bisa mendeteksinya? Berapa tambahan latensi dan perubahan throughput ketika request dilindungi JWT HS256?

Gunakan tepat dua kasus. Keduanya menerima transaksi sintetis tanpa registrasi, login, profil, role, access token, Bearer atau endpoint prepare. Pengirim uji tepercaya menandatangani data sebelum request B dikirim. Verifikasi integritas pesan tidak menetapkan identitas pengguna atau hak atas rekening.

## Kontrak kerja untuk kartu 004

| Aspek | A · Plain JSON | B · JWT transaksi |
|---|---|---|
| Rute | `POST /transaction-without-jwt` | `POST /transaction` |
| Request | Objek JSON langsung | Usulan objek JSON `{"transaction":"<JWT compact>"}` |
| Data bisnis | Lima atribut | Lima atribut yang sama di dalam JWT |
| Pemeriksaan | Skema dan aturan data | Verifikasi HS256 dan klaim, lalu aturan data yang sama |
| Valid | 200 | 200 sesuai U1 |
| Nominal diganti dengan nilai positif yang sah | Tetap dapat diterima | 422 bila tanda tangan asli tidak lagi cocok |
| Penyimpanan fungsional | Kontrol sintetis tanpa transaksi riil | Transaksi dan jti unik disimpan bersama |
| Pengukuran k6 | Tanpa database | Tanpa database |

**Usulan data yang sama untuk kedua jalur** (waktu ilustratif, buat ulang sebelum demo)

```json
{
  "sub": "rekening-001",
  "jti": "demo-0001",
  "iat": 1800000000,
  "exp": 1800000060,
  "amount": 10000
}
```

- `sub` menjadi referensi subjek transaksi sintetis, `jti` ID unik per transaksi. Keduanya berupa string tidak kosong.
- `iat` dan `exp` berupa detik Unix UTC. Usulan masa berlaku 60 detik, dengan `iat < exp`. Gunakan waktu yang masih berlaku dan nilai nominal dalam batas kolom database. `amount` berupa integer rupiah positif.
- Lima atribut adalah pilihan proyek dari §2.3. [RFC 7519 §4](https://www.rfc-editor.org/rfc/rfc7519.html#section-4) mendefinisikan empat nama klaim terdaftar di atas. Aplikasi menentukan klaim wajib dan memakai `amount` sebagai klaim privat.
- Gunakan JWT bertanda tangan dalam format JWS compact. [HS256](https://www.rfc-editor.org/rfc/rfc7518.html#section-3.2) memakai HMAC-SHA-256 dengan kunci acak minimal 256 bit dari environment. Payload dapat dibaca. Pembacaan Base64URL saja tidak membuktikan integritas. Secret hanya berada di server dan generator uji tepercaya.
- Contoh demo dijalankan dengan nilai awal 10.000 dan perubahan menjadi 15.000. Pada B, cek perubahan terhadap tanda tangan yang sudah ada. Data baru yang ditandatangani ulang secara sah merupakan transaksi berbeda. Gunakan contoh segar untuk menghindari salah tafsir akibat replay atau kedaluwarsa.

## Bagian PDF yang perlu diselaraskan sebelum laporan akhir

Arahan terbaru pemilik proyek dan target M3 §5.2 menjadi dasar papan. Bagian berikut perlu dibedakan dari ketentuan eksplisit PDF.

| Referensi | Keputusan kerja dan batasnya |
|---|---|
| §1.1, §2.1, §3 vs §2.3 | Asumsi utama adalah lima atribut persis. B memverifikasi payload JWT itu sendiri. Tidak ada body kedua atau klaim `tx_hash`. Pemeriksaan hash SHA-256 terpisah yang tertulis di PDF belum tercakup oleh pilihan ini. Jangan mengklaim uji tersebut lulus. |
| §4.1, §4.3 U2, §5.1 | Gunakan bentuk tunggal sesuai tabel endpoint dan U2. Deskripsi verifikasi tanda tangan pada baris tanpa JWT bertentangan dengan nama rute. Terapkan verifikasi pada B. |
| §4.2 dan §5.1 | Alur akun, dua token dan prepare dikeluarkan. Penerbitan B dilakukan lewat skrip lokal. Model akun lama tidak menjadi prasyarat. |
| §4.3 | U1 valid 200. U2–U8 pada B menghasilkan 422. U2 bukan uji A. U9 membandingkan perubahan amount lintas jalur, U10 mengadaptasi perubahan sub karena recipient tidak tersedia. U11 menolak replay di mode fungsional. Kode 422 untuk replay adalah usulan. |
| §4.4 vs §5.1 | Hanya A dan B. Singkirkan skenario C dan rute benchmark tambahan. Gunakan dua konfigurasi server untuk memisahkan pengujian fungsional dari pengukuran. |
| §2.3 dan pustaka [2] | Catat implementasi aktual PyJWT serta perannya dibanding pustaka yang disebut PDF. Rujukan [2] saat ini mengarah ke jwt.io. Tambahkan RFC primer untuk laporan. |

## Kondisi main saat analisis

Dasar kode `8821472`. PDF lokal yang diperiksa memiliki SHA-256 `F053FFB5324808F0338EC1BC15CD4304DA010484CD0CB2855FBB1313E5F0E7FA`. Dokumen revisi masih merupakan perubahan lokal. Analisis tidak memasukkan kode PR #1 yang ditutup.

| Temuan | Implikasi |
|---|---|
| [Router](../../src/Controller/TransactionController.py) dan [service](../../src/Services/TransactionService.py) | OpenAPI lokal hanya menunjukkan `/`, `/transactions/prepare` dan `/transactions`. Dua handler lama masih memakai header autentikasi dan stub 501. Belum ada rute A/B. |
| [Request](../../src/Requests/TransactionRequest.py) dan [model](../../src/Entities/Transaction.py) | Keduanya masih memakai sender, recipient dan amount. Contoh JSON lama perlu diubah. Penyimpanan jti unik sudah tersedia di [model jti](../../src/Entities/UsedTransactionJTI.py). |
| [JWTService](../../src/Services/Cryptograph/JWTService.py) | Sudah memakai HS256, pemeriksaan secret dan masa token 60 detik. Klaim token transaksi lama masih menggunakan tx_hash dan token_type. |
| [Dockerfile](../../Dockerfile) dan [dependensi](../../requirements.txt) | Compose valid dan pip check lokal lulus. Image Python 3.12 belum memenuhi 3.15+. MySQL menjadi basis utama, SQLite alternatif. |
| [Skrip k6](../../test_transaction.js) | Masih mengarah ke QuickPizza. Belum ada hasil eksperimen lokal, suite pytest di main atau demonstrasi HTML A/B. |

## Urutan pengerjaan

1. **004–008** · Selaraskan kontrak dan Docker, model, verifikasi, lalu fixture terisolasi. Kartu 004–007 dibuka kembali karena persyaratannya berubah.
2. **009–013** · Implementasikan A dan B, demonstrasikan dengan Swagger dan HTML, lalu selesaikan persistensi dan pencatatan penolakan.
3. **014–019** · Jalankan kasus fungsional sebelum menarik kesimpulan. Untuk k6, isolasi waktu pembuatan token, samakan lingkungan, laporkan RPS, latensi rata-rata, p95, p99, persentase error dan median pengulangan. Overhead latensi = (B − A) / A × 100%. Angka tersebut mencakup perbedaan representasi dan pemrosesan request.
4. **020–021** · Verifikasi metode paper dapat dimulai sejak awal. Lengkapi laporan dan demo dengan bukti aktual. Angka 44,8 ms hanya menjadi konteks setelah metode pengukurannya terkonfirmasi.
