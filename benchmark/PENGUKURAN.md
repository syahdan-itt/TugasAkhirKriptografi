# Protokol pengukuran lokal JESON (kartu 018)

## Lingkungan (laptop yang sama untuk A, B dan C)

| Item | Nilai |
|---|---|
| CPU | Intel Core 7 150U |
| RAM | 15,6 GB |
| OS | Windows 11 Home Single Language |
| Python / FastAPI / PyJWT | 3.15.3 (venv lokal; Docker memakai 3.12) / 0.165.2 / 2.10.1 |
| Server | `uvicorn index:app --workers 1` (1 worker, tanpa reload) |
| Database | tidak dipakai oleh `/bench/*` |
| Generator beban | k6, di laptop yang sama (loopback) |
| Protokol | HTTP lokal (lihat keterbatasan) |

Versi k6 dan hasil pengukuran aktual harus dicatat saat pengukuran dijalankan (k6 belum terpasang di mesin tempat berkas ini dibuat).

## HTTPS lokal

mkcert belum terpasang pada mesin ini sehingga HTTPS belum diverifikasi. Cara mencoba:

```powershell
winget install FiloSottile.mkcert
mkcert -install
mkcert -cert-file $env:TEMP\jeson.pem -key-file $env:TEMP\jeson-key.pem localhost
uvicorn index:app --ssl-certfile $env:TEMP\jeson.pem --ssl-keyfile $env:TEMP\jeson-key.pem
```

Simpan sertifikat dan kunci privat di luar repo. Jika HTTPS tidak dipakai, laporkan bahwa pengukuran memakai HTTP loopback sehingga tidak mencakup biaya TLS; overhead relatif B/C terhadap A tetap sebanding karena protokol sama.

## Menjalankan

```powershell
$env:JWT_SECRET = "<secret sintetis >= 32 byte>"
uvicorn index:app            # terminal 1
foreach ($r in 1..5) { foreach ($s in "A","B","C") { foreach ($v in 10,50,100) {
  k6 run -e SCENARIO=$s -e VUS=$v -e DURATION=60s -e JWT_SECRET=$env:JWT_SECRET `
    --summary-export benchmark/results/${s}_${v}_${r}.json benchmark/k6-bench.js } } }
python benchmark/summarize.py benchmark/results
```

Folder `benchmark/results/` berisi data mentah per percobaan; berkas `*.json` diabaikan Git oleh aturan `.gitignore`, jadi lampirkan hasil lewat laporan atau paksa dengan `git add -f` bila perlu.
