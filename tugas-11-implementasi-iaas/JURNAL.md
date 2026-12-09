# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: Backup Otomatis Terjadwal menggunakan daemon cron dan utilitas rsync (atau tar). Skenario ini dipilih karena mencerminkan kebutuhan operasional fundamental di server perusahaan untuk mencegah kehilangan data penting secara otomatis tanpa intervensi manual. Selain itu, skenario ini sangat merepresentasikan model IaaS—di mana administrator mengonfigurasi penjadwalan dan utilitas langsung pada lapisan sistem operasi—serta memudahkan proses verifikasi dan pembuktian secara objektif melalui kemunculan direktori/arsip backup baru sesuai jadwal yang ditentukan.

## Kendala saat build/run
- ...

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/):
   1. **Build Image & Provisioning Awal (`01-docker-build-dan-02-provisioning.png`):** Docker image `foodgo-custom-vm` berbasis Ubuntu 22.04 berhasil dibangun dengan paket `cron`, `rsync`, dan `curl`. Saat container `vm-test` dijalankan pertama kali, skrip `provision.sh` otomatis membuat direktori sumber `/data/penting`, mendaftarkan jadwal `cron` tiap 1 menit, dan mengaktifkan layanan `cron`.
     2. **Eksekusi Backup Terjadwal (`03-backup-berjalan.png`):** Pengecekan melalui `docker ps`, isi direktori `/data/backup`, dan `docker logs vm-test` membuktikan bahwa daemon `cron` berjalan otomatis setiap menit dengan menghasilkan direktori backup berurutan sesuai stempel waktu (`backup-20261209-075001`, `075101`, dan `075201`).
     3. **Verifikasi Perubahan Data & Retensi Backup (`04-data-berubah-terbackup.png` & `04-data-berubah-terbackup.png.png`):** Saat data baru (pesanan baru `999`) ditambahkan ke `/data/penting/pesanan.txt`, siklus `cron` berikutnya berhasil menyinkronkan perubahan data tersebut ke folder backup terbaru, serta tercatat total 5 direktori backup berurutan (`081301` hingga `081701`) yang tercipta secara konsisten setiap menit.
<img width="1392" height="160" alt="04-data-berubah-terbackup" src="https://github.com/user-attachments/assets/8d09f657-d858-45dc-bd7c-e45bd434dda8" />
<img width="1307" height="155" alt="04-data-berubah-terbackup png" src="https://github.com/user-attachments/assets/04028f2d-15d0-49a5-8c18-aac0e70b1f1e" />
<img width="1040" height="416" alt="03-backup-berjalan" src="https://github.com/user-attachments/assets/5fd1ee66-84f0-47b1-9ea3-5fb7616a18b0" />
<img width="1388" height="732" alt="01-docker-build-dan-02-provisioning" src="https://github.com/user-attachments/assets/0fb695ef-9da1-4eb5-a452-8f6755c97876" />


## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
