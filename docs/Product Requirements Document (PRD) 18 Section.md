# Product Requirements Document (PRD) — 18 Section

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Nama kerja:** `robin-ahmad.studio`
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026 · **Pemilik:** Robin Ahmad

---

## 1. Ringkasan Produk

Satu halaman statis yang membuktikan satu orang bisa menutup enam disiplin — video/3D, konten, desain, penulisan, aplikasi, marketing — dan mengubah bukti itu menjadi percakapan. Bukan galeri, bukan CV. Alat penjualan.

**Kalimat posisi:** *One person, six roles, 0 MB of persuasion.*

## 2. Masalah

Referensi membuktikan kemampuan visual dengan sangat mahal: **13,69 MB aset**, **satu breakpoint**, **nol metadata sosial/pencarian**, dan enam peran tersembunyi di dalam scroll stage. Pembeli yang memutuskan dalam <90 detik tidak mendapat bukti dalam waktu itu. Kontak hanya lewat LinkedIn.

## 3. Tujuan Produk

| ID | Tujuan | Metrik | Target |
|---|---|---|---|
| PG-1 | Terbaca dalam 5 detik | LCP 4G tersimulasi | < 1,2 dtk |
| PG-2 | Enam peran terbukti tanpa interaksi wajib | Peran terlihat di viewport awal | 6/6 |
| PG-3 | Kontak tanpa platform perantara | Klik `mailto` / salin | Berfungsi |
| PG-4 | Dapat dibagikan dengan benar | OG + Twitter + JSON-LD | Lengkap |
| PG-5 | Dapat diperbarui tanpa build | Waktu tambah proyek | ≤ 10 menit |
| PG-6 | Dapat diakses semua orang | Pelanggaran a11y serius | 0 |

## 4. Bukan Tujuan

Blog · CMS · autentikasi · mode terang · form kontak dengan backend · analitik · multi-bahasa penuh · animasi scroll-jacking · gambar stok · dependensi npm.

## 5. Persona (ringkas — rincian di CRD)

| Persona | Kebutuhan inti | Jalur di produk |
|---|---|---|
| P1 Dina, founder UMKM | "Ini siapa, bisa apa, bagaimana menghubungi" di ponsel | Hero → peran → kontak |
| P2 Bagas, agensi | Kualitas & peran untuk subkontrak | Peran → indeks kerja → studi kasus |
| P3 Sarah, rekruter | Validasi klaim teknis | Peran (aplikasi) → studi kasus Fluvow → JSON-LD |
| P4 Robin, pemilik | Update murah | Satu array `PROJECTS` |

## 6. Ruang Lingkup Rilis

**V1.0 (rilis ini):** satu halaman; tujuh blok: hero, peran, kerja, proses, perjalanan, kontak, footer. Pemilih peran interaktif. Penyaring kerja. Salin email. Tanpa gambar (indeks tipografis), satu kanvas halftone dekoratif.

**V1.1 (setelah ada gambar asli):** thumbnail per proyek di indeks kerja; tidak mengubah struktur.

**V2 (ditolak untuk sekarang):** halaman studi kasus terpisah per proyek. Butuh konten panjang yang belum ada.

## 7. User Stories

| ID | Sebagai | Saya ingin | Supaya | Prioritas |
|---|---|---|---|---|
| US-01 | P1 | melihat nama, peran, dan lokasi dalam satu layar | langsung tahu ini relevan | Must |
| US-02 | P1 | memilih satu peran dan melihat buktinya berubah | menilai kecocokan tanpa membaca semuanya | Must |
| US-03 | P2 | menyaring kerja per disiplin | fokus ke yang saya butuhkan | Should |
| US-04 | P2 | melihat peran + tahun + hasil per proyek | menilai kedalaman | Must |
| US-05 | P3 | membaca satu studi kasus produk (Fluvow) | memvalidasi klaim "bisa membangun app" | Must |
| US-06 | P1 | mengirim email dengan satu klik atau menyalin alamatnya | tidak menunda | Must |
| US-07 | P3 | membagikan tautan dan melihat kartu yang benar | konteks terbawa | Must |
| US-08 | semua | memakai situs dengan keyboard dan tanpa animasi | akses setara | Must |
| US-09 | P4 | menambah proyek dengan mengedit satu objek | hemat waktu | Must |
| US-10 | P1 | melihat proses kerja enam langkah | percaya pada konsistensi | Should |

## 8. Persyaratan Fungsional (ringkasan — rincian di FRD)

| ID | Fungsi |
|---|---|
| FR-01 | Pemilih enam peran: klik/tombol panah mengubah panel bukti (masalah, alat, contoh, tautan proyek terkait) |
| FR-02 | Penyaring indeks kerja per disiplin (Semua + 6), mengumumkan jumlah hasil |
| FR-03 | Salin email ke papan klip dengan konfirmasi visual & status hidup |
| FR-04 | Dialog studi kasus Fluvow (native `<dialog>`), fokusable, dapat ditutup Esc |
| FR-05 | Navigasi anchor dengan penanda bagian aktif |
| FR-06 | Tombol "Email me" membuka klien email dengan subjek terisi |
| FR-07 | Semua konten inti ada di HTML, bukan dihasilkan JS |
| FR-08 | Garis waktu perjalanan dengan tanggal nyata |
| FR-09 | Proses enam langkah dengan "my edge" per langkah |
| FR-10 | Kanvas halftone dekoratif, non-esensial, mati saat reduced-motion |

## 9. Persyaratan Non-Fungsional (ringkasan — rincian di QRD/TRD)

| ID | Persyaratan | Target |
|---|---|---|
| NFR-01 | Berat total halaman | ≤ 150 KB (HTML+CSS+JS+SVG) |
| NFR-02 | LCP / CLS / INP | < 1,2 dtk / < 0,02 / < 100 ms |
| NFR-03 | Permintaan jaringan pihak ketiga | 0 |
| NFR-04 | Breakpoint teruji | 390, 768, 1024, 1440 |
| NFR-05 | Kontras teks | ≥ 4,5:1 |
| NFR-06 | Pelanggaran a11y serius | 0 |
| NFR-07 | Berfungsi tanpa JS | Semua konten & tautan |
| NFR-08 | Kompatibilitas | 2 versi terakhir Chrome/Safari/Firefox/Edge |

## 10. Persyaratan Konten

Semua salinan **ditulis ulang** dari nol. Tidak ada kalimat, nama proyek, atau struktur kalimat Referensi yang disalin. Fakta yang dipakai (peran, entitas, kota, tanggal karier) adalah fakta tentang pemilik dan boleh dipakai; kata-katanya baru.

Aturan: tanpa klise AI ("elevate", "seamless", "unleash"); tanpa superlatif tanpa bukti; setiap angka harus dapat ditunjukkan pemilik; bahasa Inggris untuk isi, label Indonesia ditandai `lang="id"` bila muncul.

## 11. Persyaratan Desain (ringkasan — rincian di UIRD)

Arah: **editorial-teknis gelap**. Kanvas `#0B0B0C`, tinta `#F2F1ED`, satu aksen `#D9FF57`. Dua keluarga: display grotesque lebar (system stack + variabel), teks sans, mono untuk metadata. Skala tipe fluid. Grid 12 kolom, gutter fluid. Tanpa kartu bersudut bulat besar; hairline 1px. Gerak: hanya `transform`/`opacity`, hormati reduced-motion.

Satu momen khas: **pemilih peran** yang mengubah panel bukti — interaksi yang memberi informasi, bukan dekorasi.

## 12. Persyaratan Teknis (ringkasan — rincian di TRD)

HTML tunggal + `<style>` + `<script>` inline; tanpa framework; tanpa permintaan jaringan; `content-visibility` untuk blok bawah; data proyek dalam satu array; SVG inline untuk ikon dan OG image; kanvas 2D untuk halftone. Hosting statis apa pun.

## 13. Ketergantungan & Asumsi

| # | Ketergantungan | Risiko bila gagal |
|---|---|---|
| D1 | Alamat email yang aktif | CTA utama mati → fallback LinkedIn |
| D2 | URL domain final | OG/canonical memakai host sementara |
| D3 | Fakta karier & angka hasil | Konten harus kualitatif, bukan karangan |
| D4 | Gambar proyek (V1.1) | V1 tetap utuh tanpa gambar |

## 14. Rencana Rilis & Tonggak

| Tonggak | Isi | Kriteria keluar |
|---|---|---|
| M1 | Dokumen (9 berkas) | Disetujui |
| M2 | Halaman V1 lengkap | Semua FR berfungsi |
| M3 | Verifikasi | QRD lulus, audit `must-fix 0` |
| M4 | Metadata & tayang | OG/JSON-LD/robots/sitemap terverifikasi |

## 15. Metrik Keberhasilan

| Metrik | Cara ukur | Target 90 hari |
|---|---|---|
| LCP | Lighthouse 4G tersimulasi | < 1,2 dtk |
| Berat halaman | DevTools transfer | ≤ 150 KB |
| Klik kontak | Tanpa analitik: pemilik menanyakan asal saat membalas | ≥ 1/pekan |
| Waktu update proyek | Uji tambah satu proyek | ≤ 10 menit |
| Pelanggaran a11y serius | Audit otomatis + uji keyboard manual | 0 |

## 16. Risiko Produk

| ID | Risiko | Mitigasi |
|---|---|---|
| PR-1 | Terlalu bersih → terasa template | Pemilih peran sebagai momen khas; tipografi editorial; indeks kerja bernomor |
| PR-2 | Tanpa gambar terasa kosong | Halftone + indeks tipografis padat informasi; gambar menyusul tanpa ubah struktur |
| PR-3 | Interaksi peran membingungkan | Semua peran terbaca juga tanpa interaksi; pemilih hanya memperdalam |
| PR-4 | Konten Indonesia di situs Inggris | Label Indonesia ditandai `lang="id"`, salinan utama Inggris |

## 17. Pertanyaan Terbuka

| # | Pertanyaan | Pemilik | Tenggat |
|---|---|---|---|
| Q1 | Alamat email publik mana yang dipakai? | Robin | Sebelum M4 |
| Q2 | Domain final? | Robin | Sebelum M4 |
| Q3 | Angka hasil Fluvow (45K+ views) boleh dipakai? | Robin | Sebelum M2 |
| Q4 | Gambar proyek tersedia kapan? | Robin | V1.1 |

## 18. Lampiran: Matriks Keterlacakan

| Tujuan | Cerita | Fungsi | Uji (SRS) |
|---|---|---|---|
| PG-1 | US-01 | FR-07 | T-01, T-02 |
| PG-2 | US-02 | FR-01 | T-03 |
| PG-3 | US-06 | FR-03, FR-06 | T-05 |
| PG-4 | US-07 | (TRD §7) | T-08 |
| PG-5 | US-09 | FR-07 (data tunggal) | T-09 |
| PG-6 | US-08 | FR-01, FR-04 | T-06, T-07 |

---
*Dokumen terkait: [MRD](Market%20Requirements%20Document%20(MRD).md) · [CRD](Customer%20Requirements%20Document%20(CRD).md) · [BRD](Business%20Requirements%20Document%20(BRD).md) · [UIRD](User%20Interface%20Requirements%20Document%20(UIRD).md) · [FRD](Functional%20Requirements%20Document%20(FRD).md) · [TRD](Technical%20Requirements%20Document%20(TRD).md) · [QRD](Quality%20Requirements%20Document%20(QRD).md) · [SRS](Software%20Requirements%20Specification%20(SRS).md)*
