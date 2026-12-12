# Business Requirements Document (BRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026

---

## 1. Latar Belakang Bisnis

Robin Ahmad menjual tiga hal sekaligus: dirinya sebagai operator kreatif (enam peran), dua entitas yang ia dirikan (Fluvow, Zafana Digital), dan satu keahlian baru yang belum ia tonjolkan (membangun produk digital end-to-end — Fluvow adalah buktinya). Referensi menjual hal pertama dengan sangat baik secara visual dan menjual hal ketiga paling lemah: pengunjung harus mengunduh 13,69 MB dan menggulir lima stage sebelum melihat bukti bahwa ia bisa membangun aplikasi.

Situs generasi ke-2 diposisikan sebagai **alat penjualan**, bukan galeri. Ukuran keberhasilannya adalah percakapan yang dimulai, bukan estetika.

## 2. Tujuan Bisnis

| ID | Tujuan | Metrik | Baseline | Target 90 hari |
|---|---|---|---|---|
| BO-1 | Menurunkan biaya akuisisi per percakapan | Unduhan halaman per kontak | 13,69 MB per kunjungan | ≤ 150 KB per kunjungan |
| BO-2 | Menaikkan konversi ke kontak | Sesi → klik kontak | Tidak terukur (hanya LinkedIn) | ≥ 6% |
| BO-3 | Meningkatkan rujukan dari tautan yang dibagikan | Klik dari pratinjau sosial | Tidak ada pratinjau | ≥ 25% sesi dari rujukan |
| BO-4 | Menegakkan klaim "bisa membangun produk" | Kunjungan ke studi kasus produk | Tersembunyi di dalam stage | ≥ 40% sesi membuka satu studi kasus |
| BO-5 | Menjaga biaya perawatan mendekati nol | Waktu update per proyek | Tidak diketahui | ≤ 10 menit |
| BO-6 | Menghilangkan risiko kepatuhan | Pelanggaran a11y serius | Tidak diaudit | 0 |

## 3. Pemangku Kepentingan

| Peran | Kepentingan | Otoritas |
|---|---|---|
| Robin Ahmad (pemilik & operator) | Situs mencerminkan kualitas kerjanya; bisa diupdate sendiri | Final |
| Fluvow / Zafana Digital (entitas) | Rujukan silang merek; tidak boleh terlihat seperti situs perusahaan | Konsultatif |
| Calon klien (S1) | Bukti & kontak cepat | Penerima manfaat |
| Agensi (S2) | Kapasitas & kualitas | Penerima manfaat |
| Rekruter (S3) | Validasi klaim teknis | Penerima manfaat |

## 4. Lingkup

**Termasuk**
- Satu halaman portofolio statis yang dapat di-host di host statis apa pun (Netlify, Vercel, GitHub Pages, S3).
- Sembilan dokumen persyaratan (MRD, CRD, BRD, PRD, UIRD, FRD, TRD, QRD, SRS).
- Aset gambar pratinjau sosial (SVG, bisa di-rasterisasi saat deploy).

**Tidak termasuk**
- CMS, panel admin, autentikasi.
- Blog, newsletter, komentar.
- Analitik pihak ketiga atau pelacakan apa pun.
- Versi multi-bahasa penuh.
- Pembayaran / pemesanan langsung.

**Batasan**
- Tanpa proses build. Berkas HTML/CSS/JS harus jalan apa adanya.
- Tanpa dependensi runtime (tidak ada npm, tidak ada CDN).
- Satu operator. Setiap keputusan harus bisa dijelaskan kepada satu orang, bukan komite.

## 5. Asumsi

| # | Asumsi | Dampak bila salah |
|---|---|---|
| A1 | Hosting statis gratis tersedia | Pindah host = ubah DNS saja, tidak ubah kode |
| A2 | Pengunjung utama berbahasa Inggris (klien agensi) dengan pemahaman Indonesia | Salinan utama Inggris; label Indonesia ditandai `lang` |
| A3 | Gambar proyek asli akan tersedia dan boleh dipakai | Tanpa gambar, situs tetap utuh: indeks tipografis, bukan kotak kosong |
| A4 | Domain sendiri akan dipakai sebelum peluncuran | Tanpa domain, `canonical` dan OG memakai URL host sementara |
| A5 | Nama "Robin Ahmad" tidak bermasalah merek | Bukan masalah teknis; diserahkan ke pemilik |

## 6. Analisis Biaya–Manfaat

| Pos | Biaya | Manfaat |
|---|---|---|
| Pengembangan | Waktu satu orang; tanpa lisensi | Aset yang bisa dipakai ulang bertahun-tahun |
| Hosting | Rp0 (statis) | — |
| Bandwidth | Turun ~99% per kunjungan | Lebih banyak sesi pada kuota gratis; pengalaman lebih baik di seluler |
| Perawatan | Satu blok data per proyek | Update 10 menit, bukan 1 jam |
| Risiko hukum | Nol aset pihak ketiga; salinan ditulis ulang | Tidak ada klaim pelanggaran hak cipta |
| Aksesibilitas | Sekali kerja, permanen | Membuka segmen yang selama ini tertutup (institusi, pemerintahan) |

Nilai sekarang bersih positif bahkan tanpa satu pun klien baru: penghematan bandwidth dan waktu perawatan membayar kembali biaya pembangunan.

## 7. Persyaratan Bisnis (BR)

| ID | Persyaratan | Sumber | Prioritas |
|---|---|---|---|
| BR-01 | Situs harus menghasilkan minimal satu jalur kontak yang tidak bergantung pada platform pihak ketiga | BO-1, BO-2 | Must |
| BR-02 | Situs harus menyajikan bukti kemampuan membangun produk (studi kasus Fluvow) dalam dua layar pertama | BO-4 | Must |
| BR-03 | Semua salinan dan aset harus milik pemilik atau dilisensikan; nol aset dari Referensi | Risiko R3 | Must |
| BR-04 | Situs harus dapat di-host pada host statis mana pun tanpa konfigurasi server | A1 | Must |
| BR-05 | Biaya perawatan per pembaruan proyek ≤ 10 menit | BO-5 | Must |
| BR-06 | Tidak ada pelacakan pihak ketiga; tidak ada cookie | Privasi | Must |
| BR-07 | Metadata sosial & pencarian wajib ada sebelum peluncuran | BO-3 | Must |
| BR-08 | Audit aksesibilitas otomatis: 0 pelanggaran serius | BO-6 | Must |
| BR-09 | Merek Fluvow/Zafana disebut sebagai bukti, bukan sebagai pemilik situs | Kepentingan entitas | Should |
| BR-10 | Situs harus tetap benar bila JavaScript gagal | Ketahanan | Must |

## 8. Risiko Bisnis

| # | Risiko | Kemungkinan | Dampak | Mitigasi |
|---|---|---|---|---|
| BR1 | Situs baru terlihat "lebih sederhana" daripada Referensi, dibaca sebagai kemunduran | Sedang | Tinggi | Kekhasan dipindah dari animasi ke isi: pemilih peran mengubah bukti, bukan hanya dekorasi. Bagian "before/after" tidak dipublikasikan; pemilik memutuskan |
| BR2 | Gambar asli tidak siap saat peluncuran | Tinggi | Sedang | Desain tidak bergantung pada gambar; indeks kerja tipografis adalah keadaan final yang sah, bukan placeholder |
| BR3 | Nama/domain bentrok | Rendah | Tinggi | Cek merek & domain sebelum peluncuran (lihat `/replica-brand` di masa depan) |
| BR4 | Klaim hasil tidak bisa dibuktikan | Sedang | Tinggi | Setiap angka harus berasal dari data pemilik; jika tidak ada, tulis kualitatif — jangan mengarang |
| BR5 | Situs jadi usang karena tidak ada yang memperbarui | Sedang | Sedang | Struktur data tunggal + komentar sebaris menandai tempat edit |

## 9. Rencana Peluncuran

| Fase | Isi | Keluar jika |
|---|---|---|
| F0 · Dokumen | 9 dokumen ini | Pemilik menyetujui |
| F1 · Bangun | HTML tunggal + aset SVG | Audit `must-fix 0` |
| F2 · Verifikasi | Uji 390/768/1024/1440, keyboard, reduced-motion, pratinjau tautan | Semua kriteria penerimaan SRS lulus |
| F3 · Tayang | Netlify + domain | `robots.txt`, `sitemap.xml`, OG terverifikasi |

## 10. Kriteria Sukses Bisnis

1. Biaya bandwidth per kunjungan turun ≥ 90% dibanding Referensi.
2. Setidaknya satu jalur kontak non-LinkedIn ada dan berfungsi.
3. Waktu update proyek ≤ 10 menit (diuji dengan menambah satu proyek).
4. Nol aset atau salinan berasal dari situs Referensi.
5. Situs dapat dipindahkan ke host lain dalam <15 menit tanpa perubahan kode.

---
*Dokumen terkait: [MRD](Market%20Requirements%20Document%20(MRD).md) · [PRD](Product%20Requirements%20Document%20(PRD)%2018%20Section.md) · [SRS](Software%20Requirements%20Specification%20(SRS).md)*
