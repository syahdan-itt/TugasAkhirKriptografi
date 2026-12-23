# Kanban JESON · Integritas transaksi dengan JWT

[Analisis awal](ANALISIS.md) · [Panduan kerja](../../.agents/README.md) · [Tugas 4](../../Tugas4_JESON.pdf)

**21 kartu** · 14 not-started · 4 in-progress · 3 done

**Berikutnya** [004 · Selaraskan rute dan skema transaksi](in-progress/004-kontrak-transaksi.md)

Prioritaskan kartu parsial yang prasyaratnya selesai, lalu ikuti nomor terkecil. M2 mencakup riset, M3 prototipe, M4 pengujian dan M5 laporan akhir.

| Kartu | Status | Tahap | PIC | Prasyarat |
|---|---|---|---|---|
| [001 · Dokumentasikan cakupan replikasi](done/001-kebutuhan.md) | done | M2 | Tim JESON | - |
| [002 · Siapkan kerangka FastAPI dan konfigurasi Docker](done/002-kerangka-api.md) | done | M3 | Sirojul | 001 |
| [003 · Uji fungsi dasar Base64URL dan tanda tangan HS256](done/003-utilitas-encoding.md) | done | M3 | Syahdan | 001 |
| [004 · Selaraskan rute dan skema transaksi](in-progress/004-kontrak-transaksi.md) | in-progress | M3 | Syahdan | 002 |
| [005 · Tetapkan versi pustaka dan lingkungan uji](in-progress/005-dependensi.md) | in-progress | M3 | Sirojul dan Mahardika | 002 |
| [006 · Lengkapi model pengguna, transaksi dan jti terpakai](in-progress/006-model-database.md) | in-progress | M3 | Sirojul | 004, 005 |
| [007 · Lengkapi penerbitan dan verifikasi JWT](in-progress/007-verifikasi-jwt.md) | in-progress | M3 | Syahdan | 003, 005 |
| [008 · Siapkan data sintetis dan pengujian API terisolasi](not-started/008-lingkungan-pytest.md) | not-started | M3 | Mahardika | 005 |
| [009 · Implementasikan registrasi akun](not-started/009-registrasi.md) | not-started | M3 | Syahdan | 006, 008 |
| [010 · Hubungkan login, access token dan profil](not-started/010-login-me.md) | not-started | M3 | Syahdan | 007, 009 |
| [011 · Terbitkan token transaksi dari body kanonik](not-started/011-prepare.md) | not-started | M3 | Syahdan | 004, 010 |
| [012 · Verifikasi dan simpan transaksi satu kali](not-started/012-simpan-transaksi.md) | not-started | M3 | Syahdan dan Sirojul | 006, 011 |
| [013 · Catat alasan penolakan API](not-started/013-log-penolakan.md) | not-started | M3 | Syahdan | 010, 012 |
| [014 · Otomatiskan U1–U8 pada profil](not-started/014-uji-akses.md) | not-started | M4 | Mahardika | 010, 013 |
| [015 · Otomatiskan U9–U11 dan kontrol transaksi valid](not-started/015-uji-integritas.md) | not-started | M4 | Mahardika | 012, 013 |
| [016 · Sediakan tiga endpoint pembanding tanpa database](not-started/016-endpoint-benchmark.md) | not-started | M4 | Mahardika dan Syahdan | 011 |
| [017 · Arahkan k6 ke skenario A, B dan C lokal](not-started/017-skrip-k6.md) | not-started | M4 | Mahardika | 016 |
| [018 · Tetapkan HTTPS lokal dan catat lingkungan pengukuran](not-started/018-protokol-uji.md) | not-started | M4 | Sirojul | 002 |
| [019 · Ukur overhead dan rangkum median hasil k6](not-started/019-hasil-performa.md) | not-started | M4 | Mahardika dan Fadella | 017, 018 |
| [020 · Verifikasi metode paper dan siapkan tabel hasil](not-started/020-metode-paper.md) | not-started | M4 | Fadella | 001 |
| [021 · Finalisasi laporan, presentasi dan repositori](not-started/021-laporan-demo.md) | not-started | M5 | Sirojul dan Fadella bersama tim | 014, 015, 019, 020 |

Indeks dibuat otomatis. Setelah memindahkan kartu, jalankan `python .agents/check-kanban.py --sync` dari akar proyek.
