# JESON · Kesiapan prototipe M3

[Papan Kanban](KANBAN.md) · [Tugas 4](../../Tugas4_JESON.pdf) · [Panduan](../../.agents/README.md)

**Prioritas pertama adalah kartu 004.** Samakan rute, body transaksi dan parameter service sebelum menghubungkan model database dan JWT. Saat pemeriksaan awal, OpenAPI menampilkan tiga path. **Belum ada satu pun dari delapan pasangan metode dan path di §4.1 yang terdaftar sesuai rancangan.** Angka ini mengukur kesesuaian rute saja.

Analisis mencakup salinan kerja lokal di cabang `main` pada commit dasar `a2bff72`, termasuk perubahan yang belum di-commit. Kartu `in-progress` menandai adanya pekerjaan parsial. Untuk status terkini sesudah perbaikan, lihat papan.

## Apa yang sudah bisa dipakai?

- [Aplikasi FastAPI](../../index.py) sudah bisa diimpor. Router transaksi dan inisialisasi database pada lifespan sudah terpasang. [Konfigurasi Docker](../../docker-compose.yaml) lolos `docker compose config --quiet`. [README](../../README.md) menjelaskan cara menjalankannya.
- [Koneksi database](../../src/core/database.py) memakai SQLModel dengan SQLite lokal atau MySQL bila `DB_HOST` diatur. Saat `init_db()` dijalankan di SQLite memori, tabel `transaction` terbentuk.
- [Helper JSON](../../src/Services/JSONService.py) dan [helper JWT](../../src/Services/Cryptograph/JWTService.py) berhasil mengembalikan data awal pada uji encode/decode dan pembuatan/verifikasi token valid dengan secret sementara. Pengujian ini belum membuktikan kepatuhan seluruh aturan verifikasi di §2.1.

## Pemetaan delapan endpoint

| Metode dan path PDF §4.1 | Hasil pemeriksaan awal | Kartu |
|---|---|---|
| `POST /auth/register` | Belum ada model pengguna, router registrasi atau integrasi bcrypt | 006, 009 |
| `POST /auth/login` | Belum ada pemeriksaan kredensial atau penerbitan access token dari login | 007, 010 |
| `GET /me` | Belum ada pemeriksaan access token pada endpoint profil | 010, 014 |
| `POST /transactions/prepare` | 404. Belum ada body kanonik, hash transaksi atau token sekitar 60 detik | 004, 011 |
| `POST /transactions` | 404. Belum ada verifikasi dua token, pembandingan hash, pencatatan jti dan penyimpanan | 004, 006, 012, 013, 015 |
| `POST /bench/baseline` | Belum ada pemrosesan A tanpa JWT, hash dan database | 016 |
| `POST /bench/jwt` | Belum ada pemrosesan B dengan satu verifikasi JWT tanpa database | 016 |
| `POST /bench/jwt-hash` | Belum ada pemrosesan C dengan dua verifikasi JWT dan hash body tanpa database | 016 |

## Mengapa transaksi belum berjalan?

Pemeriksaan memakai HTTPX dengan ASGI langsung di proses Python, data sintetis, secret sementara dan SQLite memori. OpenAPI memperlihatkan `/` serta dua rute berikut.

| Temuan terukur | Penyebab di kode |
|---|---|
| `POST /transactiontransaction` dengan `{"transaction":"contoh"}` mengembalikan `200 {}` | [Controller](../../src/Controller/TransactionController.py#L7) menggabungkan prefix dan path tanpa pemisah. [Service](../../src/Services/TransactionService.py#L4) langsung mengembalikan objek kosong tanpa verifikasi atau penyimpanan. |
| `POST /transactiontransaction-without-jwt` menghasilkan 422 saat `sub` dan `jti` diisi string | [Model request](../../src/Requests/TransactionRequest.py#L3) memakai `StringConstraints` sebagai tipe kedua kolom. Saat validasi dilewati dengan input berbentuk objek yang diterima model, pemanggilan service menghasilkan `TypeError` karena jumlah argumennya berbeda. |

[Model transaksi](../../src/Entities/Transaction.py#L4) masih memakai `name`, `description` dan `ammount`. Permintaan tanpa JWT memakai `amount`, sedangkan [permintaan JWT](../../src/Requests/JWTTransactionRequest.py) hanya memiliki satu string. Tetapkan satu skema pengirim, penerima dan nominal rupiah bulat agar prepare dan submit memproses data yang sama.

## Urutan kerja yang disarankan

| Tahap | Yang dikerjakan | Bukti untuk melanjutkan |
|---|---|---|
| M3 · 004–008 | Selaraskan kontrak, tetapkan versi dependensi, lengkapi model dan verifikasi JWT, siapkan pytest | OpenAPI sesuai, basis data uji siap dan fungsi verifikasi dapat diuji terpisah |
| M3 · 009–013 | Registrasi, login, profil, prepare, penyimpanan sekali pakai dan log | Satu akun sintetis dapat mengirim transaksi. Pemakaian ulang ditolak dan jumlah transaksi tetap satu |
| M4 · 014–019 | Jalankan U1–U11 dan k6 A/B/C dengan lingkungan tetap | Ada hasil aktual per kasus, bukti pengulangan, median dan overhead |
| M4–M5 · 020–021 | Periksa metode paper lalu susun laporan dan demo | Klaim perbandingan punya rujukan dan hasil bisa diulang dari salinan bersih |

**Yang bisa berjalan paralel.** Saat Syahdan menyelaraskan rute (004), Sirojul dan Mahardika bisa menyiapkan versi dependensi (005). Fadella bisa memeriksa metode paper (020) sejak awal. HTTPS atau pencatatan keterbatasan HTTP lokal (018) bisa disiapkan sebelum pengukuran.

## Perbedaan dengan rancangan yang perlu dicatat

- **JWT dan dependensi.** [Verifikasi saat ini](../../src/Services/Cryptograph/JWTService.py#L39) memeriksa tanda tangan dan hanya memeriksa `exp` bila tersedia. Header dan daftar klaim wajib belum diperiksa. [Dependensi](../../requirements.txt) belum dikunci versinya. PDF §2.2–2.3 meminta secret minimal 256 bit dari environment dan mengusulkan PyJWT. Nilai secret lokal tidak diperiksa.
- **Database.** PDF §2.3 menyebut SQLite lewat SQLAlchemy dan alternatif PostgreSQL. Compose menggunakan MySQL. SQLite lokal sudah tersedia sehingga pengujian awal bisa dilakukan tanpa migrasi database tim. Dokumentasikan pilihan akhir di laporan.
- **Pengukuran.** [Skrip k6](../../test_transaction.js#L10) mengarah ke QuickPizza. Belum ada hasil performa JESON. Angka 44,8 ms merupakan kutipan dalam PDF, belum dikonfirmasi dari metode paper. Geo-tagging berada di luar cakupan replikasi.
- **Reproduksi.** Saat pemeriksaan, PDF, model, request, service transaksi dan konfigurasi database lokal belum dilacak Git. [Aturan Git](../../.gitignore) mengabaikan semua berkas JSON. Pastikan berkas yang diperlukan tim tersedia saat dibagikan.

**Batas pemeriksaan.** Belum menjalankan build Docker, server MySQL, HTTPS, suite U1–U11 atau beban k6. Rute API, pembuatan tabel, helper dan konfigurasi Compose diperiksa secara terpisah. Tidak ada perubahan kode aplikasi atau data proyek.
