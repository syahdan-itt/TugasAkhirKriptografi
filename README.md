# TATA CARA BOOTING APLIKASI BACKEND
- Pastikan laptop sudah memiliki python versi 3.14 & nodejs
- Jalankan perintah di bawah ini untuk setup .env
```javascript
powershell>> node

const crypto = require('crypto')
console.log(crypto.randomBytes(32).toString('hex'))
```
lalu copy string random  atau kode acak yg ada dan ketik perintah berikut di terminal untuk menggenerate file .env
```
!\bin\bash
touch .env
```

lalu di dalam file .env, pastekan kode acak / key untuk hash jwt dengan keyword JWT_SECRET

```.env
JWT_SECRET=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

atau kalian bisa pakai password generator aja supaya lebih mudah alih alih pakai nodejs

### setelah itu kalian jalankan perintah ini di direktori project
```!/bin/bash
python -m venv venv
./venv/Scripts/activate

pip install -r requirements.txt
```