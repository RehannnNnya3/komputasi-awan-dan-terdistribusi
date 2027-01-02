# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** Kode `bad_app.py` terikat pada satu lingkungan. `LOG_PATH` menunjuk ke folder milik `developer-a`, sedangkan `DATABASE_URL` dan `PAYMENT_API_KEY` hanya berlaku untuk satu deploy. Developer lain atau server staging harus mengubah kode sumber agar aplikasi bisa jalan, sehingga muncul beberapa versi kode yang berbeda. Ini bertentangan dengan prinsip satu codebase untuk banyak deploy.

Kredensial di dalam kode juga ikut tersimpan di riwayat Git, dan tetap ada di sana meskipun barisnya dihapus pada commit berikutnya.

Dari satu file ini saja tidak bisa dipastikan apakah aplikasinya sudah dilacak di version control.

**Perbaikan:** Semua nilai yang berbeda antar-lingkungan dikeluarkan dari kode, sehingga `fixed_app.py` yang sama bisa dipakai di laptop, staging, dan produksi. `.gitignore` ditambahkan agar `.env`, `.venv/`, dan file log tidak ikut ter-commit. Pada aplikasi nyata, password dan API key yang pernah ter-commit juga harus diganti (rotasi).

## Factor II — Dependencies

**Temuan:** `bad_app.py` mengimpor `requests`, yang bukan bagian dari pustaka standar Python, tetapi tidak ada `requirements.txt` yang mendeklarasikannya. Di lingkungan bersih, aplikasi langsung gagal:

```
ModuleNotFoundError: No module named 'requests'
```

Tanpa versi yang dikunci, tiap mesin juga bisa memasang versi `requests` yang berbeda.

**Perbaikan:** `app/requirements.txt` dibuat dengan versi terkunci, termasuk paket yang dibutuhkan oleh `requests`:

```
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
requests==2.34.2
urllib3==2.8.1
```

Dependency diisolasi dengan virtual environment (`python -m venv .venv`), sehingga tidak bergantung pada paket yang kebetulan terpasang di sistem.

## Factor III — Config

**Temuan 1:** Kredensial dan endpoint berikut hardcoded:

| Lokasi | Masalah | Dampak |
|---|---|---|
| `DATABASE_URL` | Username, password, dan host database tertulis di kode | Siapa pun yang bisa membaca repo mendapat akses login database |
| `PAYMENT_API_KEY` | API key berawalan `sk_live_`, yang mengindikasikan key produksi | Bisa disalahgunakan untuk mengakses payment gateway |
| URL di `requests.post(...)` | Endpoint payment gateway tertulis di dalam fungsi | Tidak bisa diarahkan ke sandbox tanpa mengubah kode |
| `print(...)` di blok `__main__` | `DATABASE_URL` dicetak utuh | Password ikut masuk ke output dan log |

**Perbaikan 1:** Ketiga nilai dibaca dari environment variable `DATABASE_URL`, `PAYMENT_API_KEY`, dan `PAYMENT_API_URL` lewat fungsi `ambil_env()`. Tidak ada nilai default, sehingga aplikasi berhenti dengan pesan jelas jika ada yang belum diset. Log hanya menampilkan host database, bukan URL lengkap. Daftar variabel didokumentasikan di `.env.example` tanpa nilai asli.

**Temuan 2:** `LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"` adalah path absolut di laptop satu developer. Di mesin lain, aplikasi gagal saat menulis log:

```
FileNotFoundError: [Errno 2] No such file or directory: '/Users/developer-a/foodgo/logs/app.log'
```

**Perbaikan 2:** `LOG_PATH` dihapus. `catat_log()` sekarang menulis ke stdout lewat modul `logging`, sehingga tidak membutuhkan folder tertentu. Penyimpanan log menjadi urusan lingkungan tempat aplikasi berjalan (sejalan dengan Factor XI — Logs).

## Ringkasan Perubahan di `fixed_app.py`

| `bad_app.py` | `fixed_app.py` | Faktor |
|---|---|---|
| `DATABASE_URL` hardcoded | Dibaca dari env var `DATABASE_URL` | I, III |
| `PAYMENT_API_KEY` hardcoded | Dibaca dari env var `PAYMENT_API_KEY` | I, III |
| URL payment gateway hardcoded | Dibaca dari env var `PAYMENT_API_URL` | III |
| `LOG_PATH` ke folder `developer-a` | Dihapus, log ditulis ke stdout | I, III |
| `requests` tidak dideklarasikan | Dikunci di `requirements.txt` | II |
| Mencetak `DATABASE_URL` lengkap | Hanya mencetak host database | III |
| Tidak ada pemeriksaan config | Berhenti saat start jika env var belum diset | III |
| `requests.post` tanpa batas waktu | Ditambah `timeout=10` | Perbaikan tambahan |
