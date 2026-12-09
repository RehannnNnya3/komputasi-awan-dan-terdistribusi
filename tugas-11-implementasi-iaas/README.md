# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.
- **Tanggung Jawab Penyedia Cloud:** Hanya mengelola infrastruktur fisik (*data center, server fisik, jaringan, penyimpanan dasar*) serta lapisan virtualisasi (*hypervisor*).

- **Tanggung Jawab Pengguna (Perusahaan):** Memegang kendali penuh mulai dari tingkat **Sistem Operasi (OS)**—seperti memilih distribusi Ubuntu 22.04, memperbarui repositori (`apt-get update`), dan menginstal paket sistem (`cron`, `rsync`, `curl`)—hingga mengelola *runtime* (Bash shell), konfigurasi daemon layanan latar belakang, serta menulis dan menjalankan skrip aplikasi/otomasi (`provision.sh`) sendiri.

- **Perbedaan dengan PaaS/SaaS:**
  - **PaaS (Platform as a Service):** Pengguna hanya mengunggah kode aplikasi tanpa perlu mengurus instalasi OS atau daemon penjadwalan seperti `cron`.
  - **SaaS (Software as a Service):** Pengguna hanya memakai aplikasi yang sudah jadi tanpa akses ke infrastruktur maupun sistem operasi di belakangnya.

2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).
- **Isolasi Kernel & Arsitektur:** Virtual Machine (VM) menjalankan *Guest OS* lengkap beserta kernelnya sendiri yang terisolasi penuh dari host melalui *hypervisor*. Sebaliknya, Docker container tidak memiliki kernel sendiri, melainkan berbagi (*share*) kernel langsung dengan sistem operasi host.

- **Overhead & Performa:** VM memiliki *overhead* sumber daya (RAM, CPU, penyimpanan) yang besar karena harus memvirtualisasi perangkat keras dan memuat seluruh OS saat *booting*. Docker container jauh lebih ringan, menggunakan memori lebih hemat, dan dapat menyala dalam hitungan detik.

- **Kesesuaian Use Case:**
  - **Container:** Lebih cocok untuk arsitektur *microservices*, CI/CD, lingkungan pengembangan yang konsisten, serta aplikasi yang membutuhkan skalabilitas cepat dengan *overhead* minimal.
  - **VM:** Lebih cocok untuk menjalankan aplikasi *monolithic* lama (*legacy*), kebutuhan isolasi keamanan tingkat tinggi (*multi-tenant* yang ketat), atau sistem yang menuntut kontrol penuh atas keseluruhan sistem operasi.

- **Kapan Simulasi Docker Tidak Cukup Merepresentasikan IaaS Asli:** Simulasi menggunakan Docker ini tidak memadai apabila perusahaan membutuhkan sistem operasi yang berbeda kernel dengan mesin host (misalnya menjalankan VM Windows di atas host Linux), membutuhkan kompilasi atau modifikasi modul kernel Linux kustom (*custom kernel tuning*), atau membutuhkan isolasi penuh di tingkat perangkat keras agar gangguan/celah keamanan pada satu *instance* tidak memengaruhi host.

3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?
 - **Spesifikasi Instance yang Dibutuhkan:** Karena beban kerja hanya menjalankan skrip otomasi ringan di latar belakang (seperti `cron`, `rsync`, atau `health check` berkala), spesifikasi komputasi yang dibutuhkan sangat kecil. Instance kelas pemula seperti AWS EC2 `t2.micro` (1vCPU, 1GB RAM) atau `t3.micro` (2 vCPU, 1GB RAM) sudah sangat mencukupi.

   - **Estimasi Biaya Jika Keluar dari Batas Free Tier:**
     Apabila kuota AWS Free Tier (750 jam/bulan selama 12 bulan pertama) habis atau terlampaui, perkiraan biaya *On-Demand* (mengacu pada tarif standar region Asia Pasifik/Singapura) adalah sebagai berikut:
     - **Biaya Compute (EC2 `t2.micro` / `t3.micro`):** Berkisar antara $0.0116 – $0.0132 per jam. Jika server menyala penuh selama 24 jam/hari (730 jam/bulan), biayanya sekitar $8.50 – $9.60 per bulan.
     - **Biaya Penyimpanan (Amazon EBS `gp3`):** Untuk volume penyimpanan standar sebesar 20 GB (tarif sekitar $0.08 – $0.096 per GB/bulan), biayanya berkisar $1.60 – $1.92 per bulan.
     - **Total Estimasi Kasar:** Sekitar $10 – $12 USD per bulan (atau setara Rp160.000 – Rp195.000 per bulan, di luar biaya data transfer keluar yang besar).


## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
