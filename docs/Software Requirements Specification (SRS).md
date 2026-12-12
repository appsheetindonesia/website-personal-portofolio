# Software Requirements Specification (SRS)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026
**Standar rujukan:** IEEE 830 (struktur), ISO/IEC 25010 (kualitas)

---

## 1. Pendahuluan

### 1.1 Tujuan
Menetapkan persyaratan perangkat lunak yang lengkap dan dapat diuji untuk satu halaman portofolio statis yang menggantikan https://robin-ahmad.netlify.app.

### 1.2 Lingkup
Satu berkas `index.html` dengan CSS/JS inline, satu `og.svg`, `robots.txt`, `sitemap.xml`. Tanpa backend, tanpa build, tanpa dependensi.

### 1.3 Definisi
- **Referensi** — situs benchmark.
- **Blok** — `<section>` semantik.
- **Peran** — salah satu dari enam disiplin.
- **Degradasi** — perilaku saat JS tidak tersedia.
- **Reduced-motion** — `prefers-reduced-motion: reduce`.

### 1.4 Referensi Dokumen
MRD, CRD, BRD, PRD, UIRD, FRD, TRD, QRD (folder `docs/`).

## 2. Deskripsi Keseluruhan

### 2.1 Perspektif Produk
Aplikasi mandiri, tanpa integrasi. Satu-satunya ketergantungan eksternal adalah host statis dan alamat email pemilik.

### 2.2 Fungsi Utama
Presentasi identitas; bukti enam peran; indeks kerja tersaring; studi kasus; proses; garis waktu; kontak.

### 2.3 Kelas Pengguna
Pengunjung (P1–P3), pemilik (P4), mesin pencari/perayap sosial (pengguna non-manusia).

### 2.4 Batasan
Satu berkas; tanpa font web; tanpa backend; tanpa analitik; konten Inggris dengan penanda bahasa Indonesia.

### 2.5 Asumsi
Lihat BRD §5 dan PRD §13.

## 3. Persyaratan Antarmuka Eksternal

| # | Antarmuka | Persyaratan |
|---|---|---|
| EI-1 | Browser | ES2022, CSS `clamp`, `color-mix`, `dialog`, `IntersectionObserver` |
| EI-2 | Email | `mailto:` dengan subjek/badan ter-encode |
| EI-3 | LinkedIn | Satu tautan keluar, `rel="noopener noreferrer"` |
| EI-4 | Perayap | `robots.txt`, `sitemap.xml`, OG, Twitter, JSON-LD |
| EI-5 | Clipboard | `navigator.clipboard.writeText` dengan fallback seleksi |

Tidak ada antarmuka lain. Tidak ada API.

## 4. Persyaratan Fungsional

Dirujuk dari FRD tanpa duplikasi isi:

| SRS | FRD | Ringkas |
|---|---|---|
| SF-01 | FR-01 | Enam peran, tablist WAI-ARIA, panah kiri/kanan |
| SF-02 | FR-02 | Filter disiplin + pengumuman hasil |
| SF-03 | FR-03 | Salin email + status |
| SF-04 | FR-04 | Dialog studi kasus native |
| SF-05 | FR-05 | Anchor + `aria-current` |
| SF-06 | FR-06 | `mailto` dengan subjek kontekstual |
| SF-07 | FR-07 | Satu sumber data proyek |
| SF-08 | FR-08 | Garis waktu enam entri |
| SF-09 | FR-09 | Proses enam langkah |
| SF-10 | FR-10 | Kanvas halftone dekoratif |
| SF-11 | FR-11 | Indikator baca |
| SF-12 | FR-12 | Kembali ke atas dengan fokus |

## 5. Persyaratan Non-Fungsional

| SRS | Kategori | Persyaratan | Verifikasi |
|---|---|---|---|
| SN-01 | Kinerja | LCP ≤ 1,2 dtk pada 4G tersimulasi | Lighthouse |
| SN-02 | Kinerja | Berat total ≤ 150 KB | DevTools |
| SN-03 | Kinerja | 0 permintaan jaringan eksternal | DevTools |
| SN-04 | Aksesibilitas | WCAG 2.2 AA; 0 pelanggaran serius | axe + manual |
| SN-05 | Aksesibilitas | Keyboard penuh; fokus terlihat | Uji T-06 |
| SN-06 | Aksesibilitas | Reduced-motion mematikan gerak | Uji T-07 |
| SN-07 | Keandalan | Berfungsi dari `file://` tanpa error | Uji T-01 |
| SN-08 | Keandalan | Berfungsi tanpa JS untuk konten & kontak | Uji T-05 |
| SN-09 | Portabilitas | Pindah host tanpa ubah kode | Uji T-10 |
| SN-10 | Keterpeliharaan | Tambah proyek ≤ 10 menit | Uji T-09 |
| SN-11 | SEO | Metadata lengkap, sitemap & robots 200 | Uji T-08 |
| SN-12 | Privasi | 0 cookie, 0 pelacak | Inspeksi |

## 6. Rencana Verifikasi (kasus uji)

| ID | Uji | Prosedur | Lulus jika |
|---|---|---|---|
| T-01 | Muat lokal | Buka `index.html` dari `file://` | Semua blok tampil; konsol bersih |
| T-02 | Kinerja | Lighthouse seluler, 4G | Perf ≥ 98; LCP ≤ 1,2; CLS ≤ 0,02 |
| T-03 | Tab peran | Klik tiap tab; gunakan panah/Home/End | Panel berganti; fokus mengikuti; `aria-selected` benar |
| T-04 | Filter | Klik tiap chip; klik All | Baris sesuai; pengumuman jumlah benar |
| T-05 | Tanpa JS | Nonaktifkan JS; muat ulang | Enam peran, semua proyek, `mailto`, tautan LinkedIn berfungsi |
| T-06 | Keyboard | Tab dari atas sampai akhir | Skip-link pertama; semua kontrol tercapai; fokus terlihat; dialog dapat ditutup Esc |
| T-07 | Reduced-motion | Aktifkan di OS; muat ulang | Tanpa transisi; kanvas statis; konten lengkap |
| T-08 | Sosial & SEO | Buka Post Inspector LinkedIn; `curl /robots.txt /sitemap.xml` | Kartu benar; kedua berkas 200 |
| T-09 | Tambah proyek | Tambah satu objek; jalankan `verify.py` | Muncul di indeks; skrip lulus; ≤ 10 menit |
| T-10 | Portabilitas | Salin 4 berkas ke host lain | Identik; tanpa ubah kode |
| T-11 | Lebar | 390 / 768 / 1024 / 1440 | Tanpa scroll horizontal; tanpa teks terpotong |
| T-12 | Kontras | Ukur semua pasangan teks/latar | ≥ 4,5:1 |
| T-13 | Email | Klik "Email me"; periksa subjek | Klien terbuka; subjek & badan terisi; encode benar |
| T-14 | Dialog | Buka, Tab di dalam, Esc | Fokus terperangkap; kembali ke pemicu; scroll terkunci |

## 7. Keterlacakan

| Sumber | SRS |
|---|---|
| MRD MR-01…08 | SN-01…03, SF-01…12, SN-04…08 |
| CRD CR-01…20 | SN-01…12 |
| BRD BR-01…10 | SF-03, SF-06, SN-03, SN-07, SN-11, SN-12 |
| PRD PG-1…6 | SN-01, SF-01, SF-03, SN-11, SN-10, SN-04 |
| UIRD §6, §12 | SF-01…12, T-11 |
| FRD §3 | SF-01…12 |

## 8. Lampiran: Perintah Verifikasi

```bash
# ukuran
wc -c index.html og.svg robots.txt sitemap.xml

# invarian data (QRD §4)
python -I verify.py index.html

# header tayang
curl -sI https://<domain> | head -20
curl -s https://<domain>/robots.txt
curl -s https://<domain>/sitemap.xml

# validasi HTML (opsional, butuh jaringan)
# https://validator.w3.org/nu/?doc=https://<domain>
```

---
*Akhir dokumen.*
