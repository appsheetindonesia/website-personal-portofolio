# Quality Requirements Document (QRD)

**Produk:** Portofolio personal "creative builder & founder" — generasi ke-2
**Benchmark:** https://robin-ahmad.netlify.app
**Versi:** 1.0 · **Tanggal:** 11 Desember 2026

---

## 1. Model Kualitas

Enam karakteristik, diadaptasi dari ISO/IEC 25010, dengan bobot yang mencerminkan bahwa ini situs penjualan satu orang — bukan sistem yang menyimpan data.

| Karakteristik | Bobot | Alasan |
|---|---|---|
| Kinerja | 30% | Kelemahan utama Referensi |
| Aksesibilitas | 25% | Membuka segmen & kepatuhan |
| Keterpeliharaan | 20% | Satu operator |
| Kegunaan | 15% | Konversi |
| Keandalan | 10% | Statis, risiko rendah |

## 2. Ambang Terukur

| ID | Kualitas | Metrik | Ambang | Metode |
|---|---|---|---|---|
| Q-01 | Kinerja | LCP (4G tersimulasi, seluler) | ≤ 1,2 dtk | Lighthouse |
| Q-02 | Kinerja | CLS | ≤ 0,02 | Lighthouse |
| Q-03 | Kinerja | INP | ≤ 100 ms | Lighthouse / uji manual |
| Q-04 | Kinerja | Berat total transfer | ≤ 150 KB | DevTools |
| Q-05 | Kinerja | Permintaan pihak ketiga | 0 | DevTools Network |
| Q-06 | Aksesibilitas | Pelanggaran serius/kritis (axe) | 0 | axe DevTools |
| Q-07 | Aksesibilitas | Kontras teks | ≥ 4,5:1 (normal), ≥ 3:1 (besar) | Skrip kontras |
| Q-08 | Aksesibilitas | Semua target sentuh | ≥ 44×44 px | Inspeksi |
| Q-09 | Aksesibilitas | Navigasi keyboard penuh | Semua fungsi | Uji manual |
| Q-10 | Keandalan | Berfungsi tanpa JS | Konten + tautan | Uji manual |
| Q-11 | Keandalan | Tanpa error konsol | 0 | DevTools |
| Q-12 | Kegunaan | Hero menjawab siapa/bisa apa/kontak | 3/3 dalam 1 viewport | Uji 5 detik |
| Q-13 | Kegunaan | Semua teks terbaca di 390px | Tanpa scroll horizontal | Uji 4 lebar |
| Q-14 | Keterpeliharaan | Tambah proyek | ≤ 10 menit, 1 objek | Uji waktu |
| Q-15 | Keterpeliharaan | Duplikasi data | ≤ 2 lokasi | Inspeksi |
| Q-16 | Portabilitas | Pindah host | ≤ 15 menit, 0 ubah kode | Uji |
| Q-17 | SEO | Lighthouse SEO | 100 | Lighthouse |
| Q-18 | SEO | Metadata sosial lengkap | OG+Twitter+JSON-LD | Inspeksi |
| Q-19 | Privasi | Cookie / pelacak | 0 | DevTools |

## 3. Baseline Kualitas Referensi vs Target

| Metrik | Referensi (terukur) | Target | Perbaikan |
|---|---|---|---|
| Berat aset | 13,69 MB / 64 berkas | 0 berkas gambar eksternal | −100% |
| Transfer total | ≈ 13,9 MB | ≤ 150 KB | −98,9% |
| Breakpoint | 1 | 4 teruji | +3 |
| Font eksternal | 3 (1 tak termuat) | 0 | −3 |
| Video tanpa takar teks | 5 | 0 video | −5 |
| Canonical / OG / JSON-LD | 0 / 0 / 0 | 1 / 1 / 1 | +3 |
| `robots.txt` / `sitemap.xml` | 404 / 404 | 200 / 200 | +2 |
| Skip-link | tidak ada | ada | +1 |
| Section scroll-jack | 5 | 0 | −5 |

> Catatan kejujuran: Referensi tidak diaudit dengan Lighthouse dari sini (tidak ada browser headless di lingkungan ini), sehingga skor Lighthouse-nya tidak diklaim. Angka yang tercantum adalah berat berkas dan jumlah elemen, yang diukur langsung dari respons HTTP.

## 4. Uji Invarian Data

Dijalankan setiap kali `PROJECTS`/`ROLES` berubah. Skrip kecil, tanpa dependensi:

```python
# verify.py — jalankan: python -I verify.py index.html
import re, sys, json
src = open(sys.argv[1], encoding="utf-8").read()

def grab(name):
    m = re.search(name + r"\s*=\s*(\[[\s\S]*?\n\]);", src)
    return m.group(1) if m else None

roles = grab("ROLES"); projects = grab("PROJECTS")
assert roles and projects, "ROLES/PROJECTS not found"

role_ids = re.findall(r'id:"([^"]+)"', roles)
proj_ids = re.findall(r'id:"([^"]+)"', projects)
assert len(role_ids) == 6, f"expected 6 roles, got {len(role_ids)}"
assert len(proj_ids) == len(set(proj_ids)), "duplicate project id"

# discipline values used in PROJECTS must exist in ROLES
disc = re.findall(r'discipline:"([^"]+)"', projects)
bad = set(disc) - set(role_ids)
assert not bad, f"unknown disciplines: {bad}"

# every ROLES.projectIds entry exists
ids = re.findall(r'projectIds:\[([^\]]*)\]', roles)
refs = [x.strip().strip('"') for group in ids for x in group.split(",") if x.strip()]
missing = set(refs) - set(proj_ids)
assert not missing, f"missing project refs: {missing}"

# no empty results unless explicitly allowed
print("OK", len(role_ids), "roles,", len(proj_ids), "projects")
```

Kriteria: keluar dengan kode 0 dan mencetak `OK 6 roles, 16 projects`.

## 5. Matriks Uji

| Level | Apa | Alat | Frekuensi |
|---|---|---|---|
| Unit data | Invarian ROLES/PROJECTS | `verify.py` | Setiap perubahan konten |
| Integrasi | Buka/tutup dialog, filter, tab | Uji manual skrip | Setiap rilis |
| Sistem | Lighthouse, axe, keyboard, reduced-motion | Browser DevTools | Setiap rilis |
| Penerimaan | Kriteria SRS §5 | Daftar periksa | Sebelum tayang |

## 6. Definisi "Selesai"

Sebuah fitur selesai bila:
1. Perilakunya sesuai FRD, termasuk kasus tepi dan jalur degradasi.
2. Lolos uji QRD yang relevan.
3. Tidak menambah permintaan jaringan eksternal.
4. Teksnya ditulis ulang, bukan disalin.
5. Tidak menambah lebih dari 4 KB ke total transfer tanpa alasan tertulis.

## 7. Gerbang Rilis

| Gerbang | Syarat |
|---|---|
| G1 Kode | `verify.py` lulus; 0 error konsol |
| G2 Kinerja | Lighthouse Perf ≥ 98, LCP ≤ 1,2 dtk, CLS ≤ 0,02 |
| G3 A11y | axe 0 serius; uji keyboard lulus; kontras lulus |
| G4 SEO | Metadata lengkap; `robots.txt` & `sitemap.xml` 200 |
| G5 Konten | Tidak ada salinan/aset Referensi; tidak ada angka tanpa bukti |
| G6 Degradasi | Tanpa JS semua konten dan kontak berfungsi |

Rilis diblokir bila salah satu gerbang gagal.

## 8. Known Limitation

| # | Batasan | Dampak | Rencana |
|---|---|---|---|
| L1 | Tanpa browser headless di lingkungan pengembangan | Skor Lighthouse tidak dapat diklaim dari sini | Jalankan di mesin pemilik; perintah ada di TRD §9 |
| L2 | ~~`og.svg` tidak dirender sebagian perayap~~ | Selesai | Diganti `og.png` 1200×630 (52 KB), terverifikasi |
| L3 | Tanpa uji otomatis lintas-browser | Regresi Safari tak terdeteksi | Uji manual 2 browser tiap rilis |
| L4 | Duplikasi `<noscript>` | Risiko divergensi konten | Dicakup `verify.py` tahap berikutnya |

---
*Dokumen terkait: [TRD](Technical%20Requirements%20Document%20(TRD).md) · [SRS](Software%20Requirements%20Specification%20(SRS).md)*
