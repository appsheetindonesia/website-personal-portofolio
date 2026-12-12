# Technical Requirements Document (TRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026

---

## 1. Arsitektur

```
index.html                     satu halaman, HTML + <style> + <script> inline
├── <head>                     metadata, OG, JSON-LD, CSS
├── <body>
│   ├── skip-link
│   ├── <nav>                  5 anchor + CTA
│   ├── <main>
│   │   ├── #top    hero        h1, peran, CTA, halftone <canvas>
│   │   ├── #roles             tablist + 6 tabpanel
│   │   ├── #work              chip filter + 16 baris proyek + <noscript> salinan statis
│   │   ├── #fluvow            panel studi kasus + <dialog>
│   │   ├── #process           6 langkah
│   │   ├── #journey           6 entri
│   │   └── #contact           mailto, copy, LinkedIn
│   └── <footer>
├── og.png                     gambar pratinjau sosial 1200×630 (raster)
├── robots.txt
└── sitemap.xml
```

Tanpa folder `src/`, tanpa bundler, tanpa `node_modules`. Satu keputusan arsitektur: **tidak ada abstraksi yang tidak dipakai minimal dua kali.** Tidak ada sistem komponen, tidak ada template engine, tidak ada state manager. Interaksi ditulis sebagai tiga fungsi kecil.

## 2. Tumpukan Teknologi

| Lapis | Pilihan | Alasan |
|---|---|---|
| Markup | HTML5 | — |
| Gaya | CSS modern (custom properties, `clamp()`, `color-mix()`, grid) | Baseline 2024, didukung semua target |
| Perilaku | JavaScript ES2022, tanpa modul | Satu berkas; `defer` tidak diperlukan bila skrip di akhir body |
| Ikon | SVG inline | Nol permintaan jaringan |
| Gambar sosial | SVG → raster saat deploy (opsional) | Bisa dibuat tanpa alat desain |
| Hosting | Host statis apa pun | Tanpa konfigurasi server |

Ditolak: Tailwind (butuh build), React (berat untuk satu halaman), font web (NFR-03), GSAP/Lenis (gerak bisa dengan CSS + IO).

## 3. Kompatibilitas

- Chrome/Edge 111+, Safari 16.4+, Firefox 113+ (dua versi terakhir pada Des 2026).
- `color-mix()` dan `:has()` boleh dipakai; sediakan fallback warna solid untuk `color-mix` pada hairline.
- `dialog`, `IntersectionObserver`, `ResizeObserver`, `navigator.clipboard` — semua baseline; tetap ada jalur degradasi (FRD §4).
- Tidak ada dukungan IE / browser tanpa `dialog` selain fallback anchor.

## 4. Model Data

```js
const ROLES = [
  { id:"video",  label:"Video & 3D", headline:"…", body:"…",
    tools:["Blender","After Effects","DaVinci Resolve"],
    proof:{ label:"…", href:"#work" }, projectIds:["gt3","eclipse","lightbox","trisatya"] },
  // …6 total
];

const PROJECTS = [
  { id:"gt3", title:"Porsche 911 GT3 — 3D spot", discipline:"video", year:2026,
    role:"Model, lookdev, animation", result:"" },
  // …16 total, lihat FRD §5
];
```

Aturan: `PROJECTS[].discipline` ∈ `ROLES[].id`. `projectIds` di `ROLES` harus merupakan subset `PROJECTS[].id`. Kedua invarian ini **diuji** (lihat QRD §4).

Dirender saat muat ke `#work-list` oleh fungsi `renderWork()`. Salinan statis yang sama juga ditulis di `<noscript>` — ini duplikasi yang disengaja dan satu-satunya, karena konten harus terbaca tanpa JS (NFR-07).

## 5. Kinerja

| Teknik | Target |
|---|---|
| CSS kritis inline | Semua CSS inline (≈ 14 KB) — nol permintaan render-blocking |
| `content-visibility:auto` + `contain-intrinsic-size` pada blok setelah hero | Menunda layout blok bawah |
| `font-display` tidak relevan (tanpa font web) | — |
| Kanvas: DPR dibatasi `min(devicePixelRatio, 1.5)` | Batasi biaya piksel |
| `requestAnimationFrame` tunggal, dijeda saat `document.hidden` | Nol CPU di latar |
| Tidak ada `backdrop-filter` di selain nav | Biaya komposit terkendali |
| Target ukuran | HTML ≤ 60 KB, total ≤ 150 KB |
| LCP | Teks H1 (bukan gambar) → cepat secara inheren |

Anggaran per sumber daya: HTML 60 KB, SVG 20 KB, og.svg 8 KB, ikon 6 KB, favicon 1 KB. **Total ≤ 95 KB** sebelum konten proyek; plafon 150 KB.

## 6. Keamanan

- Tanpa backend, tanpa form POST, tanpa cookie, tanpa `localStorage`.
- Semua tautan keluar `rel="noopener noreferrer"`.
- Tidak ada `innerHTML` dengan data yang dapat berubah dari luar; render memakai `textContent` dan `createElement` atau template literal yang seluruhnya berasal dari konstanta di berkas.
- CSP disarankan saat deploy (lihat §8): `default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src 'self' data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'`.
- Tanpa dependensi pihak ketiga → nol rantai pasok.

## 7. SEO & Metadata

Diperlukan di `<head>`:

```html
<title>Robin Ahmad — creative builder &amp; founder, Semarang</title>
<meta name="description" content="…150–160 karakter…">
<link rel="canonical" href="https://<domain>/">
<meta property="og:type" content="website">
<meta property="og:title" content="…">
<meta property="og:description" content="…">
<meta property="og:image" content="https://<domain>/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person",
"name":"Robin Ahmad","jobTitle":"Creative builder and founder",
"address":{"@type":"PostalAddress","addressLocality":"Semarang","addressCountry":"ID"},
"knowsAbout":["3D animation","Video editing","Content strategy","Graphic design",
"Copywriting","Web apps"],"sameAs":["https://www.linkedin.com/…"]}</script>
```

`robots.txt`: `User-agent: *` / `Allow: /` / `Sitemap: https://<domain>/sitemap.xml`.
`sitemap.xml`: satu URL dengan `lastmod`.

## 8. Deployment

| Langkah | Perintah/aksi |
|---|---|
| 1 | Taruh `index.html`, `og.png`, `og.svg`, `robots.txt`, `sitemap.xml` di akar |
| 2 | Netlify: drag folder atau `netlify deploy --prod --dir .` |
| 3 | Domain: tambah di host, arahkan CNAME/A, aktifkan TLS otomatis |
| 4 | Verifikasi: `curl -I https://<domain>` → 200 + HSTS; render pratinjau tautan di LinkedIn Post Inspector |
| 5 | Header (netlify.toml, opsional): `/*  Cache-Control: public,max-age=0,must-revalidate` + CSP di §6 |

Rollback: host menyimpan deploy sebelumnya; satu klik.

## 9. Observabilitas

Tanpa analitik. Uji manual berbasis daftar:
- Lighthouse (mode seluler, 4G tersimulasi) → LCP/CLS/INP.
- `curl -s https://<domain> | wc -c` → berat HTML.
- Pemeriksa pratinjau tautan LinkedIn / opengraph.xyz.
- Uji keyboard penuh (lihat SRS T-06).
- Uji reduced-motion (lihat SRS T-07).

## 10. Batasan Teknis

| # | Batasan | Konsekuensi |
|---|---|---|
| T1 | Satu berkas | CSS/JS tumbuh di dalam HTML; jaga ≤ 60 KB dengan menghapus, bukan menambah |
| T2 | Tanpa font web | Tampilan display bergantung pada stack sistem; pemilik boleh menambahkan font lokal kelak lewat `--font-display` |
| T3 | Tanpa gambar di V1 | Kanvas halftone menggantikan peran gambar; bukan placeholder |
| T4 | Duplikasi data di `<noscript>` | Dua tempat untuk diedit saat menambah proyek; diterima demi NFR-07 |

## 11. Utang Teknis yang Disengaja

| Utang | Kapan dibayar |
|---|---|
| Duplikasi `PROJECTS` di `<noscript>` | Bila konten melampaui ~25 proyek, pindah ke generator kecil |
| ~~`og.svg` belum di-rasterisasi~~ | Selesai: dirasterisasi ke `og.png` 1200×630 |
| Tanpa CSP di berkas (hanya dokumentasi) | Saat deploy tahap 5 |
| Tanpa sistem tema ganda | Hanya jika ada bukti permintaan mode terang |

## 12. Kriteria Penerimaan Teknis

| # | Uji | Lulus jika |
|---|---|---|
| TT-1 | Muat dari `file://` | Semua blok tampil, tanpa error konsol |
| TT-2 | Muat tanpa jaringan | Sama seperti TT-1 (tidak ada permintaan eksternal) |
| TT-3 | Ukuran | HTML ≤ 60 KB; total ≤ 150 KB |
| TT-4 | Invarian data | Setiap `discipline` ada di `ROLES`; setiap `projectIds` ada di `PROJECTS` |
| TT-5 | Lighthouse | Perf ≥ 98, A11y ≥ 98, SEO 100, BP 100 (seluler) |
| TT-6 | Tanpa JS | Konten & tautan berfungsi |
| TT-7 | Validator HTML | 0 error |

---
*Dokumen terkait: [PRD](Product%20Requirements%20Document%20(PRD)%2018%20Section.md) · [QRD](Quality%20Requirements%20Document%20(QRD).md) · [SRS](Software%20Requirements%20Specification%20(SRS).md)*
