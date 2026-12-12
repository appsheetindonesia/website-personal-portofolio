# Market Requirements Document (MRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app (disebut *Referensi*)
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026
**Status:** Disetujui untuk masuk fase PRD

---

## 1. Ringkasan Eksekutif

Referensi adalah portofolio satu halaman yang menjual satu orang sebagai enam peran sekaligus (video/3D, konten, desain, penulisan, aplikasi, marketing) dan sebagai founder dua produk (Fluvow, Zafana Digital). Kekuatannya: pengalaman visual yang tidak bisa ditiru template. Kelemahannya terukur: **13,69 MB aset**, **satu breakpoint responsif**, dan **nol metadata untuk mesin pencari maupun pratinjau tautan**.

Produk baru menargetkan ceruk yang sama — *hiring manager, klien agensi, dan calon mitra* yang menilai "bisa dipercaya mengerjakan end-to-end" — tetapi memenangkannya lewat **kecepatan, kedalaman bukti, dan aksesibilitas**, bukan lewat menambah animasi.

## 2. Definisi Pasar

Pasar bukan "semua orang yang punya portofolio". Pasar adalah pembeli jasa kreatif-teknis yang harus memilih di antara kandidat dalam <90 detik.

| # | Segmen | Ukuran | Yang mereka beli | Pemicu keputusan |
|---|---|---|---|---|
| S1 | Founder / UMKM yang butuh satu orang untuk brand + konten + web | Besar, tersebar, siklus 2–6 minggu | Kepastian bahwa satu orang bisa menutup seluruh rantai | Bukti hasil nyata + harga/kontak jelas |
| S2 | Agensi yang mensubkontrak produksi | Sedang, bernilai tinggi, berulang | Kapasitas + konsistensi visual | Studi kasus, peran jelas, tenggat |
| S3 | Rekruter / hiring manager untuk peran hybrid (designer-engineer, content lead) | Sedang, siklus panjang | Sinyal kompetensi lintas disiplin | Kedalaman teknis + bukti terukur |

Segmen prioritas: **S1**, karena Referensi sudah menarik mereka (satu CTA dominan "Work with me") tetapi tidak memberi jalur kontak selain LinkedIn.

## 3. Ukuran Pasar (asumsi eksplisit)

> **Peringatan kejujuran:** angka di bawah adalah model bottom-up untuk perencanaan, **bukan data pasar terverifikasi**. Tidak ada sumber pihak ketiga yang dikutip. Ganti dengan data primer sebelum dipakai untuk keputusan investasi.

| Lapis | Definisi | Estimasi |
|---|---|---|
| TAM | Freelancer kreatif-teknis Indonesia yang aktif memasarkan diri secara digital | Asumsi 250.000 orang |
| SAM | Yang memakai situs portofolio sendiri (bukan hanya Instagram/LinkedIn) | Asumsi 10% = 25.000 |
| SOM | Yang bersedia memakai ulang sistem ini dalam 12 bulan | Asumsi 1% dari SAM = 250 |

Kesimpulan: pasar cukup besar untuk membenarkan produk, terlalu kecil untuk membenarkan platform. **Produk harus berupa aset tunggal yang bisa dipakai ulang, bukan SaaS.**

## 4. Lanskap Kompetitif

| # | Pola | Kekuatan | Kelemahan yang bisa diserang |
|---|---|---|---|
| C1 | **Referensi** (situs sendiri, scroll theatre, metafora Photoshop/LAN party) | Sangat berkesan; menutup cerita "satu orang enam peran" dengan baik | Berat (13,69 MB); rusak di lebar menengah; tak terbaca mesin pencari; tak bisa diakses keyboard sepenuhnya |
| C2 | Behance / Dribbble | Distribusi & validasi sosial | Bukan narasi; tidak menjual "saya bisa menutup end-to-end" |
| C3 | Template portofolio SaaS (Framer/Webflow marketplace) | Cepat dipasang | Semua kandidat terlihat sama; nol diferensiasi |
| C4 | Linktree / satu halaman tautan | Nol friksi | Nol bukti |

**Celah:** tidak ada pesaing yang menggabungkan *narasi enam peran* (kekuatan C1) dengan *disiplin teknis yang bisa diverifikasi* (kelemahan C1). Itulah posisi produk baru.

## 5. Baseline Terukur Referensi

Diambil 11 Desember 2026 dari berkas yang dilayani publik.

| Metrik | Referensi | Ambang produk baru | Selisih |
|---|---|---|---|
| Berat total halaman pertama | 13,69 MB aset + 236 KB teks | ≤ 150 KB total | **−99%** |
| Berkas aset | 64 | 0 (tipografi + SVG + canvas) | −64 |
| Breakpoint | 1 (`max-width:860px`) | ≥ 4 (1440/1024/768/390) | +3 |
| Video bertakar teks | 0 dari 5 | 0 video otomatis | setara (lebih baik: tidak ada video) |
| `canonical` | tidak ada | ada | +1 |
| Open Graph / Twitter Card | tidak ada | ada | +2 |
| JSON-LD | tidak ada | ada (`Person`) | +1 |
| `robots.txt` / `sitemap.xml` | 404 / 404 | ada / ada | +2 |
| Skip-link | tidak ada | ada | +1 |
| Font family dimuat | 3 (+1 dideklarasikan tapi tak pernah di-import) | 0 (system stack) | −3 |
| Section di-scroll-jack | 5 | 0 | −5 |

## 6. Posisi (Positioning Statement)

> Untuk **founder dan agensi** yang butuh satu orang untuk menutup brand, konten, dan produk sekaligus, **portofolio ini** membuktikan enam peran itu dengan bukti yang bisa diperiksa — peran, perangkat, dan hasil per proyek — tanpa membuat perangkat lambat atau pengunjung menunggu.

Kalimat bukti (dipakai di hero): *"One person, six roles, 0 MB of persuasion."*

## 7. Go-to-Market

| # | Kanal | Aksi | Metrik |
|---|---|---|---|
| G1 | LinkedIn | Satu post per studi kasus, tautan ke anchor proyek | Klik → sesi |
| G2 | Fluvow & Zafana | Tautan "built by" di footer produk | Rujukan |
| G3 | Open Graph | Setiap tautan yang dibagikan tampil sebagai kartu | CTR tautan |
| G4 | Pencarian | JSON-LD + sitemap agar nama & peran terindeks | Kueri brand |

Bukan kanal: iklan berbayar, newsletter, marketplace.

## 8. Persyaratan Pasar (MR)

| ID | Persyaratan | Bukti/alasan | Prioritas |
|---|---|---|---|
| MR-01 | Halaman pertama harus dapat dinilai dalam <5 detik pada koneksi 4G | Pembeli memutuskan <90 detik; Referensi butuh unduh 13,69 MB | Must |
| MR-02 | Harus menjelaskan "enam peran" tanpa interaksi wajib | Di Referensi, enam peran tersembunyi di dalam jendela yang perlu di-scroll | Must |
| MR-03 | Harus punya jalur kontak non-LinkedIn | Referensi hanya menautkan LinkedIn | Must |
| MR-04 | Setiap proyek harus menyebut peran, tahun, dan hasil | Referensi hanya menampilkan thumbnail + judul | Should |
| MR-05 | Harus tampil sebagai kartu pratinjau saat tautan dibagikan | Tidak ada OG di Referensi | Must |
| MR-06 | Harus terbaca mesin pencari tanpa JavaScript | Konten Referensi bergantung 62 KB JS | Should |
| MR-07 | Harus bisa dipakai tanpa mouse dan tanpa animasi | 5 section scroll-jack, tanpa skip-link | Should |
| MR-08 | Harus bisa dioperasikan sebagai satu berkas tanpa build tool | Menurunkan biaya perawatan untuk satu orang | Must |

## 9. Risiko Pasar

| # | Risiko | Dampak | Mitigasi |
|---|---|---|---|
| R1 | "Terlalu bersih" dibaca sebagai "template" | Diferensiasi hilang | Satu momen khas: pemilih enam peran yang mengubah bukti di hero; bukan animasi, tapi isi |
| R2 | Tanpa gambar, portofolio terasa kosong | Kehilangan sinyal visual | Indeks kerja tipografis + satu kanvas halftone; gambar asli ditambahkan per proyek tanpa mengubah struktur |
| R3 | Konten orang lain dipakai ulang | Masalah hukum | Semua salinan ditulis ulang; tidak ada aset, logo, atau teks Referensi yang disalin |
| R4 | Pasar terlalu kecil | Usaha sia-sia | Aset tunggal tanpa biaya operasional; nilai tetap ada meski hanya dipakai satu orang |

## 10. Kriteria Lolos/Gagal

Produk dianggap memenuhi pasar jika, dalam 30 hari setelah tayang:

1. LCP < 1,2 dtk pada 4G tersimulasi, CLS < 0,02.
2. Berat total ≤ 150 KB, tanpa permintaan jaringan ke domain pihak ketiga.
3. Minimal satu jalur kontak non-LinkedIn terpakai.
4. Audit aksesibilitas otomatis: 0 pelanggaran serius.
5. Pratinjau tautan tampil benar di LinkedIn, X, WhatsApp.

---
*Dokumen terkait: [CRD](Customer%20Requirements%20Document%20(CRD).md) · [BRD](Business%20Requirements%20Document%20(BRD).md) · [PRD](Product%20Requirements%20Document%20(PRD)%2018%20Section.md)*
