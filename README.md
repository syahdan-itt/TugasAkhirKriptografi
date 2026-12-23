# Transaction API

## Menjalankan secara lokal

Gunakan Python 3.12 (minimum 3.11), buat virtual environment, lalu instal
dependensi yang versinya dikunci di `requirements.txt`:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Jalankan pengujian API dengan database SQLite memori dan secret sementara:

```powershell
python -m pytest
```

Fixture pengujian membuat ulang skema untuk setiap uji dan tidak menjalankan
lifespan aplikasi, sehingga tidak membuka `app.sqlite` atau database MySQL.

Isi `JWT_SECRET` di `.env` dengan secret acak minimal 32 byte. Buat nilai
hexadecimal acak menggunakan:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Jalankan API dengan `uvicorn index:app --reload`. Jika `DB_HOST` tidak diatur,
aplikasi memakai SQLite lokal (`app.sqlite`). Gunakan `python -m pip check`
untuk memeriksa dependensi.

Versi yang tercatat saat validasi: Python 3.15.3 di host dan k6 v2.4.0
(Windows AMD64). Docker image Python 3.12 berhasil dibangun dari `Dockerfile`.

## Menjalankan dengan Docker

Pastikan Docker Desktop sudah berjalan. Buat file `.env` dari template:

```powershell
Copy-Item .env.example .env
```

Ganti nilai `JWT_SECRET` dan password MySQL di `.env`. Secret JWT dapat dibuat
dengan perintah:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Kemudian build dan jalankan aplikasi:

```powershell
docker compose up --build
```

API tersedia di <http://localhost:8000> dan dokumentasi interaktif di
<http://localhost:8000/docs>. Hentikan container dengan `Ctrl+C`; untuk
menghapus container, jalankan `docker compose down`. Data MySQL tetap tersimpan
di volume Docker `mysql_data`; untuk menghapusnya juga, gunakan
`docker compose down --volumes`.

Jangan commit file `.env`; file tersebut berisi secret lokal. Ganti semua nilai
contoh sebelum menggunakan konfigurasi ini di lingkungan selain lokal.

Docker menjalankan Python 3.12 dan memakai MySQL melalui Compose. Pengujian
lokal dapat memakai SQLite sesuai rancangan Tugas 4; kedua mode database
menggunakan model SQLModel yang sama.

## Kontrak transaksi saat ini

Kedua endpoint menerima body yang sama:

```json
{
  "sender": "rekening-001",
  "recipient": "rekening-002",
  "amount": 10000
}
```

`amount` wajib berupa integer rupiah positif (bukan angka desimal atau string).
Klien mengirim access token pada header
`Authorization: Bearer <access-token>`. Pada `POST /transactions`, token
transaksi dikirim terpisah melalui `X-Transaction-Token`. Endpoint
`POST /transactions/prepare` dan `POST /transactions` sudah tercantum di
OpenAPI, tetapi sementara mengembalikan HTTP 501 sampai implementasi prepare
dan penyimpanan transaksi dikerjakan pada kartu berikutnya. Belum ada respons
sukses kosong.

Contoh body yang dapat dipakai untuk dokumentasi API tersedia di
`transaction-with-jwt.json` dan `transaction-without-jwt.json`.
