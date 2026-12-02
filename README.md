# Info Harian — web info praktis harian (ID + EN)

Situs statis ringan (HTML + 1 CSS, tanpa framework) berisi info yang dicari
orang Indonesia setiap hari di Google: harga emas, harga BBM, kurs dollar,
jadwal libur sekolah, cara cek BSU, dan info CPNS — plus versi Bahasa Inggris
untuk pengunjung luar negeri (nilai iklan US/UK/Kanada/Australia jauh lebih
tinggi daripada pengunjung Indonesia).

Semua angka berasal dari riset 1 Desember 2026 dan diberi tanggal di tiap
halaman. Jangan menambah angka tanpa sumber resmi.

## Struktur

- `index.html` — beranda (ringkasan hari ini + kartu tautan)
- `harga-emas.html`, `harga-bbm.html`, `kurs-dollar.html`,
  `libur-sekolah.html`, `cek-bsu.html`, `cpns-2026.html`
- `tentang.html`, `kontak.html`, `kebijakan-privasi.html` (wajib AdSense)
- `en/` — versi Inggris: `index.html`, `gold-price.html`, `usd-to-idr.html`,
  `fuel-prices.html`, `indonesia-holidays.html`
- `style.css` — stylesheet bersama
- `sitemap.xml`, `robots.txt`, `ads.txt` (placeholder, isi nanti)
- `build.py` — generator: ubah konten di sini, lalu jalankan
  `python3 build.py` untuk membangun ulang semua halaman.
  (Navigasi, footer, hreflang, dan slot iklan dibuat otomatis.)

## Deploy GRATIS (pilih salah satu)

### Opsi A — Vercel (paling mudah)
1. Buat repositori GitHub baru, upload semua file di folder ini.
2. Buka vercel.com → Add New → Project → pilih repositori itu → Deploy.
3. Web langsung online di alamat gratis `https://info-harian.vercel.app`
   (sudah live sejak 1 Des 2026; `BASE` di `build.py` sudah benar.
   Kalau alamat berubah, ganti `BASE`, jalankan `python3 build.py`
   lagi, lalu deploy ulang, supaya sitemap/canonical/hreflang benar).

### Opsi B — GitHub Pages
1. Buat repositori GitHub baru, upload semua file di folder ini.
2. Settings → Pages → Source: Deploy from a branch → Branch: main → Save.
3. Web online di `https://<username>.github.io/<nama-repo>/`.
   Catatan: kalau pakai GitHub Pages dengan subfolder repo, tautan absolut
   (`/style.css`, `/index.html`) perlu disesuaikan — Vercel lebih mudah.

**Tidak ada layanan berbayar di web ini.** Domain berbayar + AdSense
menyusul nanti kalau web sudah jalan dan ada pengunjung.

## Menempel kode AdSense (nanti, setelah akun disetujui)

1. Daftar AdSense di adsense.google.com (pakai email pemilik situs).
2. Setelah disetujui, tempel kode verifikasi AdSense di `<head>` semua
   halaman (atau cukup tambahkan di template `render()` di `build.py`,
   lalu jalankan ulang `python3 build.py`).
3. Ganti setiap blok `<!-- SLOT IKLAN ADSENSE ... -->` + `<div class="ad-slot">`
   dengan kode unit iklan AdSense yang sebenarnya (ada 2–3 slot di tiap
   halaman konten).
4. Isi `ads.txt` dengan baris penayang Anda:
   `google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f8`
5. Perbarui `sitemap.xml` otomatis lewat `build.py` bila halaman bertambah.

## Yang masih perlu Ketua (pemilik web)

- [ ] Pilih nama subdomain gratis & deploy (Vercel atau GitHub Pages) —
      lalu beri tahu alamatnya supaya `BASE` di `build.py` diganti.
- [ ] Isi alamat email redaksi di `kontak.html` (saat ini masih placeholder)
      dan hubungkan formulir kontak ke email itu.
- [ ] Daftar akun Google AdSense pakai email Ketua (setelah web online dan
      berisi konten) — Keisha tidak bisa membuat akun atas nama Ketua.
- [ ] Perbarui data harga/kurs secara berkala (angka di situs ini per
      1 Desember 2026; harga emas & kurs bergerak setiap hari).
- [ ] (Nanti, bila sudah ada pengunjung) beli domain sendiri dan sambungkan
      ke hosting — tidak wajib untuk mulai.

## Catatan data (1 Desember 2026)

- Emas (Pegadaian, 30 Nov 2026): Antam Rp 2.552.000/g, UBS Rp 2.395.000/g,
  Galeri 24 Rp 2.372.000/g.
- BBM (Pertamina, 1 Des 2026): Pertalite Rp 10.000, Pertamax Rp 15.950,
  BP 92 Rp 16.130 per liter.
- Kurs USD: ±Rp 18.385–18.400 (akhir Nov 2026).
- Libur sekolah semester ganjil: mulai ±9 Des 2026; Natal 25 Des 2026
  libur nasional; cuti bersama 24 Des 2026; long weekend 24–27 Des 2026.
- BSU 2026: Rp 900.000 (Rp 300.000 × 3 bulan), cair Nov–Des 2026;
  cek resmi di bsu.kemnaker.go.id.
- CPNS 2026: Kementan 2.364 formasi; pendaftaran mulai 27 Nov 2026 di
  sscasn.bkn.go.id; formasi terbanyak Penyuluh Pertanian Ahli Pertama 501.
- Nataru 2026/2027: diskon transportasi, tiket pesawat bebas PPN hingga 100%.
