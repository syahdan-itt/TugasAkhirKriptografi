# 015 · Bandingkan perubahan data dan uji replay U9–U11

**Tahap** M4 · **PIC** Mahardika

**Prasyarat** 009, 012, 013

**Acuan** Tugas 4 §4.3 dengan penyesuaian §2.3

## Titik awal

U9 dan U10 versi lama memakai body terpisah. Catat adaptasi sebelum melaporkan hasil.

## Kriteria selesai

- [x] U9 membandingkan perubahan amount yang tetap valid secara skema pada A dan B. Kaitkan hasil B dengan U5 tanpa menghitungnya dua kali sebagai bukti independen.
- [x] U10 membandingkan perubahan sub pada A dan B. Tandai uji recipient asli tidak berlaku dalam kontrak lima atribut. Gunakan data yang belum pernah dikirim.
- [x] A menerima perubahan valid (200), B menolak perubahan tanpa MAC sah (422). U11 mengirim dua kali token valid yang sama. Hanya yang pertama berhasil, kedua ditolak (usulan 422).

## Cara memeriksa

Verifikasi log alasan, satu transaksi dan satu jti untuk U11 serta nol penulisan B untuk U9–U10. Catat ekspektasi dan hasil aktual terpisah.

## Bukti penyelesaian

- Berkas: `tests/test_integrity_comparison.py`.
- **Adaptasi dari PDF** (dicatat sesuai ANALISIS.md): U9/U10 versi lama memakai body terpisah dan recipient. Kontrak lima atribut tidak punya keduanya, sehingga U9 membandingkan perubahan `amount` (10.000 → 15.000) dan U10 membandingkan perubahan `sub` (`rekening-001` → `rekening-999`). Uji recipient asli tidak berlaku. Penolakan B pada U9/U10 memakai mekanisme yang sama dengan U5 (kartu 014), sehingga tidak dihitung sebagai bukti independen kedua; yang baru adalah perbandingan berdampingan dengan A. Data tiap kasus memakai jti baru yang belum pernah dikirim.
- Ekspektasi vs hasil aktual: U9 — A 200 (nominal 15.000 diterima), B 422 `token_invalid`, 0 baris tertulis, 1 log `token_invalid`; token asli yang tidak diubah tetap 200. U10 — sama untuk `sub`. U11 — kirim token valid yang sama dua kali: pertama 200, kedua 422 `jti_reused` (kode 422 adalah usulan), tepat 1 baris transaksi dan 1 baris jti, 1 log `jti_reused`. Ditambah: data yang ditandatangani ulang dengan kunci sah dan jti baru diterima (transaksi berbeda), dan A tanpa perlindungan replay (batasan terdokumentasi).
- Tes: `python -m pytest -q` → 99 passed, 7 skipped in 1.77s (skip = varian MySQL tanpa `TEST_MYSQL_URL`); `tests/test_integrity_comparison.py` → 5 passed.
