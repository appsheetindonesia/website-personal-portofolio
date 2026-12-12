# User Interface Requirements Document (UIRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026

---

## 1. Prinsip Antarmuka

1. **Bukti sebelum dekorasi.** Setiap elemen visual harus menjawab "apa yang bisa ia lakukan". Animasi tanpa informasi dihapus.
2. **Satu momen khas, bukan enam.** Pemilih peran adalah satu-satunya interaksi besar. Sisanya tenang.
3. **Tipografi adalah gambar.** Tanpa foto, hierarki tipe harus cukup kaya untuk terasa penuh.
4. **Hairline, bukan kotak.** Pemisah 1px; tanpa kartu berbayang, tanpa sudut bulat besar.
5. **Diam secara default.** Tidak ada autoplay, tidak ada marquee, tidak ada pinned scroll.

## 2. Arah Visual

| Aspek | Keputusan | Alasan |
|---|---|---|
| Suasana | Editorial-teknis, gelap, seperti halaman majalah yang dicetak di terminal | Membedakan dari template SaaS terang; melanjutkan identitas gelap Referensi tanpa meniru tata letaknya |
| Kanvas | `#0B0B0C` | Hitam hangat; lebih lembut dari `#000` |
| Permukaan | `#121214` | Untuk panel bukti dan dialog |
| Tinta | `#F2F1ED` | Off-white; kontras 17,9:1 |
| Tinta lembut | `#A3A29D` | Metadata; kontras 7,4:1 |
| Aksen | `#D9FF57` (lime) | Satu aksen, menandai keadaan aktif & tautan kunci |
| Tinta aksen | `#0B0B0C` | Teks di atas aksen; kontras 15,8:1 |
| Hairline | `rgb(242 241 237 / 12%)` | Pemisah |
| Radius | 0 untuk blok, 2px untuk kontrol kecil, 999px hanya untuk chip | Kesegaran editorial; tanpa "kartu SaaS" |
| Tinta redup | `#8C8B85` | Metadata paling lemah; 5,76:1 — lolos AA (versi awal `#6E6D69` gagal di 3,80:1) |

## 3. Tipografi

| Peran | Keluarga | Ukuran | Tracking | Leading |
|---|---|---|---|---|
| Display | `ui-sans-serif` stack, weight 800, `font-stretch` bila tersedia | `clamp(3.2rem, 11vw, 9rem)` | −0.045em | 0.88 |
| Judul bagian | sama, weight 700 | `clamp(2rem, 4.4vw, 3.6rem)` | −0.03em | 1.0 |
| Sub-judul | sama, weight 600 | `clamp(1.15rem, 1.6vw, 1.5rem)` | −0.01em | 1.25 |
| Teks | system sans | `clamp(1rem, 1.05vw, 1.125rem)` | 0 | 1.62 |
| Metadata / label | `ui-monospace` | `0.72–0.82rem` | 0.08em, uppercase | 1.4 |

Tanpa font web eksternal. `font-family` display mencoba `"Archivo"` lalu `"Helvetica Neue"` lalu stack sistem — pemilik boleh menambahkan Archivo lokal nanti tanpa mengubah CSS (variabel `--font-display`).

## 4. Grid & Spasi

- Basis 4px. Skala: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192.
- Ritme bagian: `clamp(4.5rem, 9vw, 9rem)`.
- Gutter: `clamp(1.25rem, 5vw, 5rem)`. Lebar maksimum konten 84rem; lebar baca 62ch.
- Grid 12 kolom; blok boleh menyeberang kolom, tidak boleh membuat kolom sempit <240px.

## 5. Struktur Halaman (urutan)

| # | Blok | Tujuan | Isi wajib |
|---|---|---|---|
| 0 | Nav | Orientasi | Nama, 5 anchor, CTA kontak |
| 1 | Hero | Siapa & bisa apa dalam 5 detik | Nama besar, peran utama, lokasi, satu kalimat, CTA utama + sekunder, fakta ringkas (3 metrik), kanvas halftone |
| 2 | Peran | Bukti enam disiplin | Enam tab; panel: judul peran, paragraf bukti, 3 alat, 1 contoh, tautan ke blok kerja |
| 3 | Kerja | Portofolio | Penyaring disiplin; indeks bernomor; tiap baris: judul, peran, tahun, hasil |
| 4 | Studi kasus | Validasi "bisa membangun produk" | Panel Fluvow: masalah, apa yang dibangun, hasil; tombol buka dialog |
| 5 | Proses | Kepercayaan pada konsistensi | Enam langkah bernomor, tiap langkah satu "my edge" |
| 6 | Perjalanan | Kredibilitas waktu | Garis waktu vertikal bertanggal dengan enam titik |
| 7 | Kontak | Konversi | Kalimat ajakan, tombol email, salin email, LinkedIn |
| 8 | Footer | Metadata | Nama, lokasi, entitas, tahun, tautan kembali ke atas |

## 6. Komponen (spesifikasi)

### 6.1 Nav
Tinggi 56px; sticky di atas; latar `color-mix(kanvas 80%, transparan)` + `backdrop-filter: blur(12px)`; hairline bawah. Item aktif: titik aksen 4px di kiri label. Di <768px: hanya nama + CTA; tautan bagian pindah ke `<details>` "Index" atau disembunyikan dengan `aria-label` tetap pada CTA.

### 6.2 Tombol
| Varian | Latar | Teks | Border | Padding |
|---|---|---|---|---|
| Primer | Aksen | Tinta aksen | tidak ada | 14px 22px |
| Sekunder | transparan | Tinta | 1px hairline kuat | 14px 22px |
| Ghost/ikon | transparan | Tinta lembut | tidak ada | 8px |

Fokus: `outline: 2px solid aksen; outline-offset: 3px`. Hover: primer → aksen 88% opacity; sekunder → hairline jadi aksen. Aktif: `translateY(1px)`.

### 6.3 Pemilih Peran
- Enam tombol berjajar (desktop) / dapat digulir horizontal (mobile) dengan `role="tablist"`.
- Panel `role="tabpanel"`; satu panel terlihat.
- Panah kiri/kanan memindah fokus antar tab (pola WAI-ARIA Tabs otomatis).
- Transisi panel: `opacity 160ms`, `translateY(6px→0)`, hanya saat tidak reduced-motion.
- Tanpa JS: keenam peran tetap tampil sebagai daftar (lihat §9).

### 6.4 Penyaring Kerja
Chip: Semua + 6 disiplin. Chip aktif: latar aksen, teks tinta aksen, `aria-pressed="true"`. Baris yang tersaring keluar dengan `display:none`; jumlah hasil diumumkan via `aria-live="polite"` ("4 projects"). Tanpa JS: semua baris tampil, chip disembunyikan.

### 6.5 Indeks Kerja (baris)
Grid: nomor (mono, 3ch) · judul + peran · hasil · tahun. Hairline antar baris. Hover: judul bergeser 4px ke kanan (transform saja). Fokus keyboard: sama dengan hover + outline.

### 6.6 Dialog Studi Kasus
`<dialog>` native; lebar `min(92vw, 56rem)`; latar permukaan; satu tombol tutup 44×44; `Esc` menutup; fokus masuk ke judul; fokus kembali ke pemicu saat ditutup. Tanpa JS: tautan ke `#fluvow` biasa (dialog tidak muncul).

### 6.7 Kanvas Halftone
Dekoratif (`aria-hidden`). Titik-titik dengan jarak 14px, radius bervariasi mengikuti gelombang sinus halus; warna tinta 8% opacity. Diam total saat reduced-motion atau `prefers-reduced-data`. Ukuran mengikuti elemen hero; DPR dibatasi 1,5.

### 6.8 Garis Waktu
Garis vertikal hairline; titik 8px di setiap entri; tanggal dalam mono; judul; satu kalimat. Titik terakhir (sekarang) memakai aksen.

## 7. Keadaan (States)

| Komponen | Default | Hover | Fokus | Aktif | Nonaktif | Kosong |
|---|---|---|---|---|---|---|
| Tombol | sesuai varian | opacity/hairline | outline aksen | translateY 1px | 40% opacity, `pointer-events:none` | — |
| Tab peran | tinta lembut | tinta penuh | outline | aksen + garis bawah | — | — |
| Chip filter | hairline | hairline kuat | outline | aksen | — | "No projects in this discipline" (teks, `aria-live`) |
| Salin email | sekunder | hairline kuat | outline | teks "Copied" 2 dtk | clipboard tidak tersedia → pilih teks otomatis | — |
| Dialog | tertutup | — | fokus di judul | — | — | — |

## 8. Gerak

| Kejadian | Gerak | Durasi | Easing |
|---|---|---|---|
| Panel peran berganti | opacity + translateY 6px | 160ms | `cubic-bezier(.2,.7,.2,1)` |
| Baris kerja hover | translateX 4px | 140ms | sama |
| Entri bagian saat masuk viewport | opacity 0→1, translateY 10px→0 | 420ms | sama, stagger 40ms per item |
| Kanvas halftone | fase sinus 0.4 rad/dtk | kontinu | linear |

Semua gerak dimatikan pada `prefers-reduced-motion: reduce`; kanvas digambar sekali statis.

## 9. Degradasi Tanpa JavaScript

- Peran: enam blok `<article>` tampil berurutan; tabbar disembunyikan; setiap blok tetap berisi bukti lengkap.
- Kerja: semua baris tampil; chip filter disembunyikan.
- Dialog: tombol menjadi anchor `#fluvow`; panel studi kasus ada di dalam dokumen.
- Salin email: tombol menjadi tautan `mailto:` biasa (sudah ada di sampingnya).

## 10. Aksesibilitas Antarmuka

- Skip-link "Skip to content" sebagai elemen fokus pertama.
- Urutan tab = urutan baca. Tidak ada `tabindex` positif.
- Nama aksesibel eksplisit untuk semua tombol ikon.
- `aria-live="polite"` untuk hasil filter dan status salin.
- Setiap blok adalah `<section aria-labelledby>`.
- Bahasa: `<html lang="en">`; potongan Indonesia diberi `lang="id"`.

## 11. Token (CSS Custom Properties)

```css
:root{
  --canvas:#0B0B0C; --surface:#121214; --surface-2:#17171A;
  --ink:#F2F1ED; --ink-soft:#A3A29D; --accent:#D9FF57; --accent-ink:#0B0B0C;
  --hairline:rgb(242 241 237/.12); --hairline-strong:rgb(242 241 237/.24);
  --font-display:"Archivo","Helvetica Neue",system-ui,sans-serif;
  --font-text:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --font-mono:ui-monospace,"SF Mono","Cascadia Mono",monospace;
  --r-sm:2px; --r-pill:999px;
  --sp-1:.25rem; --sp-2:.5rem; --sp-3:.75rem; --sp-4:1rem; --sp-5:1.5rem;
  --sp-6:2rem; --sp-7:3rem; --sp-8:4rem; --sp-9:6rem; --sp-10:8rem; --sp-11:12rem;
  --section:clamp(4.5rem,9vw,9rem); --gutter:clamp(1.25rem,5vw,5rem); --maxw:84rem;
  --ease:cubic-bezier(.2,.7,.2,1);
}
```

## 12. Titik Patah (Breakpoints)

| Lebar | Perilaku |
|---|---|
| ≥1280 (`xl`) | Grid 12; hero dua kolom (teks 7, kanvas 5); indeks kerja 4 kolom informasi |
| 1024–1279 (`lg`) | Hero 8/4; gutter lebih kecil |
| 768–1023 (`md`) | Hero satu kolom bertumpuk; nav menyusut; indeks kerja 2 baris per item |
| <768 (`sm`) | Satu kolom; gutter 20px; tipe display `clamp` bawah; tab peran dapat digulir horizontal |

Diuji juga di 390, 768, 1024, 1440.

## 13. Kriteria Penerimaan UI

| # | Uji | Lulus jika |
|---|---|---|
| U1 | 390px | Tidak ada scroll horizontal; hero memuat nama + peran + CTA tanpa scroll |
| U2 | 768px | Tidak ada teks terpotong; tab peran bisa dioperasikan |
| U3 | Keyboard | Tab mencapai skip-link → nav → tab peran (panah berfungsi) → filter → dialog → kontak |
| U4 | Reduced-motion | Tidak ada gerak; kanvas statis; konten tetap lengkap |
| U5 | Tanpa JS | Semua peran & proyek terbaca; `mailto` berfungsi |
| U6 | Kontras | Semua pasangan teks ≥4,5:1 (diukur dengan skrip) |

---
*Dokumen terkait: [PRD](Product%20Requirements%20Document%20(PRD)%2018%20Section.md) · [FRD](Functional%20Requirements%20Document%20(FRD).md) · [QRD](Quality%20Requirements%20Document%20(QRD).md)*
