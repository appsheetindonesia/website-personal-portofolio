# Functional Requirements Document (FRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026

---

## 1. Cakupan Fungsional

Sembilan blok halaman, satu array data proyek, lima fungsi interaktif, dan satu jalur degradasi. Dokumen ini mendefinisikan **perilaku**, bukan implementasi (lihat TRD) atau tampilan (lihat UIRD).

## 2. Daftar Fungsi

| ID | Fungsi | Prioritas | Blok |
|---|---|---|---|
| FR-01 | Pemilih peran | Must | Peran |
| FR-02 | Penyaring indeks kerja | Should | Kerja |
| FR-03 | Salin email | Must | Kontak |
| FR-04 | Dialog studi kasus | Must | Studi kasus |
| FR-05 | Navigasi anchor + penanda aktif | Should | Nav |
| FR-06 | Tautan email terisi | Must | Kontak, Nav |
| FR-07 | Render data proyek dari satu sumber | Must | Kerja |
| FR-08 | Garis waktu karier | Should | Perjalanan |
| FR-09 | Blok proses enam langkah | Should | Proses |
| FR-10 | Kanvas halftone dekoratif | Could | Hero |
| FR-11 | Indikator kemajuan baca (hairline atas) | Could | Global |
| FR-12 | Tombol kembali ke atas | Could | Footer |

---

## 3. Spesifikasi Fungsi

### FR-01 · Pemilih Peran

**Tujuan:** membuktikan enam disiplin tanpa memaksa pengunjung membaca enam paragraf.

**Data:** enam objek peran, masing-masing `id, label, headline, body, tools[3], proof{label, href}, projectIds[]`.

**Perilaku**
1. Render tablist dengan enam tab; tab pertama aktif saat muat.
2. Klik/Enter/Space pada tab → panel berganti; tab mendapat `aria-selected="true"`, `tabindex="0"`; tab lain `tabindex="-1"`.
3. ArrowLeft/ArrowRight/Home/End memindah fokus antar tab; fokus berpindah juga memilih (pola automatic activation).
4. Panel menampilkan: headline peran, satu paragraf bukti (≤ 42 kata), tiga alat, satu bukti (contoh nyata + tautan ke baris kerja terkait), dan tautan "See the work →" yang menyaring indeks kerja ke disiplin itu lalu menggulir ke sana.
5. Panel berganti dengan transisi opacity/translate saat gerak diizinkan.
6. `aria-live` tidak dipakai untuk panel (tabpanel sudah dikaitkan); tidak ada pengumuman ganda.

**Kasus tepi**
- Tanpa JS: keenam panel tampil sebagai daftar artikel; tablist disembunyikan.
- Nama peran panjang di 390px: tabbar dapat digulir horizontal, tanpa scroll halaman.
- Klik tab yang sama → tidak ada perubahan (idempoten).

**Penerimaan:** Setiap tab menampilkan teks yang berbeda; fokus keyboard mengikuti panah; tanpa JS semua enam terlihat.

---

### FR-02 · Penyaring Indeks Kerja

**Tujuan:** membuat produser agensi menemukan bukti disiplin mereka dalam dua klik.

**Data:** `PROJECTS` = array objek `{id, title, discipline, year, role, result, href?}`.

**Perilaku**
1. Chip: `All` + enam disiplin. `All` aktif saat muat.
2. Klik chip → baris dengan `discipline` berbeda disembunyikan (`hidden`), chip aktif `aria-pressed="true"`.
3. Jumlah hasil diumumkan di `#filter-status` (`aria-live="polite"`): "4 projects".
4. Jika nol hasil: tampilkan baris teks "No projects in this discipline" dan chip `All` tetap dapat diklik.
5. Tautan dari FR-01 memasang filter disiplin yang sesuai.

**Kasus tepi**
- Proyek tanpa `discipline` dikenal → dimasukkan ke `all` tetapi tidak ke disiplin mana pun; dihitung di `All`.
- Tanpa JS: chip disembunyikan; semua baris tampil.

**Penerimaan:** Filter mengubah baris yang terlihat; jumlah diumumkan; `All` memulihkan.

---

### FR-03 · Salin Email

**Tujuan:** menghapus friksi "buka klien email atau salin manual".

**Perilaku**
1. Tombol "Copy email" menulis alamat ke clipboard.
2. Sukses → label tombol menjadi "Copied" selama 2 dtk, `aria-live="assertive"` mengumumkan "Email copied"; lalu kembali.
3. Gagal (clipboard ditolak/tidak tersedia) → alamat email di blok kontak diseleksi otomatis (Range/Selection API), label menjadi "Press Ctrl+C", `aria-live` mengumumkan instruksi.
4. Tidak ada izin yang diminta kecuali yang diperlukan `navigator.clipboard`.

**Kasus tepi**
- Konteks non-secure (`file://`): `navigator.clipboard` mungkin tidak ada → jalur 3.
- Email kosong/belum diisi (Q1 PRD): tombol disembunyikan; `mailto` juga disembunyikan; hanya LinkedIn tampil.

**Penerimaan:** Klik menghasilkan "Copied"; clipboard berisi alamat; jalur gagal menyeleksi teks.

---

### FR-04 · Dialog Studi Kasus

**Tujuan:** memberi satu bukti mendalam bahwa pemilik bisa membangun produk, tanpa halaman terpisah.

**Perilaku**
1. Tombol "Open the Fluvow case" membuka `<dialog>` via `showModal()`.
2. Dialog berisi: judul, ringkasan masalah (≤ 40 kata), empat butir "what I built", satu metrik hasil (hanya jika terverifikasi), dan tautan keluar ke `fluvow.com` / `app.fluvow.com` dengan `rel="noopener"`.
3. Fokus awal pada judul dialog (`tabindex="-1"`); `Esc` menutup; klik backdrop menutup; tombol tutup 44×44.
4. Saat ditutup, fokus kembali ke tombol pemicu.
5. Scroll halaman di belakang terkunci selama dialog terbuka (`overflow:hidden` pada `html`).
6. Tanpa JS / tanpa dukungan `dialog`: tombol adalah `<a href="#fluvow-panel">`; panel yang sama ada di dokumen.

**Kasus tepi**
- Metrik hasil tidak tersedia → baris metrik tidak dirender sama sekali (bukan "0").
- Dialog dibuka lalu halaman di-print → `@media print` menyembunyikan tombol tutup, menampilkan isi.

**Penerimaan:** Buka/tutup dengan keyboard; fokus kembali; tanpa JS tautan berfungsi.

---

### FR-05 · Navigasi Anchor + Penanda Aktif

**Perilaku**
1. Lima tautan: Roles, Work, Process, Journey, Contact (plus nama → atas).
2. IntersectionObserver menandai tautan bagian yang sedang terlihat; penanda = atribut `aria-current="true"` + titik aksen.
3. Klik tautan menggulir ke bagian dengan offset tinggi nav (menggunakan `scroll-margin-top` pada section; tanpa JS intervensi).
4. Di <768px tautan bagian berada di `<details>`; memilih tautan menutup `<details>`.

**Kasus tepi**
- Bagian lebih pendek dari viewport → penanda memakai bagian dengan area terbesar di viewport.
- Tanpa JS: tautan tetap anchor biasa.

**Penerimaan:** Penanda berpindah sesuai scroll; tidak ada lompatan tertutup nav.

---

### FR-06 · Tautan Email Terisi

1. CTA utama: `mailto:<alamat>?subject=Project%20enquiry%20%E2%80%94%20<topik>&body=...` dengan subjek dan badan terisi.
2. Topik pada subjek diambil dari konteks terakhir (disiplin yang dipilih di FR-01 bila ada; jika tidak, "General").
3. Tidak ada karakter non-ASCII mentah di URL (encode).

**Penerimaan:** Klien email terbuka dengan subjek terisi; subjek berubah setelah memilih disiplin.

---

### FR-07 · Render Data Proyek dari Satu Sumber

1. `PROJECTS` adalah satu-satunya sumber kebenaran untuk indeks kerja.
2. Setiap objek wajib: `id, title, discipline, year, role, result`.
3. `result` adalah string pendek terukur atau kualitatif; tidak boleh kosong dan tidak boleh karangan.
4. Menambah proyek = menambah satu objek; tidak ada perubahan HTML lain.
5. Bila JS mati, blok `<noscript>`/markup statis berisi semua baris yang sama (dirender saat penulisan, bukan oleh JS). Lihat §4.

**Penerimaan:** Uji tambah satu objek → baris muncul di indeks dan penyaring; waktu ≤ 10 menit.

---

### FR-08 · Garis Waktu Karier

1. Enam entri bertanggal, urut kronologis: Teaching English (awal), Freelance design (2023), Zafana Digital (2024), KataliSEO (Apr 2026), Fluvow (Okt 2026), Now.
2. Setiap entri: tanggal (mono), judul, satu kalimat.
3. Entri "Now" memakai titik aksen.
4. Tanpa JS: daftar statis.

**Penerimaan:** Enam entri terlihat; urutan benar; tanggal terbaca di 390px.

---

### FR-09 · Blok Proses

1. Enam langkah: Research, Script, Visuals, Voice, Motion, Publish.
2. Tiap langkah: nomor dua digit, judul, deskripsi satu kalimat, satu baris "my edge".
3. Tata letak: daftar bernomor dengan hairline; di desktop dua kolom (nomor | isi).

**Penerimaan:** Enam langkah, tiap langkah punya edge; terbaca di semua breakpoint.

---

### FR-10 · Kanvas Halftone

1. Hanya dekoratif; `aria-hidden="true"`; tidak memblokir pointer (`pointer-events:none`).
2. Digambar ulang saat ukuran berubah (ResizeObserver), dibatasi DPR 1,5.
3. Dianimasikan dengan `requestAnimationFrame` **hanya** jika `prefers-reduced-motion: no-preference` dan tab terlihat; berhenti saat `visibilitychange` hidden.
4. Jika `prefers-reduced-data: reduce` → gambar statis.

**Penerimaan:** Tidak ada konsumsi CPU berkelanjutan saat tab tidak terlihat; tidak ada gerak saat reduced-motion.

---

### FR-11 · Indikator Kemajuan Baca

1. Hairline 2px di atas viewport, skala-x mengikuti `scrollY / (scrollHeight - innerHeight)`.
2. Diperbarui dengan `requestAnimationFrame` yang di-throttle; transformasi hanya `scaleX`.
3. Disembunyikan saat reduced-motion.

**Penerimaan:** Lebar mengikuti scroll; tidak memicu layout (hanya transform).

---

### FR-12 · Kembali ke Atas

1. Tautan "Back to top" di footer → `#top`; fokus berpindah ke heading hero.
2. Tanpa JS: anchor biasa.

**Penerimaan:** Fokus pindah ke atas, bukan hanya scroll.

---

## 4. Matriks Degradasi

| Fitur | Dengan JS | Tanpa JS |
|---|---|---|
| Peran | Tab interaktif | Enam artikel |
| Kerja | Filter chip | Semua baris |
| Studi kasus | Dialog | Panel di dokumen |
| Salin email | Clipboard | Seleksi teks / `mailto` |
| Penanda nav | Observer | Tidak ada (tidak esensial) |
| Halftone | Animasi | Statis (canvas tak digambar → latar CSS) |

## 5. Data Proyek (V1)

Isi mengikuti fakta Referensi, salinan ditulis ulang.

| # | Judul | Disiplin | Tahun | Peran | Hasil (terverifikasi pemilik) |
|---|---|---|---|---|---|
| 1 | Porsche 911 GT3 — 3D spot | 3D & motion | 2026 | Model, lookdev, animasi | — (visual, dinilai dari karya) |
| 2 | Eclipse — short | 3D & motion | 2026 | Konsep, animasi | — |
| 3 | Lightbox — short | 3D & motion | 2026 | Animasi, sound design | — |
| 4 | Trisatya Arsitek — ad | Video | 2026 | Edit, motion | — |
| 5 | Fluvow — Mager reel | Content | 2026 | Riset, naskah, produksi | 45K+ views beberapa minggu pertama (klaim pemilik) |
| 6 | Fluvow — carousel series | Content | 2026 | Riset, desain | — |
| 7 | KataliSEO — thumbnail | Design | 2026 | Desain | — |
| 8 | STIKES — PMB 2027 | Design | 2026 | Desain | — |
| 9 | STIKES — Perawat vs Fisioterapis | Design | 2026 | Desain | — |
| 10 | Righinal — poster | Design | 2026 | Desain | — |
| 11 | Robin — 3D character | 3D & motion | 2026 | Model, rig, render | — |
| 12 | Lily — 3D character | 3D & motion | 2026 | Model, rig, render | — |
| 13 | Fluvow reel script — "Mager" | Writing | 2026 | Riset, naskah | — |
| 14 | Yunoor — content plan | Writing | 2026 | Riset, rencana | — |
| 15 | Fluvow web app | Apps | 2026 | Konsep, wireframe, brand, konten | Aktif di app.fluvow.com |
| 16 | Reboot 26 — tracker | Apps | 2026 | Build | — |

> Aturan: bila pemilik tidak dapat menunjukkan bukti sebuah angka, kolom hasil ditulis kualitatif atau `—`. Tidak ada angka karangan.

---
*Dokumen terkait: [PRD](Product%20Requirements%20Document%20(PRD)%2018%20Section.md) · [UIRD](User%20Interface%20Requirements%20Document%20(UIRD).md) · [TRD](Technical%20Requirements%20Document%20(TRD).md)*
