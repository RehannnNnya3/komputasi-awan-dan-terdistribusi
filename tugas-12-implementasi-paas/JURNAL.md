# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform & alasan: Python Anywhere, karena free tier dan tidak perlu daftar kartu. Untuk Render masih harus mendaftar kartu

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya: error saat membuka pythonanywhere.com/health , error 404. berkas app.py di server PythonAnywhere tertimpa oleh template bawaan (Hello from Flask!) yang hanya memiliki rute /, serta berkas konfigurasi WSGI (/var/www/rehannnnnya3_pythonanywhere_com_wsgi.py) belum memuat rute
- Solusinya Mengarahkan berkas konfigurasi WSGI ke direktori /home/RehannnNnya3/komputasi-awan-dan-terdistribusi/tugas-12-implementasi-paas/app, mengembalikan isi app.py sesuai versi repositori Git dengan perintah git checkout -- app.py, lalu menekan tombol Reload di tab Web hingga endpoint /health berhasil mengembalikan respons JSON

## Link aplikasi aktif
- Aplikasi Utama: https://rehannnnnya3.pythonanywhere.com
- Endpoint Health Check: https://rehannnnnya3.pythonanywhere.com/health

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
