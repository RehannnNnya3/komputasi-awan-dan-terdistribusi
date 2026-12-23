# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** [apakah ada masalah terkait satu codebase/version control di sini atau di alur kerja kelompok kalian sendiri?]

**Perbaikan:** [...]

## Factor II — Dependencies

**Temuan:** bad_app.py memakai library eksternal requests untuk mengirim notifikasi HTTP, tetapi proyek ini tidak mempunyai berkas deklarasi dependency (seperti requirements.txt) ataupun penguncian versi. Aplikasi mengasumsikan bahwa requests telah tersedia di lingkungan sistem, sehingga saat kode dijalankan di server atau komputer lain yang belum memilikinya (atau mempunyai versi berbeda), aplikasi berpotensi mengalami ModuleNotFoundError atau bug karena ketidakcocokan versi.

**Perbaikan:** membuat virtual environment, menginstal requests, dan mengunci seluruh versinya—beserta dependensi turunannya—ke dalam file app/requirements.txt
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
