# Jurnal Proses — Tugas 9

## Diskusi deployment model
- Opsi yang dipertimbangkan dan kenapa akhirnya memilih salah satu: **Hybrid Cloud**

  Alasan pemilihan Hybrid Cloud berdasarkan karakteristik NIST (Kerahasiaan vs. Skalabilitas):
    - **Resource Pooling:** Alokasi *single-tenant* terisolasi pada *Private Cloud* negara menjamin kerahasiaan *master database* NIK, nama, alamat, dan biometrik, sedangkan *multi-tenant* pada *Public Cloud* digunakan khusus untuk lapisan *front-end* dan *API gateway* yang bersifat *stateless* guna menampung jutaan kueri secara bersamaan.
    - **Rapid Elasticity:** Fitur *auto-scaling* instan pada segmen *Public Cloud* mencegah *downtime* saat terjadi lonjakan akses tidak merata (seperti musim pemilu dan pendaftaran sekolah) tanpa membebani infrastruktur inti negara.
    - **Broad Network Access:** Memudahkan ribuan instansi dari berbagai lokasi (Dukcapil daerah, kepolisian, hingga perbankan untuk verifikasi KYC) mengakses layanan validasi data secara terstandar dan aman.
    - **On-Demand Self-Service:** Administrator Dukcapil pusat dapat memprovisikan kapasitas komputasi tambahan secara mandiri menjelang periode puncak tanpa menunggu proses pengadaan fisik yang lama.
    - **Measured Service:** Pencatatan kuota panggilan API (*API hits*) dan penggunaan komputasi secara presisi mendukung efisiensi biaya saat lonjakan musiman sekaligus menjadi dasar audit keamanan akses antar-instansi.

## Diskusi service model per komponen
| Komponen Sistem | Service Model | Lokasi Deployment | Alasan Teknis & Keamanan |
| :--- | :--- | :--- | :--- |
| **Core Database & Biometrik** (NIK, nama, alamat, sidik jari/wajah) | **IaaS** | Private Cloud (Negara) | Pemerintah memegang kendali penuh atas sistem operasi (*OS hardening*), enkripsi penyimpanan, dan keamanan jaringan. |
| **Layanan API Verifikasi KYC & Portal Publik** (cek status NIK/DPT) | **PaaS** | Hybrid / Public Cloud | Mendukung *auto-scaling* otomatis saat trafik melonjak serta *rate limiting* API tanpa membebani tim dengan pemeliharaan OS. |
| **Helpdesk & Monitoring Operasional** (dukungan operator daerah) | **SaaS** | Private / Gov-Cloud | Layanan siap pakai mempercepat operasional pendukung internal yang hanya memproses data agregat non-sensitif. |

## Kekurangan dan resiko
| Service Model & Komponen | Kekurangan | Risiko |
| :--- | :--- | :--- |
| **IaaS**<br>*(Core Database & Biometrik)* | Beban operasional tinggi karena tim IT pemerintah harus mengelola sendiri *patching* sistem operasi, konfigurasi *database*, *middleware*, hingga *backup*; membutuhkan SDM infrastruktur dengan keahlian teknis mendalam. | **Misconfiguration & Kerentanan OS:** Kesalahan pengaturan *firewall*, hak akses, atau keterlambatan *security patch* pada sistem operasi dapat membuka celah kebocoran langsung ke *master database* NIK dan biometrik. |
| **PaaS**<br>*(API Gateway KYC & Portal Publik)* | Kontrol terhadap lapisan OS dan konfigurasi jaringan tingkat rendah terbatas; berpotensi menimbulkan *vendor lock-in* akibat ketergantungan pada *runtime*, pustaka, atau layanan terkelola (*managed services*) spesifik milik penyedia. | **Ketergantungan Keamanan Runtime & Lonjakan Biaya:** Celah keamanan pada *platform/runtime* bergantung pada kecepatan *update* penyedia; selain itu, fitur *auto-scaling* tanpa batasan kuota ketat berisiko memicu pembengkakan biaya saat terjadi serangan DDoS atau lonjakan akses. |
| **SaaS**<br>*(Helpdesk & Monitoring Operasional)* | Kustomisasi fitur, tampilan, dan alur kerja sangat terbatas karena harus mengikuti desain bawaan vendor; integrasi mendalam dengan sistem internal Dukcapil yang spesifik sering kali sulit dilakukan. | **Gangguan Layanan & Eksposur Data Vendor:** Ketersediaan aplikasi bergantung sepenuhnya pada *uptime* penyedia; jika server vendor mengalami peretasan atau gangguan, operasional *helpdesk* terhenti dan data tiket operasional berisiko terekspos ke pihak ketiga. |

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
