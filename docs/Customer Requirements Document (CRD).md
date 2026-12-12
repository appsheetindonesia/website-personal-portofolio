# Customer Requirements Document (CRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026

---

## 1. Metode

> **Batas bukti:** tidak ada korpus ulasan publik untuk sebuah portofolio personal. Karena itu dokumen ini **tidak** mengutip ulasan pengguna. Sumbernya dua, keduanya dapat diverifikasi:
> 1. **Audit langsung** halaman Referensi (HTML, CSS, JS, header HTTP, 64 aset) — 11 Des 2026.
> 2. **Pola tugas pembeli** pada segmen S1–S3 dari MRD, dinyatakan sebagai asumsi, bukan kutipan.

Setiap persyaratan pelanggan di bawah dipetakan ke bukti audit atau ke tugas yang dinyatakan.

## 2. Persona

| # | Persona | Konteks | Waktu | Perangkat |
|---|---|---|---|---|
| P1 | **Dina**, founder UMKM | Butuh rebrand + konten + situs. Sedang membandingkan 4 kandidat di ponsel saat commute | 3–6 menit | Android, 4G, satu tangan |
| P2 | **Bagas**, produser agensi | Mencari subkontraktor untuk kampanye 3D + edit. Butuh lihat kualitas dan peran | 2 menit | Laptop kantor, koneksi cepat |
| P3 | **Sarah**, rekruter | Menyaring kandidat hybrid designer-engineer. Mengecek apakah klaim "bisa bikin app" benar | 90 detik | MacBook, banyak tab |
| P4 | **Robin** (pemilik) | Memperbarui proyek tiap 2–4 minggu tanpa build tool | 10 menit/bulan | Editor teks |

## 3. Jobs To Be Done

| ID | Ketika… | Saya ingin… | Supaya… |
|---|---|---|---|
| JTBD-1 | membuka tautan dari DM di ponsel | tahu dalam 5 detik ini siapa dan bisa apa | tidak menutup tab |
| JTBD-2 | menilai apakah orang ini benar bisa 3D *dan* coding | melihat bukti per peran, bukan klaim | tidak perlu wawancara untuk menyaring |
| JTBD-3 | siap menghubungi | satu jalur kontak yang tidak memaksa saya ke LinkedIn | tidak menunda |
| JTBD-4 | membagikan ke rekan | pratinjau tautan menampilkan nama, peran, gambar | rekan langsung paham konteksnya |
| JTBD-5 | (P4) menambah proyek baru | mengedit satu blok data, bukan 400 baris HTML | biaya perawatan mendekati nol |

## 4. Titik Gesek pada Referensi (dari audit)

| # | Gesek | Bukti terukur | Dampak ke persona |
|---|---|---|---|
| F1 | Halaman berat | 13,69 MB aset + 236 KB teks, 64 berkas | P1 di 4G: menunggu; berisiko tutup tab sebelum hero tampil |
| F2 | Rusak di lebar menengah | Hanya `@media (max-width:860px)` | P2 di laptop 1024–1280 dengan panel samping: layout padat |
| F3 | Enam peran butuh scroll panjang | Peran berada di dalam stage `pin` (`data-sc-span="4.6"`) | P3 tidak menemukan bukti peran dalam 90 detik |
| F4 | Tidak ada pratinjau tautan | Tidak ada `og:*`, `twitter:*`, `canonical` | P3/P2 melihat tautan telanjang; CTR turun |
| F5 | Tidak terbaca mesin pencari | Konten kunci di dalam `scrollcraft.js` (62 KB); `robots.txt` 404 | Nama & peran tidak terindeks |
| F6 | Video tanpa teks | 5 `<video>`, 0 `<track>` | Pengguna bisu/tuli kehilangan isi; audio otomatis mengganggu |
| F7 | Navigasi keyboard tidak lengkap | Tanpa skip-link; 5 section pin; kontrol kustom berbasis `div` | Pengguna keyboard tersesat di stage yang di-pin |
| F8 | Kontak hanya LinkedIn | Tidak ada `mailto`, tidak ada email, tidak ada form | JTBD-3 gagal untuk P1 |
| F9 | Font berat & satu tak termuat | 3 family Google Fonts; `--sc-font-display: "Instrument Sans"` dideklarasikan tetapi tidak di-import | Render tidak sesuai desain; ~200 KB unduhan tidak perlu |
| F10 | Tidak ada mode tanpa animasi selain `prefers-reduced-motion` | 2 blok reduced-motion, tetapi struktur tetap bergantung pada scroll progress | Pengguna dengan vestibular disorder tetap terkena pergeseran `pin` |

## 5. Persyaratan Pelanggan (CR)

Format: **CR-ID · Pernyataan · (sumber) · prioritas**

### 5.1 Kecepatan & akses

| ID | Persyaratan | Sumber | Prioritas |
|---|---|---|---|
| CR-01 | Halaman terbaca penuh <2 dtk di 4G; LCP <1,2 dtk | F1, JTBD-1 | Must |
| CR-02 | Tidak ada unduhan font pihak ketiga | F9 | Must |
| CR-03 | Tidak ada video yang diputar otomatis | F6 | Must |
| CR-04 | Tata letak benar pada 390/768/1024/1440 px | F2 | Must |

### 5.2 Isi & bukti

| ID | Persyaratan | Sumber | Prioritas |
|---|---|---|---|
| CR-05 | Enam peran terbaca tanpa scroll dan tanpa klik | F3, JTBD-2 | Must |
| CR-06 | Tiap peran menyebut: yang dikerjakan, alat, satu contoh | JTBD-2 | Must |
| CR-07 | Tiap proyek menyebut peran, tahun, hasil (angka bila ada) | JTBD-2 | Must |
| CR-08 | Daftar proyek bisa disaring per disiplin | JTBD-2 | Should |
| CR-09 | Perjalanan karier tampil sebagai garis waktu bertanggal | JTBD-2 | Should |

### 5.3 Kontak & distribusi

| ID | Persyaratan | Sumber | Prioritas |
|---|---|---|---|
| CR-10 | Ada `mailto:` dengan subjek terisi + tombol salin email | F8, JTBD-3 | Must |
| CR-11 | Ada tautan LinkedIn sebagai alternatif, bukan satu-satunya | F8 | Must |
| CR-12 | Pratinjau tautan lengkap (judul, deskripsi, gambar 1200×630) | F4, JTBD-4 | Must |
| CR-13 | Data terstruktur `Person` agar nama/peran terindeks | F5 | Should |

### 5.4 Aksesibilitas

| ID | Persyaratan | Sumber | Prioritas |
|---|---|---|---|
| CR-14 | Skip-link ke konten utama | F7 | Must |
| CR-15 | Semua kontrol dapat dioperasikan dengan keyboard dan terlihat fokusnya | F7 | Must |
| CR-16 | `prefers-reduced-motion` mematikan semua gerak non-esensial | F10 | Must |
| CR-17 | Konten Indonesia ditandai `lang="id"` | audit (0 atribut `lang="id"`) | Should |
| CR-18 | Kontras teks ≥ 4,5:1 (AA) di semua keadaan | — | Must |

### 5.5 Perawatan

| ID | Persyaratan | Sumber | Prioritas |
|---|---|---|---|
| CR-19 | Menambah proyek = menambah satu objek di satu blok data | JTBD-5 | Must |
| CR-20 | Satu berkas, tanpa build, tanpa dependensi, bisa dibuka dari `file://` | MR-08 | Must |

## 6. Yang Pelanggan Tidak Minta (dan karena itu tidak dibangun)

- Blog/CMS. Tidak ada bukti kebutuhan; menambah permukaan perawatan.
- Mode terang. Persona P2/P3 menilai di layar terang, tetapi Referensi gelap dan itu bagian dari identitas; biaya ganda token tidak sepadan.
- Form kontak dengan backend. `mailto` + salin sudah menutup JTBD-3 dengan nol infrastruktur.
- Analitik pihak ketiga. Privasi P1 lebih berharga daripada satu metrik.
- Multi-bahasa penuh. Konten Inggris (pasar agensi) + label Indonesia seperlunya.

## 7. Kriteria Penerimaan Pelanggan

| # | Uji | Lulus jika |
|---|---|---|
| A1 | Buka di Android 4G tersimulasi | Hero + enam peran terlihat tanpa scroll horizontal, <2 dtk |
| A2 | Tab dari awal halaman | Fokus mencapai konten utama dalam 1Tab; setiap kontrol terlihat fokusnya |
| A3 | Matikan animasi di OS | Tidak ada pergeseran otomatis; semua konten tetap terbaca |
| A4 | Bagikan tautan ke LinkedIn/WhatsApp | Kartu menampilkan judul, deskripsi, gambar |
| A5 | Klik "Email me" | Klien email terbuka, subjek & badan terisi |
| A6 | Perkecil jendela ke 768px | Tidak ada teks terpotong / tumpang tindih |

## 8. Matriks Keterlacakan CR → MR

| CR | MR |
|---|---|
| CR-01, CR-02, CR-04 | MR-01, MR-08 |
| CR-05, CR-06 | MR-02 |
| CR-07, CR-08, CR-09 | MR-04 |
| CR-10, CR-11 | MR-03 |
| CR-12, CR-13 | MR-05, MR-06 |
| CR-14…CR-18 | MR-07 |
| CR-19, CR-20 | MR-08 |

---
*Dokumen terkait: [MRD](Market%20Requirements%20Document%20(MRD).md) · [FRD](Functional%20Requirements%20Document%20(FRD).md) · [UIRD](User%20Interface%20Requirements%20Document%20(UIRD).md)*
