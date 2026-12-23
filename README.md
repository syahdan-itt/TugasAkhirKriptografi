# Transaction API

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
