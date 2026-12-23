# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** -

## Factor I — Codebase

**Temuan:** Konfigurasi khusus untuk setiap lingkungan, seperti kredensial database, API key, dan direktori lokal pengguna, masih tercampur langsung dalam codebase. Di sisi lain, proses kerja tim yang tidak konsisten menggunakan mekanisme clone atau pull dari repositori Git pusat, misalnya dengan menyalin file secara manual, dapat menyebabkan perbedaan versi kode antaranggota tim maupun antara lingkungan pengembangan dan deployment.

**Perbaikan:** Menggunakan satu repositori Git sebagai sumber utama (single source of truth) untuk seluruh lingkungan deployment, baik lokal, staging, maupun produksi. Selain itu, seluruh konfigurasi dan kredensial yang bersifat spesifik terhadap lingkungan dipisahkan ke dalam environment variable, sehingga satu codebase dapat digunakan di berbagai lingkungan tanpa perlu menggandakan atau mengubah kode sumbernya.

## Factor II — Dependencies

**Temuan:** bad_app.py memakai library eksternal requests untuk mengirim notifikasi HTTP, tetapi proyek ini tidak mempunyai berkas deklarasi dependency (seperti requirements.txt) ataupun penguncian versi. Aplikasi mengasumsikan bahwa requests telah tersedia di lingkungan sistem, sehingga saat kode dijalankan di server atau komputer lain yang belum memilikinya (atau mempunyai versi berbeda), aplikasi berpotensi mengalami ModuleNotFoundError atau bug karena ketidakcocokan versi.

**Perbaikan:** 
- certifi==2026.11.20
- charset-normalizer==3.5.3
- idna==3.22
- requests==2.34.2
- urllib3==2.8.1

## Factor III — Config

**Temuan 1:** [kredensial/endpoint apa yang hardcoded?]
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

**Temuan 2:** [path lokal apa yang hardcoded?]
**Perbaikan 2:** [...]

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
