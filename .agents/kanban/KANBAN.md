# JESON · Integritas request transaksi · Plain JSON vs JWT

[Analisis dan kontrak](ANALISIS.md) · [Panduan kerja](../README.md) · [Tugas 4](../../Tugas4_JESON.pdf)

**A** `POST /transaction-without-jwt` menerima plain JSON. **B** `POST /transaction` memverifikasi JWT HS256 (RFC 7519). Keduanya tanpa autentikasi pengguna.

**21 kartu** · 14 not-started · 4 in-progress · 3 done

**Berikutnya** [004 · Tetapkan kontrak lima atribut untuk A dan B](in-progress/004-kontrak-transaksi.md)

Prioritaskan kartu parsial yang prasyaratnya selesai, lalu ikuti nomor terkecil. M2 mencakup riset, M3 prototipe, M4 pengujian dan M5 laporan akhir.

| Kartu | Status | Tahap | PIC | Prasyarat |
|---|---|---|---|---|
| [001 · Tetapkan dua kasus integritas request](done/001-kebutuhan.md) | done | M2 | Tim JESON | - |
| [002 · Siapkan kerangka FastAPI dan konfigurasi Docker](done/002-kerangka-api.md) | done | M3 | Sirojul | 001 |
| [003 · Periksa helper Base64URL dan HS256 yang tersedia](done/003-utilitas-encoding.md) | done | M3 | Syahdan | 001 |
| [004 · Tetapkan kontrak lima atribut untuk A dan B](in-progress/004-kontrak-transaksi.md) | in-progress | M3 | Syahdan dan Mahardika | 002 |
| [005 · Selaraskan Docker dan pustaka dengan revisi](in-progress/005-dependensi.md) | in-progress | M3 | Sirojul dan Mahardika | 002 |
| [006 · Sesuaikan penyimpanan transaksi dan jti di MySQL](in-progress/006-model-database.md) | in-progress | M3 | Sirojul | 004, 005 |
| [007 · Terbitkan dan verifikasi JWT transaksi lima klaim](in-progress/007-verifikasi-jwt.md) | in-progress | M3 | Syahdan | 003, 004, 005 |
| [008 · Siapkan fixture A/B dan data sintetis](not-started/008-lingkungan-pytest.md) | not-started | M3 | Mahardika | 004, 005 |
| [009 · Implementasikan A · plain JSON](not-started/009-plain-json.md) | not-started | M3 | Syahdan dan Mahardika | 004, 008 |
| [010 · Implementasikan B · JWT transaksi HS256](not-started/010-jwt-transaksi.md) | not-started | M3 | Syahdan dan Mahardika | 007, 008 |
| [011 · Demonstrasikan perbedaan A/B di Swagger dan HTML statis](not-started/011-demo-openapi-html.md) | not-started | M3 | Syahdan dan Mahardika | 009, 010 |
| [012 · Simpan transaksi valid dan cegah pemakaian ulang jti](not-started/012-simpan-transaksi.md) | not-started | M3 | Sirojul dan Syahdan | 006, 010 |
| [013 · Catat penolakan pada kedua jalur](not-started/013-log-penolakan.md) | not-started | M3 | Syahdan | 009, 010, 012 |
| [014 · Otomatiskan U1–U8 untuk POST /transaction](not-started/014-uji-jwt.md) | not-started | M4 | Mahardika | 010, 013 |
| [015 · Bandingkan perubahan data dan uji replay U9–U11](not-started/015-uji-integritas.md) | not-started | M4 | Mahardika | 009, 012, 013 |
| [016 · Pisahkan pengukuran A/B dari penyimpanan](not-started/016-mode-pengukuran.md) | not-started | M4 | Syahdan dan Mahardika | 009, 010, 012 |
| [017 · Ukur A dan B dengan k6 lokal](not-started/017-skrip-k6.md) | not-started | M4 | Mahardika | 016 |
| [018 · Dokumentasikan lingkungan dan protokol eksperimen](not-started/018-protokol-uji.md) | not-started | M4 | Sirojul dan Mahardika | 005 |
| [019 · Hitung median hasil dan overhead JWT](not-started/019-hasil-performa.md) | not-started | M4 | Mahardika dan Fadella | 017, 018 |
| [020 · Verifikasi paper dan siapkan tabel penelitian](not-started/020-metode-paper.md) | not-started | M4 | Fadella | 001 |
| [021 · Finalisasi laporan, presentasi dan repositori](not-started/021-laporan-demo.md) | not-started | M5 | Tim JESON | 011, 014, 015, 019, 020 |

Indeks dibuat otomatis. Setelah memindahkan kartu, jalankan `python .agents/check-kanban.py --sync` dari akar proyek.
