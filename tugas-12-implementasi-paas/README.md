# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.

# Hasil Pengerjaan Kelompok

## 1. Link Aplikasi Aktif & Screenshot

- **Platform:** PythonAnywhere (free tier "Beginner", tanpa kartu kredit)
- **Aplikasi utama:** https://rehannnnnya3.pythonanywhere.com
- **Health check:** https://rehannnnnya3.pythonanywhere.com/health

Screenshot endpoint `/health` diakses dari browser (respons JSON `status: ok`):

![Endpoint /health](bukti/WhatsApp%20Image%202026-12-16%20at%2000.46.35.jpeg)

<!-- TODO: ambil ulang screenshot halaman utama (/) setelah Reload, harus tampil "Kelompok 1 - FoodGo" + waktu server, bukan "Hello from Flask!" -->
<!-- TODO: tambahkan screenshot dashboard PythonAnywhere (tab Web, konfigurasi WSGI, error log) ke folder bukti/ -->

## 2. Tanggung Jawab Kelompok vs Tanggung Jawab Platform

Tabel di bawah membandingkan apa yang kami kerjakan saat memakai PaaS (PythonAnywhere) dengan jika aplikasi yang sama dideploy manual di VM IaaS seperti pada Tugas 11.

| Aspek | Tanggung jawab kelompok (PaaS) | Tanggung jawab platform (PaaS) | Jika di IaaS (Tugas 11) |
|---|---|---|---|
| Kode aplikasi (`app.py`, rute `/` dan `/health`) | Kami tulis dan perbaiki sendiri | - | Kami sendiri |
| Dependensi Python (`requirements.txt`) | Kami tentukan daftar paketnya | Menyediakan lingkungan Python dan pip | Kami instal sendiri (venv, pip, versi Python) |
| Konfigurasi aplikasi ke server | Kami arahkan file WSGI ke folder proyek dan menekan **Reload** | Menyediakan mekanisme WSGI di tab Web | Kami pasang dan atur Gunicorn/uWSGI + Nginx/Apache |
| Web server | - | Disediakan dan dijalankan platform | Kami instal, konfigurasi, dan jaga tetap hidup |
| Sistem operasi dan *patching* keamanan | - | Dikelola platform | Kami update OS dan patch sendiri |
| Port dan *routing* | Tidak perlu memilih port publik | Platform memetakan domain ke aplikasi | Kami atur port, *reverse proxy*, dan *security group*/firewall |
| TLS/HTTPS | - | Sertifikat HTTPS disediakan otomatis di domain `*.pythonanywhere.com` | Kami urus sertifikat (mis. Let's Encrypt), pembaruan, dan konfigurasi |
| Hardware, jaringan, virtualisasi | - | Dikelola platform/penyedia | Hardware dan virtualisasi dikelola penyedia IaaS, jaringan dan firewall VM tetap kami atur |
| Log dan monitoring dasar | Kami baca log error untuk *debugging* | Platform menyediakan akses log di dashboard | Kami siapkan sendiri (file log, tools monitoring) |
| Keamanan di level aplikasi (validasi input, data sensitif, akun) | Tetap tanggung jawab kami | - | Tetap tanggung jawab kami |

**Kaitan dengan *Shared Responsibility*:** pada PaaS, batas tanggung jawab bergeser ke atas. Platform memegang infrastruktur, OS, dan runtime/web server, sedangkan kami hanya memegang lapisan **aplikasi dan konfigurasinya**. Pada IaaS, garis itu turun: yang dipegang penyedia hanya infrastruktur dasar, sementara OS ke atas menjadi urusan kami. Namun PaaS tidak membuat kami lepas tanggung jawab sepenuhnya. Pengalaman kami saat deploy (lihat `JURNAL.md`) menunjukkan hal itu: `/health` sempat error 404 karena file `app.py` di server tertimpa template bawaan dan konfigurasi WSGI belum menunjuk ke folder proyek yang benar. Platform sudah menjalankan server-nya, tetapi **menghubungkan kode kami ke server tetap tugas kami**.

## 3. Jika Aplikasi Butuh Library OS Khusus

**Apa yang terjadi di PaaS.** PaaS menyediakan lingkungan yang sudah jadi dan seragam bagi semua pengguna. Kami tidak punya akses *root* ke OS dan umumnya tidak bisa menginstal paket sistem sendiri (misalnya lewat `apt install`), memasang driver, atau mengubah kernel. Jika aplikasi bergantung pada library atau driver yang tidak ada di lingkungan itu, hasilnya biasanya build/start gagal atau muncul `ImportError`/error library saat aplikasi berjalan, dan kami tidak punya jalan keluar selain memilih paket yang didukung platform atau mengganti pendekatan.

**Contoh pada konteks FoodGo:**
- Mencetak struk ke printer *thermal* kasir yang butuh driver khusus di OS.
- Fitur rekomendasi makanan berbasis *machine learning* yang butuh GPU, driver, dan CUDA.
- Membuat PDF/laporan memakai tool sistem tertentu (mis. `wkhtmltopdf`) atau versi `ffmpeg` tertentu untuk memproses media.
- Layanan yang butuh port non-HTTP, proses latar belakang permanen, atau software pendukung (mis. Redis) yang berjalan langsung di server.

**Kapan IaaS atau kontainer custom lebih tepat daripada PaaS:**
1. Aplikasi butuh **akses root**, driver, atau modul kernel tertentu.
2. Perlu **instal software sistem dengan versi spesifik** yang tidak disediakan platform.
3. Perlu **kontrol penuh atas jaringan**, port, dan *firewall* (misalnya protokol selain HTTP).
4. Ada kebutuhan **kepatuhan/keamanan khusus** yang menuntut konfigurasi OS sendiri.
5. Beban stabil dan besar sehingga mengelola server sendiri bisa lebih hemat dibanding harga PaaS.

Jika masih ingin keuntungan PaaS tetapi butuh library OS khusus, opsi tengahnya adalah **kontainer custom** (Docker). Dengan kontainer, kami membungkus OS-level dependency sendiri di dalam image dan menjalankannya di platform yang mendukung kontainer, atau di VM IaaS. Sebaliknya, untuk aplikasi web/API standar seperti `app.py` kami (Flask dengan rute sederhana), PaaS sudah paling tepat karena kami cukup fokus pada kode.
