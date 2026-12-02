#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generator situs statis Info Harian (infoharian).
Jalankan:  python3 build.py
Menghasilkan semua file .html dari template + konten di bawah ini.
Semua angka berasal dari riset 1 Des 2026; jangan menambah angka tanpa sumber.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://info-harian.vercel.app"  # Alamat live setelah deploy 1 Des 2026
SITE_ID = "Info Harian"
SITE_EN = "Daily Info Indonesia"

NAV_ID = [
    ("index.html", "Beranda"),
    ("harga-emas.html", "Harga Emas"),
    ("harga-emas-dunia.html", "Emas Dunia"),
    ("harga-bitcoin.html", "Bitcoin"),
    ("harga-bbm.html", "Harga BBM"),
    ("harga-minyak-dunia.html", "Minyak Dunia"),
    ("kurs-dollar.html", "Kurs Dollar"),
    ("kurs-mata-uang-dunia.html", "Kurs Dunia"),
    ("libur-sekolah.html", "Libur Sekolah"),
    ("jadwal-sholat.html", "Jadwal Sholat"),
    ("cek-bsu.html", "Cek BSU"),
    ("cpns-2026.html", "CPNS 2026"),
]
NAV_EN = [
    ("en/index.html", "Home"),
    ("en/gold-price.html", "Gold Price"),
    ("en/world-gold-price.html", "World Gold"),
    ("en/bitcoin-price.html", "Bitcoin"),
    ("en/fuel-prices.html", "Fuel Prices"),
    ("en/brent-oil-price.html", "Brent Oil"),
    ("en/usd-to-idr.html", "USD to IDR"),
    ("en/world-currency-rates.html", "World Rates"),
    ("en/indonesia-holidays.html", "Holidays"),
    ("en/prayer-times.html", "Prayer Times"),
]


def ad_slot(box=False):
    cls = "ad-slot box" if box else "ad-slot"
    return ('<!-- SLOT IKLAN ADSENSE: tempel kode unit iklan di sini -->\n'
            f'<div class="{cls}" role="complementary" aria-label="Slot iklan"></div>')


def nav_html(current, lang, counterpart=None):
    items = NAV_ID if lang == "id" else NAV_EN
    out = ['<nav class="main"><div class="wrap">']
    for href, label in items:
        active = ' class="active"' if href == current else ""
        out.append(f'<a href="/{href}"{active}>{label}</a>')
    # tombol ganti bahasa: ke halaman padanan bila ada, kalau tidak ke beranda bahasa lain
    other = counterpart if counterpart else ("en/index.html" if lang == "id" else "index.html")
    other_label = "EN" if lang == "id" else "ID"
    out.append(f'<span class="lang"><a href="/{other}">{other_label}</a></span>')
    out.append("</div></nav>")
    return "\n".join(out)


def render(lang, slug, title, desc, h1, body, counterpart=None):
    """counterpart: slug halaman bahasa lain yang setara, atau None."""
    nav = nav_html(slug, lang, counterpart)
    site = SITE_ID if lang == "id" else SITE_EN
    home = "index.html" if lang == "id" else "en/index.html"
    about = "tentang.html" if lang == "id" else "en/index.html"
    contact = "kontak.html" if lang == "id" else "en/index.html"
    privacy = "kebijakan-privasi.html" if lang == "id" else "en/index.html"
    prefix = "" if lang == "id" else "en/"
    # hreflang
    hreflangs = [f'<link rel="alternate" hreflang="{lang}" href="{BASE}/{slug}" />']
    if counterpart:
        other_lang = "en" if lang == "id" else "id"
        hreflangs.append(
            f'<link rel="alternate" hreflang="{other_lang}" href="{BASE}/{counterpart}" />')
    hreflangs.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/index.html" />')
    hreflang_html = "\n  ".join(hreflangs)
    if lang == "id":
        foot_note = ("Info Harian adalah situs informasi praktis harian. "
                     "Data dapat berubah — selalu periksa sumber resmi.")
        foot_links = ("<a href=\"/tentang.html\">Tentang</a> · "
                      "<a href=\"/kontak.html\">Kontak</a> · "
                      "<a href=\"/kebijakan-privasi.html\">Kebijakan Privasi</a>")
    else:
        foot_note = ("Daily Info Indonesia is a daily practical-information site. "
                     "Data may change — always check official sources.")
        foot_links = "<a href=\"/en/index.html\">Home</a> · <a href=\"/index.html\">Versi Bahasa Indonesia</a>"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}/{slug}">
  {hreflang_html}
<link rel="stylesheet" href="/style.css">
<!-- ANALITIK PENGUNJUNG (Google Analytics 4, ID G-LFTZCWL0M7 — properti "Info Harian" dibuat 2 Des 2026 di akun mutsani.kahfi@gmail.com. Vercel Web Analytics TIDAK dipakai lagi: script-nya 404 di deployment drag-and-drop. Jangan hapus: tanpanya tidak ada data pengunjung.) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LFTZCWL0M7"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-LFTZCWL0M7');
</script>
</head>
<body>
<header class="site"><div class="wrap">
<div class="brand"><a href="/{home}">{site}</a><span class="tagline">{"Harga, kurs, libur &amp; bansos hari ini" if lang == "id" else "Prices, rates, holidays &amp; aid, updated daily"}</span></div>
</div></header>
{nav}
<main class="wrap">
<h1>{h1}</h1>
{body}
</main>
<footer class="site"><div class="wrap">
<div class="cols">{foot_links}</div>
<p>{foot_note}</p>
<p>&copy; 2026 {site}. Data per 2 Desember 2026 kecuali dinyatakan lain.</p>
</div></footer>
</body>
</html>
"""


def write(slug, html):
    path = os.path.join(ROOT, slug)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", slug)


# =====================================================================
# KONTEN BAHASA INDONESIA
# =====================================================================

def page_index_id():
    body = f"""
<p class="lead">Info praktis yang dicari orang Indonesia setiap hari: harga emas, harga BBM, kurs dollar, jadwal libur sekolah, cara cek BSU, dan info CPNS 2026 — diringkas di satu tempat.</p>
<p class="updated">Terakhir diperbarui: 2 Desember 2026. Harga dan jadwal dapat berubah — periksa sumber resmi.</p>
{ad_slot()}
<h2>Ringkasan hari ini</h2>
<div class="cards">
<a class="card" href="/harga-emas.html"><span class="label">Harga Emas · 2 Des 2026</span><span class="value">Antam Rp 2.535.000</span><span class="desc">per gram (Pegadaian). UBS Rp 2.384.000, Galeri 24 Rp 2.361.000.</span></a>
<a class="card" href="/harga-bbm.html"><span class="label">Harga BBM · 1 Des 2026</span><span class="value">Pertalite Rp 10.000</span><span class="desc">per liter. Pertamax Rp 15.950, BP 92 Rp 16.130.</span></a>
<a class="card" href="/kurs-dollar.html"><span class="label">Kurs Dollar · 2 Des 2026</span><span class="value">Rp 18.380–18.400</span><span class="desc">per 1 dollar AS. Kurs berfluktuasi setiap hari.</span></a>
<a class="card" href="/libur-sekolah.html"><span class="label">Libur Sekolah</span><span class="value">Mulai ± 9 Des 2026</span><span class="desc">Libur semester ganjil. Natal 25 Des, cuti bersama 24 Des.</span></a>
<a class="card" href="/cek-bsu.html"><span class="label">BSU 2026</span><span class="value">Rp 900.000</span><span class="desc">Bantuan subsidi upah, cair Nov–Des 2026. Cek di portal resmi Kemnaker.</span></a>
<a class="card" href="/cpns-2026.html"><span class="label">CPNS 2026</span><span class="value">2.364 formasi</span><span class="desc">Kementerian Pertanian. Pendaftaran mulai 27 Nov 2026 di SSCASN.</span></a>
<a class="card" href="/harga-emas-dunia.html"><span class="label">Emas Dunia · 2 Des 2026</span><span class="value">US$ 3.600 / ons</span><span class="desc">Spot XAU/USD. Per gram US$ 115,74 ≈ Rp 2.129.000.</span></a>
<a class="card" href="/harga-bitcoin.html"><span class="label">Bitcoin · 2 Des 2026</span><span class="value">≈ US$ 60.200</span><span class="desc">Sekitar Rp 1,11 miliar. Ethereum ≈ US$ 1.676.</span></a>
<a class="card" href="/kurs-mata-uang-dunia.html"><span class="label">Kurs Dunia · 1 Des 2026</span><span class="value">EUR Rp 20.068</span><span class="desc">Kurs acuan BI: GBP Rp 24.042, SGD Rp 14.260, JPY Rp 115.</span></a>
<a class="card" href="/jadwal-sholat.html"><span class="label">Jadwal Sholat · Des 2026</span><span class="value">Subuh 04:04 WIB</span><span class="desc">6 kota besar, metode Kemenag. Baris hari ini ditandai otomatis.</span></a>
<a class="card" href="/harga-minyak-dunia.html"><span class="label">Minyak Dunia · 2 Des 2026</span><span class="value">Brent US$ 94,79</span><span class="desc">Per barel, sekitar Rp 1,74 juta. Naik ~5% pada 1 Des.</span></a>
</div>
<h2>Libur Natal &amp; Tahun Baru 2026/2027</h2>
<p>Pemerintah memberikan diskon transportasi untuk libur Natal dan Tahun Baru (Nataru) 2026/2027, termasuk tiket pesawat bebas PPN hingga 100%. Libur nasional Natal jatuh pada Jumat, 25 Desember 2026, dengan cuti bersama Kamis, 24 Desember 2026 — long weekend 24–27 Desember 2026. <a href="/libur-sekolah.html">Lihat jadwal libur lengkap →</a></p>
{ad_slot(box=True)}
<h2>Yang paling sering dicari</h2>
<ul class="tight">
<li><a href="/cek-bsu.html">Cara cek BSU 2026 Rp 900.000 pakai NIK KTP</a></li>
<li><a href="/cpns-2026.html">CPNS 2026: formasi, jadwal, dan cara daftar di SSCASN</a></li>
<li><a href="/harga-emas.html">Harga emas Antam hari ini per gram</a></li>
<li><a href="/harga-emas-dunia.html">Harga emas dunia hari ini per troy ons (dollar)</a></li>
<li><a href="/harga-bitcoin.html">Harga Bitcoin dan Ethereum hari ini</a></li>
<li><a href="/kurs-mata-uang-dunia.html">Kurs mata uang dunia ke rupiah (EUR, GBP, JPY, SGD)</a></li>
<li><a href="/kurs-dollar.html">Kurs dollar ke rupiah hari ini + kalkulator</a></li>
<li><a href="/jadwal-sholat.html">Jadwal sholat Desember 2026 — 6 kota besar</a></li>
<li><a href="/libur-sekolah.html">Jadwal libur sekolah semester ganjil 2026</a></li>
</ul>
<div class="note"><strong>Catatan:</strong> angka harga harian di situs ini diperbarui 2 Desember 2026 dari sumber resmi dan dapat berubah. Harga emas dan kurs dollar bergerak setiap hari; jadwal libur sekolah dapat berbeda antar daerah — periksa pengumuman sekolah masing-masing.</div>
"""
    return render("id", "index.html",
                 "Info Harian — Harga Emas, BBM, Kurs Dollar, Libur Sekolah & BSU Hari Ini",
                 "Info praktis harian: harga emas Antam, harga BBM Pertamina, kurs dollar ke rupiah, jadwal libur sekolah, cara cek BSU 2026, dan info CPNS 2026.",
                 "Info praktis hari ini", body)


def page_emas_id():
    body = f"""
<p class="lead">Harga emas per gram di Indonesia — data Pegadaian per 2 Desember 2026.</p>
<p class="updated">Data: 2 Desember 2026 (Pegadaian). Harga emas berubah setiap hari.</p>
{ad_slot()}
<table class="data">
<tr><th>Jenis emas</th><th>Harga per gram</th></tr>
<tr><td>Antam</td><td class="num">Rp 2.535.000</td></tr>
<tr><td>UBS</td><td class="num">Rp 2.384.000</td></tr>
<tr><td>Galeri 24</td><td class="num">Rp 2.361.000</td></tr>
</table>
<p>Harga di atas adalah harga jual per gram pada 2 Desember 2026 menurut Pegadaian. Harga buyback (jual kembali) umumnya berbeda — periksa langsung di Pegadaian atau toko emas resmi sebelum bertransaksi.</p>
<h2>Yang memengaruhi harga emas</h2>
<p>Harga emas dunia bergerak mengikuti harga emas internasional, nilai tukar rupiah terhadap dollar AS, dan kondisi ekonomi global. Karena itu harga emas dalam rupiah dapat naik atau turun setiap hari meskipun harga emas dunia relatif stabil.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga dapat berubah sewaktu-waktu. Periksa harga terbaru di sumber resmi (Pegadaian / Antam) sebelum membeli atau menjual.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-emas-dunia.html">Harga emas dunia hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/harga-bbm.html">Harga BBM hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-emas.html",
                 "Harga Emas Hari Ini — Antam, UBS, Galeri 24 per Gram (2 Des 2026)",
                 "Harga emas hari ini per gram: Antam Rp 2.535.000, UBS Rp 2.384.000, Galeri 24 Rp 2.361.000 (Pegadaian, 2 Desember 2026).",
                 "Harga emas hari ini", body,
                 counterpart="en/gold-price.html")


def page_bbm_id():
    body = f"""
<p class="lead">Harga BBM per liter di Indonesia — data Pertamina per 1 Desember 2026.</p>
<p class="updated">Data: 1 Desember 2026 (Pertamina). Harga dapat berubah mengikuti kebijakan pemerintah.</p>
{ad_slot()}
<table class="data">
<tr><th>Jenis BBM</th><th>Harga per liter</th></tr>
<tr><td>Pertalite</td><td class="num">Rp 10.000</td></tr>
<tr><td>Pertamax</td><td class="num">Rp 15.950</td></tr>
<tr><td>BP 92</td><td class="num">Rp 16.130</td></tr>
</table>
<p>Harga di atas adalah harga per 1 Desember 2026. Harga BBM dapat berbeda antar daerah dan dapat berubah sewaktu-waktu mengikuti penyesuaian pemerintah dan harga minyak dunia.</p>
<h2>Catatan</h2>
<ul class="tight">
<li>Pertalite adalah BBM bersubsidi — pastikan kendaraan Anda termasuk yang berhak menggunakannya.</li>
<li>Untuk harga terbaru, periksa pengumuman resmi Pertamina atau SPBU terdekat.</li>
</ul>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga dapat berubah. Periksa sumber resmi sebelum bepergian jauh.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-minyak-dunia.html">Harga minyak dunia hari ini</a>
<a href="/harga-emas.html">Harga emas hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-bbm.html",
                 "Harga BBM Hari Ini — Pertalite, Pertamax, BP 92 per Liter (1 Des 2026)",
                 "Harga BBM hari ini per liter: Pertalite Rp 10.000, Pertamax Rp 15.950, BP 92 Rp 16.130 (Pertamina, 1 Desember 2026).",
                 "Harga BBM hari ini", body,
                 counterpart="en/fuel-prices.html")


CONVERTER_JS = """
<script>
function hitungKurs() {
  var usd = parseFloat(document.getElementById('usd').value) || 0;
  var rate = parseFloat(document.getElementById('rate').value) || 18400;
  var idr = usd * rate;
  document.getElementById('hasil').textContent =
    'Rp ' + idr.toLocaleString('id-ID');
}
</script>
"""


def page_kurs_id():
    body = f"""
<p class="lead">Nilai tukar rupiah terhadap dollar Amerika Serikat hari ini.</p>
<p class="updated">Data: 2 Desember 2026. Kurs berfluktuasi setiap hari.</p>
{ad_slot()}
<div class="converter">
<p><strong>Kurs dollar hari ini: sekitar Rp 18.380 – Rp 18.400 per 1 dollar AS.</strong></p>
<label for="usd">Jumlah (USD)</label>
<input id="usd" type="number" value="100" min="0" oninput="hitungKurs()">
<label for="rate">Kurs acuan (Rp per USD) — dapat diubah</label>
<input id="rate" type="number" value="18400" min="0" oninput="hitungKurs()">
<p class="result" id="hasil">Rp 1.840.000</p>
<p style="font-size:14px;color:#6b7280;">Kalkulator ini memakai angka acuan 2 Desember 2026 dan bukan kurs real-time. Untuk transaksi, gunakan kurs bank atau money changer.</p>
</div>
{CONVERTER_JS}
<p>Rupiah terhadap dollar AS bergerak di kisaran Rp 18.380–18.400 pada 2 Desember 2026. Kurs dapat berubah setiap hari mengikuti kondisi pasar dan kebijakan Bank Indonesia.</p>
<h2>Periksa kurs resmi</h2>
<p>Untuk kurs acuan resmi, periksa situs Bank Indonesia. Bank dan money changer memakai kurs jual dan kurs beli yang berbeda dengan kurs tengah.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> angka di halaman ini adalah kisaran 2 Desember 2026, bukan kurs real-time. Periksa sumber resmi sebelum bertransaksi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/kurs-mata-uang-dunia.html">Kurs mata uang dunia ke rupiah</a>
<a href="/harga-emas.html">Harga emas hari ini</a>
<a href="/harga-bbm.html">Harga BBM hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "kurs-dollar.html",
                 "Kurs Dollar Hari Ini — Rupiah ke USD + Kalkulator (Des 2026)",
                 "Kurs dollar hari ini: sekitar Rp 18.380–18.400 per USD (2 Desember 2026). Kalkulator USD ke rupiah dan penjelasan kurs.",
                 "Kurs dollar hari ini", body,
                 counterpart="en/usd-to-idr.html")


def page_libur_id():
    body = f"""
<p class="lead">Jadwal libur sekolah semester ganjil dan libur Natal &amp; Tahun Baru 2026/2027.</p>
<p class="updated">Data: 1 Desember 2026. Jadwal dapat berbeda antar daerah dan sekolah.</p>
{ad_slot()}
<h2>Libur sekolah semester ganjil</h2>
<p>Libur sekolah semester ganjil dimulai sekitar <strong>9 Desember 2026</strong>. Tanggal pasti berbeda-beda menurut kalender pendidikan tiap provinsi dan pengumuman sekolah masing-masing — periksa pengumuman sekolah Anda.</p>
<h2>Libur Natal &amp; Tahun Baru</h2>
<table class="data">
<tr><th>Tanggal</th><th>Keterangan</th></tr>
<tr><td>Kamis, 24 Desember 2026</td><td>Cuti bersama Natal</td></tr>
<tr><td>Jumat, 25 Desember 2026</td><td>Hari Raya Natal — libur nasional</td></tr>
<tr><td>24–27 Desember 2026</td><td>Long weekend (Kamis–Minggu)</td></tr>
</table>
<h2>Diskon transportasi Nataru 2026/2027</h2>
<p>Pemerintah memberikan diskon transportasi untuk libur Natal dan Tahun Baru 2026/2027, termasuk tiket pesawat bebas PPN hingga 100%. Periksa syarat dan periode promo pada maskapai atau kanal resmi pemerintah.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> jadwal libur sekolah mengikuti kalender pendidikan daerah. Periksa pengumuman resmi sekolah atau dinas pendidikan setempat untuk tanggal pastinya.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/cek-bsu.html">Cara cek BSU 2026</a>
<a href="/cpns-2026.html">Info CPNS 2026</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "libur-sekolah.html",
                 "Libur Sekolah Semester Ganjil & Libur Natal 2026 — Jadwal Lengkap",
                 "Jadwal libur sekolah semester ganjil mulai sekitar 9 Desember 2026, Natal 25 Desember libur nasional, cuti bersama 24 Desember, plus diskon transportasi Nataru.",
                 "Libur sekolah & libur Natal 2026", body,
                 counterpart="en/indonesia-holidays.html")


def page_bsu_id():
    body = f"""
<p class="lead">Bantuan Subsidi Upah (BSU) 2026 sebesar Rp 900.000 — jadwal pencairan, syarat umum, dan cara cek status penerima di kanal resmi.</p>
<p class="updated">Data: 1 Desember 2026 (Kemnaker). BSU 2026 = Rp 300.000 per bulan × 3 bulan (Oktober–Desember 2026), dibayarkan sekaligus Rp 900.000.</p>
{ad_slot()}
<h2>Berapa besar BSU 2026?</h2>
<p>BSU 2026 sebesar <strong>Rp 300.000 per bulan selama 3 bulan</strong> (Oktober, November, dan Desember 2026), dibayarkan <strong>sekaligus Rp 900.000</strong> dalam satu kali pencairan. Penyaluran dijadwalkan pada November–Desember 2026 melalui bank Himbara dan PT Pos Indonesia. Dasar hukumnya Peraturan Menteri Ketenagakerjaan (Permenaker) Nomor 16 Tahun 2026.</p>
<h2>Cara cek status penerima BSU 2026</h2>
<p>Situs ini <strong>tidak bisa mengecek status Anda secara langsung</strong> — pengecekan hanya bisa dilakukan di kanal resmi pemerintah. Caranya:</p>
<ol class="tight">
<li><strong>Portal Kemnaker:</strong> buka <a href="https://bsu.kemnaker.go.id/" target="_blank" rel="noopener">bsu.kemnaker.go.id</a>, lalu masukkan 16 digit NIK KTP dan kode keamanan, kemudian klik “Cek Status”.</li>
<li><strong>BPJS Ketenagakerjaan:</strong> buka <a href="https://www.bpjsketenagakerjaan.go.id/" target="_blank" rel="noopener">bpjsketenagakerjaan.go.id</a>, pilih menu “Cek Status Calon Penerima BSU”.</li>
<li><strong>Aplikasi JMO</strong> (Jamsostek Mobile) dan <strong>Pospay</strong> juga menyediakan pengecekan status BSU.</li>
</ol>
<h2>Syarat umum penerima</h2>
<p>Menurut Permenaker Nomor 16 Tahun 2026, penerima BSU adalah pekerja yang memenuhi kriteria yang ditetapkan — antara lain Warga Negara Indonesia dengan NIK aktif dan peserta BPJS Ketenagakerjaan yang memenuhi ketentuan. Syarat lengkap dan terbaru hanya berlaku sebagaimana tercantum di portal resmi Kemnaker — periksa di sana sebelum mengambil kesimpulan.</p>
<div class="note"><strong>Waspada penipuan:</strong> pencairan BSU tidak dipungut biaya apa pun. Jangan memberikan NIK, kata sandi, atau kode OTP kepada siapa pun yang mengaku bisa “mempercepat” pencairan. Hanya gunakan kanal resmi di atas.</div>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> jadwal pencairan dilakukan bertahap per gelombang selama November–Desember 2026. Periksa status Anda secara berkala di kanal resmi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/cpns-2026.html">Info CPNS 2026</a>
<a href="/libur-sekolah.html">Jadwal libur sekolah</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "cek-bsu.html",
                 "Cara Cek BSU 2026 Rp 900.000 Pakai NIK — Portal Resmi Kemnaker",
                 "BSU 2026 Rp 900.000 (Rp 300.000 x 3 bulan) cair November–Desember 2026. Cara cek status penerima di bsu.kemnaker.go.id dengan NIK KTP.",
                 "Cara cek BSU 2026", body)


def page_cpns_id():
    body = f"""
<p class="lead">Informasi CPNS 2026: formasi, jadwal pendaftaran, dan cara daftar di portal SSCASN.</p>
<p class="updated">Data: 1 Desember 2026. Jadwal dan formasi mengikuti pengumuman resmi instansi.</p>
{ad_slot()}
<h2>CPNS Kementerian Pertanian 2026</h2>
<p>Kementerian Pertanian (Kementan) membuka <strong>2.364 formasi</strong> CPNS dalam seleksi CASN Nasional 2026. Formasi terbanyak adalah <strong>Penyuluh Pertanian Ahli Pertama sebanyak 501 kebutuhan</strong>. Pendaftaran dimulai <strong>27 November 2026</strong> melalui portal <a href="https://sscasn.bkn.go.id/" target="_blank" rel="noopener">sscasn.bkn.go.id</a>.</p>
<h2>Cara daftar CPNS 2026</h2>
<ol class="tight">
<li>Buka portal resmi <a href="https://sscasn.bkn.go.id/" target="_blank" rel="noopener">sscasn.bkn.go.id</a>.</li>
<li>Buat akun dengan NIK dan data diri, lalu lengkapi pendaftaran.</li>
<li>Pilih formasi dan instansi sesuai kualifikasi pendidikan Anda.</li>
<li>Unggah dokumen yang diminta dan pantau pengumuman hasil seleksi administrasi di portal yang sama.</li>
</ol>
<h2>Yang perlu diperhatikan</h2>
<ul class="tight">
<li>Setiap instansi membuka formasi dan jadwal yang berbeda — periksa pengumuman resmi masing-masing instansi di SSCASN.</li>
<li>Formasi tersedia untuk penyandang disabilitas, lulusan cumlaude, dan putra-putri Papua pada beberapa instansi (ketentuan mengikuti pengumuman resmi).</li>
<li>Pendaftaran CPNS tidak dipungut biaya. Waspada penipuan yang menawarkan “lolos” dengan membayar sejumlah uang.</li>
</ul>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> angka formasi di halaman ini khusus Kementan per 1 Desember 2026. Untuk formasi instansi lain dan jadwal terbaru, periksa <a href="https://sscasn.bkn.go.id/" target="_blank" rel="noopener">sscasn.bkn.go.id</a>.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/cek-bsu.html">Cara cek BSU 2026</a>
<a href="/libur-sekolah.html">Jadwal libur sekolah</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "cpns-2026.html",
                 "CPNS 2026 — Formasi Kementan 2.364, Jadwal & Cara Daftar SSCASN",
                 "CPNS 2026: Kementerian Pertanian buka 2.364 formasi, pendaftaran mulai 27 November 2026 di sscasn.bkn.go.id. Formasi terbanyak Penyuluh Pertanian 501.",
                 "CPNS 2026", body)


def page_emas_dunia_id():
    body = f"""
<p class="lead">Harga emas dunia (spot price XAU/USD) hari ini per troy ons dan per gram — dalam dollar AS dan rupiah.</p>
<p class="updated">Data: 2 Desember 2026 (GoldPrice.com). Harga emas dunia bergerak setiap detik selama pasar buka.</p>
{ad_slot()}
<table class="data">
<tr><th>Satuan</th><th>Harga dunia (USD)</th><th>Setara rupiah*</th></tr>
<tr><td>1 troy ons (31,1035 gram)</td><td class="num">US$ 3.600</td><td class="num">sekitar Rp 66,2 juta</td></tr>
<tr><td>1 gram</td><td class="num">US$ 115,74</td><td class="num">sekitar Rp 2.129.000</td></tr>
<tr><td>1 kilogram</td><td class="num">US$ 115.743</td><td class="num">sekitar Rp 2,13 miliar</td></tr>
</table>
<p>* Setara rupiah dihitung dari harga dollar di atas dengan kurs tengah Bank Indonesia (Rp 18.392 per USD, JISDOR 1 Desember 2026). Angka rupiah adalah perkiraan — harga jual emas di Indonesia berbeda karena ada premi, ongkos cetak, dan pajak.</p>
<p>Pada 2 Desember 2026 harga emas dunia berada di sekitar US$ 3.600 per troy ons, turun dari US$ 3.653 pada 1 Desember 2026 (GoldPrice.com).</p>
<h2>Bedanya dengan harga emas Antam?</h2>
<p>Harga emas dunia adalah harga spot internasional untuk emas batangan murni. Harga <a href="/harga-emas.html">emas Antam di Indonesia</a> (Rp 2.535.000 per gram, 2 Desember 2026) lebih tinggi dari setara rupiah harga dunia karena sudah termasuk premi produsen, ongkos cetak, distribusi, dan pajak. Karena itu harga emas Antam tidak sama persis dengan harga dunia yang dikonversi ke rupiah.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga emas dunia berubah terus selama pasar buka. Angka di halaman ini adalah acuan 2 Desember 2026 — periksa sumber resmi (GoldPrice.com atau LBMA) untuk harga terbaru sebelum bertransaksi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-emas.html">Harga emas Antam hari ini</a>
<a href="/harga-bitcoin.html">Harga Bitcoin hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-emas-dunia.html",
                 "Harga Emas Dunia Hari Ini — XAU/USD per Troy Ons & Gram (2 Des 2026)",
                 "Harga emas dunia hari ini: US$ 3.600 per troy ons, US$ 115,74 per gram (sekitar Rp 2.129.000/gram). Spot price XAU/USD, GoldPrice.com, 2 Desember 2026.",
                 "Harga emas dunia hari ini", body,
                 counterpart="en/world-gold-price.html")


def page_bitcoin_id():
    body = f"""
<p class="lead">Harga Bitcoin (BTC) dan Ethereum (ETH) hari ini dalam dollar AS dan rupiah.</p>
<p class="updated">Data: 2 Desember 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Harga kripto berubah setiap detik.</p>
{ad_slot()}
<table class="data">
<tr><th>Kripto</th><th>Harga (USD)</th><th>Setara rupiah*</th><th>Sebulan terakhir</th></tr>
<tr><td>Bitcoin (BTC)</td><td class="num">sekitar US$ 60.200</td><td class="num">sekitar Rp 1,11 miliar</td><td class="num">turun ~23%</td></tr>
<tr><td>Ethereum (ETH)</td><td class="num">sekitar US$ 1.676</td><td class="num">sekitar Rp 30,8 juta</td><td class="num">turun ~24%</td></tr>
</table>
<p>* Setara rupiah dihitung dengan kurs tengah Bank Indonesia (Rp 18.392 per USD, JISDOR 1 Desember 2026). Bitcoin bergerak di kisaran US$ 59.500–61.500 sepanjang 2 Desember 2026 (Binance via Finnhub); Ethereum sekitar US$ 1.676.</p>
<p>Bitcoin berusaha stabil di sekitar US$ 60.000 setelah jatuh sekitar 23% dalam sebulan terakhir — bulan terburuknya di 2026 (FXStreet, 2 Desember 2026). Ethereum juga melemah sekitar 24% dalam sebulan terakhir.</p>
<h2>Yang perlu diketahui sebelum membeli kripto</h2>
<ul class="tight">
<li>Harga kripto sangat fluktuatif — bisa naik atau turun ribuan dollar dalam sehari.</li>
<li>Halaman ini hanya menampilkan harga pasar, <strong>bukan saran investasi</strong>.</li>
<li>Di Indonesia, kripto diperdagangkan sebagai aset di bursa berizin Bappebti — periksa legalitas platform sebelum bertransaksi.</li>
</ul>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga di halaman ini adalah acuan 2 Desember 2026, bukan harga real-time. Periksa harga terbaru di CoinGecko atau CoinMarketCap sebelum bertransaksi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-emas-dunia.html">Harga emas dunia hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-bitcoin.html",
                 "Harga Bitcoin Hari Ini — BTC & ETH dalam USD dan Rupiah (1 Des 2026)",
                 "Harga Bitcoin hari ini: sekitar US$ 60.200 (Rp 1,11 miliar), Ethereum sekitar US$ 1.676 (Rp 30,8 juta). CoinGecko / CoinMarketCap, 2 Desember 2026.",
                 "Harga Bitcoin hari ini", body,
                 counterpart="en/bitcoin-price.html")


CONVERTER_DUNIA_JS = """
<script>
var KURS_DUNIA = {USD: 18392, EUR: 20068.43, GBP: 24042.02, JPY: 115.12, SGD: 14259.58, AUD: 12224.24, CNY: 2764.40};
function hitungKursDunia() {
  var jml = parseFloat(document.getElementById('jml').value) || 0;
  var kode = document.getElementById('mata').value;
  var idr = jml * KURS_DUNIA[kode];
  document.getElementById('hasilKurs').textContent =
    'Rp ' + Math.round(idr).toLocaleString('id-ID');
}
</script>
"""


def page_kurs_dunia_id():
    body = f"""
<p class="lead">Kurs mata uang utama dunia terhadap rupiah — kurs acuan Bank Indonesia, 1 Desember 2026.</p>
<p class="updated">Data: 1 Desember 2026 (Bank Indonesia — kurs transaksi &amp; kurs acuan non-USD/IDR).</p>
{ad_slot()}
<table class="data">
<tr><th>Mata uang</th><th>Kode</th><th>Kurs tengah (Rp)</th></tr>
<tr><td>Dollar Amerika Serikat</td><td>USD</td><td class="num">18.392,00</td></tr>
<tr><td>Euro</td><td>EUR</td><td class="num">20.068,43</td></tr>
<tr><td>Poundsterling Inggris</td><td>GBP</td><td class="num">24.042,02</td></tr>
<tr><td>Yen Jepang (per 1 yen)</td><td>JPY</td><td class="num">115,12</td></tr>
<tr><td>Dollar Singapura</td><td>SGD</td><td class="num">14.259,58</td></tr>
<tr><td>Dollar Australia</td><td>AUD</td><td class="num">12.224,24</td></tr>
<tr><td>Yuan Tiongkok</td><td>CNY</td><td class="num">2.764,40</td></tr>
</table>
<p>Kurs di atas adalah kurs acuan Bank Indonesia tanggal 1 Desember 2026. Untuk yen Jepang, Bank Indonesia menetapkan Rp 11.512,27 per 100 yen — di tabel di atas sudah dibagi menjadi Rp 115,12 per 1 yen.</p>
<div class="converter">
<p><strong>Kalkulator mata uang ke rupiah</strong></p>
<label for="jml">Jumlah</label>
<input id="jml" type="number" value="100" min="0" oninput="hitungKursDunia()">
<label for="mata">Mata uang</label>
<select id="mata" onchange="hitungKursDunia()">
<option value="USD">USD — Dollar AS</option>
<option value="EUR">EUR — Euro</option>
<option value="GBP">GBP — Poundsterling</option>
<option value="JPY">JPY — Yen Jepang</option>
<option value="SGD">SGD — Dollar Singapura</option>
<option value="AUD">AUD — Dollar Australia</option>
<option value="CNY">CNY — Yuan Tiongkok</option>
</select>
<p class="result" id="hasilKurs">Rp 1.839.200</p>
<p style="font-size:14px;color:#6b7280;">Kalkulator ini memakai kurs acuan Bank Indonesia 1 Desember 2026 dan bukan kurs real-time. Bank dan money changer memakai kurs jual dan kurs beli yang berbeda dengan kurs tengah.</p>
</div>
{CONVERTER_DUNIA_JS}
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> angka di halaman ini adalah kurs acuan 1 Desember 2026. Untuk transaksi, gunakan kurs bank atau money changer Anda, dan periksa <a href="https://www.bi.go.id/id/statistik/informasi-kurs/transaksi-bi/Default.aspx" target="_blank" rel="noopener">kurs resmi Bank Indonesia</a> untuk data terbaru.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/kurs-dollar.html">Kurs dollar hari ini + kalkulator</a>
<a href="/harga-emas-dunia.html">Harga emas dunia hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "kurs-mata-uang-dunia.html",
                 "Kurs Mata Uang Dunia ke Rupiah Hari Ini — USD, EUR, GBP, JPY, SGD (BI, 1 Des 2026)",
                 "Kurs mata uang dunia ke rupiah hari ini (Bank Indonesia, 1 Des 2026): USD Rp 18.392, EUR Rp 20.068, GBP Rp 24.042, JPY Rp 115, SGD Rp 14.260, AUD Rp 12.224, CNY Rp 2.764. Plus kalkulator.",
                 "Kurs mata uang dunia hari ini", body,
                 counterpart="en/world-currency-rates.html")


def page_minyak_dunia_id():
    body = f"""
<p class="lead">Harga minyak mentah dunia (Brent) hari ini per barel — dalam dollar AS dan rupiah.</p>
<p class="updated">Data: 2 Desember 2026 (Reuters; OilPriceAPI). Harga minyak berubah setiap hari perdagangan.</p>
{ad_slot()}
<table class="data">
<tr><th>Minyak mentah</th><th>Harga per barel</th><th>Setara rupiah*</th></tr>
<tr><td>Brent (ICE, patokan dunia)</td><td class="num">US$ 94,79</td><td class="num">sekitar Rp 1,74 juta</td></tr>
</table>
<p>* Setara rupiah dihitung dengan kurs tengah Bank Indonesia (Rp 18.392 per USD, JISDOR 1 Desember 2026). Satu barel minyak = 159 liter, jadi harga di atas setara sekitar Rp 10.960 per liter minyak mentah.</p>
<p>Minyak Brent naik sekitar 5% pada 1 Desember 2026 menjadi US$ 94,79 per barel dan bertahan di dekat US$ 95 pada 2 Desember 2026, setelah serangan terhadap kapal tanker di Teluk Persia (Reuters, 2 Desember 2026).</p>
<h2>Kenapa harga minyak dunia penting untuk Indonesia?</h2>
<p>Harga minyak mentah dunia adalah salah satu penentu <a href="/harga-bbm.html">harga BBM di Indonesia</a>. Saat harga Brent naik dan rupiah melemah, biaya impor BBM ikut naik — dan sebaliknya. Brent adalah patokan harga untuk sekitar dua pertiga minyak mentah yang diperdagangkan di dunia.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga di halaman ini adalah acuan 2 Desember 2026, bukan harga real-time. Periksa sumber resmi (OilPriceAPI atau Reuters) untuk harga terbaru.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-bbm.html">Harga BBM hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-minyak-dunia.html",
                 "Harga Minyak Dunia Hari Ini — Brent per Barel dalam USD & Rupiah (2 Des 2026)",
                 "Harga minyak dunia hari ini: Brent US$ 94,79 per barel (sekitar Rp 1,74 juta). OilPriceAPI & Reuters, 2 Desember 2026.",
                 "Harga minyak dunia hari ini", body,
                 counterpart="en/brent-oil-price.html")


def page_tentang_id():
    body = """
<p class="lead">Info Harian adalah situs informasi praktis harian berbahasa Indonesia.</p>
<p>Kami merangkum informasi yang paling sering dicari orang Indonesia setiap hari — harga emas, harga BBM, kurs dollar, jadwal libur sekolah, cara cek bantuan pemerintah (BSU), dan info CPNS — dalam halaman yang ringkas dan mudah dibaca di HP.</p>
<h2>Sumber data</h2>
<p>Angka di situs ini diambil dari sumber resmi (antara lain Pegadaian, Pertamina, Bank Indonesia, Kementerian Ketenagakerjaan, dan BKN) serta data pasar dunia (GoldPrice.com, CoinGecko/CoinMarketCap, dan OilPriceAPI), dan diberi tanggal. Karena harga dan jadwal dapat berubah, setiap halaman mencantumkan tanggal data dan mengarahkan pembaca ke sumber resmi untuk pengecekan terbaru.</p>
<h2>Bukan situs resmi pemerintah</h2>
<p>Info Harian bukan situs pemerintah dan tidak berafiliasi dengan instansi mana pun. Situs ini hanya membantu merangkum informasi publik agar mudah ditemukan.</p>
<h2>Iklan</h2>
<p>Situs ini menampilkan iklan dari Google AdSense. Iklan membantu biaya operasional situs agar tetap gratis untuk pembaca.</p>
<p>Pertanyaan atau koreksi data? Silakan hubungi kami melalui <a href="/kontak.html">halaman kontak</a>.</p>
"""
    return render("id", "tentang.html",
                 "Tentang Info Harian — Situs Informasi Praktis Harian",
                 "Tentang Info Harian: situs informasi praktis harian berbahasa Indonesia — harga, kurs, libur, bansos, dan CPNS, dirangkum dari sumber resmi.",
                 "Tentang Info Harian", body)


def page_kontak_id():
    body = """
<p class="lead">Punya pertanyaan, koreksi data, atau usulan topik? Hubungi redaksi Info Harian.</p>
<div class="note"><strong>Email redaksi:</strong> <a href="mailto:mutsani.kahfi@gmail.com">mutsani.kahfi@gmail.com</a></div>
<h2>Kirim pesan</h2>
<form class="converter" action="#" method="post" onsubmit="alert('Formulir kontak akan dihubungkan ke email redaksi.'); return false;">
<label for="nama">Nama</label>
<input id="nama" name="nama" type="text" required>
<label for="email">Email</label>
<input id="email" name="email" type="email" required>
<label for="pesan">Pesan</label>
<input id="pesan" name="pesan" type="text" required>
<p class="result"><button type="submit" style="font-size:17px;padding:10px 18px;cursor:pointer;">Kirim pesan</button></p>
</form>
<p>Untuk koreksi data yang mendesak, sertakan tautan sumber resmi agar dapat kami verifikasi.</p>
"""
    return render("id", "kontak.html",
                 "Kontak Info Harian — Hubungi Redaksi",
                 "Hubungi redaksi Info Harian untuk pertanyaan, koreksi data, atau usulan topik.",
                 "Kontak kami", body)


def page_privasi_id():
    body = """
<p class="lead">Kebijakan privasi situs Info Harian.</p>
<p class="updated">Terakhir diperbarui: 1 Desember 2026.</p>
<h2>Data yang kami kumpulkan</h2>
<p>Situs ini tidak meminta Anda membuat akun dan tidak mengumpulkan data pribadi secara langsung, kecuali pesan yang Anda kirim melalui formulir kontak (nama, email, dan isi pesan) yang hanya dipakai untuk membalas pesan Anda.</p>
<h2>Cookie dan iklan</h2>
<p>Situs ini menampilkan iklan dari <strong>Google AdSense</strong>. Google dan vendor pihak ketiga menggunakan cookie untuk menampilkan iklan berdasarkan kunjungan Anda ke situs ini dan situs lain di internet.</p>
<p>Anda dapat menonaktifkan personalisasi iklan kapan saja melalui <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Pengaturan Iklan Google</a>. Anda juga dapat menonaktifkan cookie iklan pihak ketiga melalui <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info/choices</a>.</p>
<p>Situs ini juga memakai <strong>Google Analytics</strong> untuk menghitung jumlah pengunjung dan halaman yang paling sering dibuka. Google Analytics memakai cookie dan tidak menampilkan identitas pribadi pengunjung kepada kami.</p>
<h2>Tautan keluar</h2>
<p>Situs ini berisi tautan ke situs resmi pemerintah dan lembaga lain. Kebijakan privasi situs-situs tersebut berlaku masing-masing dan berada di luar kendali kami.</p>
<h2>Perubahan kebijakan</h2>
<p>Kebijakan ini dapat diperbarui sewaktu-waktu; tanggal pembaruan akan dicantumkan di atas.</p>
<p>Pertanyaan tentang kebijakan ini dapat disampaikan melalui <a href="/kontak.html">halaman kontak</a>.</p>
"""
    return render("id", "kebijakan-privasi.html",
                 "Kebijakan Privasi — Info Harian",
                 "Kebijakan privasi Info Harian: cookie, iklan Google AdSense, dan data yang kami kumpulkan.",
                 "Kebijakan privasi", body)


# =====================================================================
# JADWAL SHOLAT — data dari AlAdhan API (metode Kemenag, WIB),
# disimpan di data/sholat-*.json agar build ulang tidak perlu internet.
# =====================================================================

def _sholat_rows(path, table_id, month_label):
    import json
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        data = json.load(f)["data"]
    rows = []
    for day in data:
        t = day["timings"]
        clean = lambda k: t[k].split(" (")[0]
        d = int(day["date"]["gregorian"]["day"])
        rows.append(
            f'<tr data-day="{d}"><td>{d} {month_label}</td>'
            f'<td>{clean("Fajr")}</td><td>{clean("Dhuhr")}</td>'
            f'<td>{clean("Asr")}</td><td>{clean("Maghrib")}</td>'
            f'<td>{clean("Isha")}</td></tr>')
    return "\n".join(rows)


_SHOLAT_SCRIPT = """
<script>
(function(){var d=new Date();if(d.getFullYear()!==2026||d.getMonth()!==11)return;
["tabel-jakarta","tabel-lampung","tabel-surabaya","tabel-bandung","tabel-medan","tabel-makassar"].forEach(function(id){
var r=document.querySelector("#"+id+' tr[data-day="'+d.getDate()+'"]');
if(r){r.style.background="#fff3cd";r.style.color="#111827";r.style.fontWeight="bold";}});})();
</script>
"""


def page_jadwal_sholat_id():
    jkt = _sholat_rows("data/sholat-jakarta-des2026.json", "tabel-jakarta", "Des")
    lpg = _sholat_rows("data/sholat-lampung-des2026.json", "tabel-lampung", "Des")
    sby = _sholat_rows("data/sholat-surabaya-des2026.json", "tabel-surabaya", "Des")
    bdg = _sholat_rows("data/sholat-bandung-des2026.json", "tabel-bandung", "Des")
    mdn = _sholat_rows("data/sholat-medan-des2026.json", "tabel-medan", "Des")
    mks = _sholat_rows("data/sholat-makassar-des2026.json", "tabel-makassar", "Des")
    body = f"""
<p class="lead">Jadwal sholat Desember 2026 untuk 6 kota besar — Jakarta, Surabaya, Bandung, Medan, Makassar (WITA), dan Bandar Lampung: Subuh, Dzuhur, Ashar, Maghrib, dan Isya. Baris hari ini ditandai kuning secara otomatis.</p>
<p class="updated">Periode: 1–31 Desember 2026 (21 Jumadilakhir–22 Rajab 1448 H). Sumber: AlAdhan API, metode Kementerian Agama RI (Kemenag).</p>
{ad_slot()}
<h2>Jakarta (WIB)</h2>
<table class="data" id="tabel-jakarta">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{jkt}
</table>
<h2>Bandar Lampung (WIB)</h2>
<table class="data" id="tabel-lampung">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{lpg}
</table>
<h2>Surabaya (WIB)</h2>
<table class="data" id="tabel-surabaya">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{sby}
</table>
<h2>Bandung (WIB)</h2>
<table class="data" id="tabel-bandung">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{bdg}
</table>
<h2>Medan (WIB)</h2>
<table class="data" id="tabel-medan">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{mdn}
</table>
<h2>Makassar (WITA)</h2>
<table class="data" id="tabel-makassar">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{mks}
</table>
{_SHOLAT_SCRIPT}
<p>Waktu sholat dapat berbeda beberapa menit antar daerah, bahkan dalam satu kota. Untuk jadwal resmi, periksa <a href="https://bimasislam.kemenag.go.id/jadwalshalat" target="_blank" rel="noopener">jadwal sholat Kemenag (Bimas Islam)</a> atau masjid terdekat. Waktu di atas memakai metode perhitungan Kemenag (Fajr 20°, Isha 18°).</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> jadwal bulan Januari 2027 akan ditambahkan menjelang akhir Desember.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/libur-sekolah.html">Jadwal libur sekolah</a>
<a href="/en/prayer-times.html">Prayer times in English</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "jadwal-sholat.html",
                 "Jadwal Sholat Desember 2026 — 6 Kota Besar",
                 "Jadwal sholat Desember 2026 di 6 kota besar (Jakarta, Surabaya, Bandung, Medan, Makassar, Bandar Lampung): Subuh, Dzuhur, Ashar, Maghrib, Isya. Metode Kemenag, 1–31 Desember 2026.",
                 "Jadwal sholat Desember 2026", body,
                 counterpart="en/prayer-times.html")


PAGES_ID = [
    page_index_id, page_emas_id, page_emas_dunia_id, page_bitcoin_id,
    page_bbm_id, page_minyak_dunia_id, page_kurs_id, page_kurs_dunia_id,
    page_libur_id, page_bsu_id, page_cpns_id,
    page_jadwal_sholat_id,
    page_tentang_id, page_kontak_id, page_privasi_id,
]

# =====================================================================
# KONTEN BAHASA INGGRIS
# (Hanya untuk halaman yang dicari pengunjung luar negeri.
#  Semua angka diturunkan dari data 1 Des 2026 yang sama.)
# =====================================================================

GRAMS_PER_TROY_OZ = 31.1035
RATE_LO, RATE_HI = 18380, 18400  # Rp per USD, 2 Des 2026


def usd_range(idr_per_gram):
    """Kembalikan (usd/gram, usd/troy oz) sebagai rentang dari kurs yang ada."""
    per_g_hi = idr_per_gram / RATE_LO   # kurs rendah -> USD lebih besar
    per_g_lo = idr_per_gram / RATE_HI
    per_oz_lo = per_g_lo * GRAMS_PER_TROY_OZ
    per_oz_hi = per_g_hi * GRAMS_PER_TROY_OZ
    return per_g_lo, per_g_hi, per_oz_lo, per_oz_hi


def fmt_usd(x):
    return f"${x:,.2f}"


def page_index_en():
    body = f"""
<p class="lead">Daily practical information about Indonesia: gold price, fuel prices, USD to IDR exchange rate, and public &amp; school holidays — in English, for visitors, expats, and anyone planning a trip.</p>
<p class="updated">Last updated: 2 December 2026. Prices and schedules can change — always check official sources.</p>
{ad_slot()}
<h2>Today at a glance</h2>
<div class="cards">
<a class="card" href="/en/gold-price.html"><span class="label">Gold Price · 2 Dec 2026</span><span class="value">Antam Rp 2,535,000</span><span class="desc">per gram (Pegadaian). About US$137.77–137.92 per gram.</span></a>
<a class="card" href="/en/usd-to-idr.html"><span class="label">Exchange Rate · 2 Dec 2026</span><span class="value">Rp 18,380–18,400</span><span class="desc">per 1 US dollar. The rate moves every day.</span></a>
<a class="card" href="/en/fuel-prices.html"><span class="label">Fuel Prices · 1 Dec 2026</span><span class="value">Pertalite Rp 10,000</span><span class="desc">per litre. Pertamax Rp 15,950, BP 92 Rp 16,130.</span></a>
<a class="card" href="/en/indonesia-holidays.html"><span class="label">Holidays</span><span class="value">Christmas 25 Dec 2026</span><span class="desc">Public holiday. School holidays start around 9 Dec 2026.</span></a>
<a class="card" href="/en/world-gold-price.html"><span class="label">World Gold · 2 Dec 2026</span><span class="value">$3,600 / oz</span><span class="desc">Spot XAU/USD. Per gram $115.74, about Rp 2,129,000.</span></a>
<a class="card" href="/en/bitcoin-price.html"><span class="label">Bitcoin · 2 Dec 2026</span><span class="value">about $60,200</span><span class="desc">About Rp 1.11 billion. Ethereum about $1,676.</span></a>
<a class="card" href="/en/world-currency-rates.html"><span class="label">World Rates · 1 Dec 2026</span><span class="value">EUR Rp 20,068</span><span class="desc">Bank Indonesia rates: GBP Rp 24,042, SGD Rp 14,260, JPY Rp 115.</span></a>
<a class="card" href="/en/prayer-times.html"><span class="label">Prayer Times · Dec 2026</span><span class="value">Fajr 04:04 WIB</span><span class="desc">6 major cities, Kemenag method. Today's row is highlighted.</span></a>
<a class="card" href="/en/brent-oil-price.html"><span class="label">Brent Oil · 2 Dec 2026</span><span class="value">$94.79 / barrel</span><span class="desc">About Rp 1.74 million per barrel. Up ~5% on 1 Dec.</span></a>
</div>
<h2>Christmas &amp; New Year travel 2026/2027</h2>
<p>The Indonesian government is offering transport discounts for the Christmas and New Year holidays (Nataru) 2026/2027, including airline tickets free of VAT up to 100%. Christmas Day (25 December 2026) is a public holiday, with a collective leave day on Thursday, 24 December 2026 — a long weekend from 24 to 27 December 2026. <a href="/en/indonesia-holidays.html">See the full holiday list →</a></p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> daily price figures on this site were updated 2 December 2026 from official sources and may change. Gold prices and exchange rates move daily; school holiday dates vary by province — check local announcements.</div>
<p>Looking for more topics in Indonesian? Visit the <a href="/index.html">Bahasa Indonesia version</a> (daily prices, BSU aid, CPNS 2026).</p>
"""
    return render("en", "en/index.html",
                 "Daily Info Indonesia — Gold Price, USD to IDR, Fuel Prices & Holidays",
                 "Daily practical information about Indonesia in English: gold price today, USD to IDR exchange rate, fuel prices, and public & school holidays 2026/2027.",
                 "Daily info about Indonesia", body)


def page_gold_en():
    rows = []
    for name, idr in [("Antam", 2535000), ("UBS", 2384000), ("Galeri 24", 2361000)]:
        g_lo, g_hi, oz_lo, oz_hi = usd_range(idr)
        rows.append(
            f"<tr><td>{name}</td><td class=\"num\">Rp {idr:,}</td>"
            f"<td class=\"num\">{fmt_usd(g_lo)}–{fmt_usd(g_hi)}</td>"
            f"<td class=\"num\">{fmt_usd(oz_lo)}–{fmt_usd(oz_hi)}</td></tr>")
    body = f"""
<p class="lead">Gold price in Indonesia today — Pegadaian data, 2 December 2026.</p>
<p class="updated">Data: 2 December 2026 (Pegadaian). Gold prices change every day.</p>
{ad_slot()}
<table class="data">
<tr><th>Gold</th><th>IDR / gram</th><th>USD / gram*</th><th>USD / troy oz*</th></tr>
{''.join(rows)}
</table>
<p>* US dollar figures are converted from the rupiah price above using the 2 December 2026 exchange rate of Rp 18,380–18,400 per USD and 1 troy ounce = 31.1035 grams. They are approximate — the rupiah price is the authoritative figure.</p>
<p>The prices above are selling prices per gram on 2 December 2026 according to Pegadaian. Buyback prices (selling your gold back) are usually different — check directly with Pegadaian or an official gold shop before buying or selling.</p>
<h2>What moves the gold price</h2>
<p>The gold price follows the international gold price, the rupiah–US dollar exchange rate, and global economic conditions. That is why the price in rupiah can rise or fall daily even when the world gold price is relatively stable.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> prices can change at any time. Check official sources (Pegadaian / Antam) for the latest price before buying or selling.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/world-gold-price.html">World gold price today</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/fuel-prices.html">Fuel prices in Indonesia</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/gold-price.html",
                 "Gold Price Today in Indonesia — Antam per Gram & per Troy Ounce (USD)",
                 "Gold price today in Indonesia: Antam Rp 2,535,000 per gram (about US$137.77–137.92/g, US$4,285–4,290 per troy oz), UBS and Galeri 24 included. Pegadaian, 2 Dec 2026.",
                 "Gold price today in Indonesia", body,
                 counterpart="harga-emas.html")


def page_usd_en():
    body = f"""
<p class="lead">US dollar to Indonesian rupiah exchange rate today.</p>
<p class="updated">Data: 2 December 2026. Exchange rates move every day.</p>
{ad_slot()}
<div class="converter">
<p><strong>USD to IDR today: around Rp 18,380 – Rp 18,400 per 1 US dollar.</strong></p>
<label for="usd">Amount (USD)</label>
<input id="usd" type="number" value="100" min="0" oninput="hitungKurs()">
<label for="rate">Reference rate (Rp per USD) — you can change it</label>
<input id="rate" type="number" value="18400" min="0" oninput="hitungKurs()">
<p class="result" id="hasil">Rp 1,840,000</p>
<p style="font-size:14px;color:#6b7280;">This calculator uses the 2 December 2026 reference figure and is not a live rate. For transactions, use your bank or money changer rate.</p>
</div>
{CONVERTER_JS}
<p>The rupiah traded around Rp 18,380–18,400 per US dollar on 2 December 2026. The rate changes daily with market conditions and Bank Indonesia policy.</p>
<h2>Check the official rate</h2>
<p>For the official reference rate, check Bank Indonesia. Banks and money changers use separate buying and selling rates that differ from the mid rate.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the figures on this page are the 2 December 2026 range, not a live rate. Check official sources before any transaction.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/world-currency-rates.html">World currency rates to rupiah</a>
<a href="/en/gold-price.html">Gold price today in Indonesia</a>
<a href="/en/fuel-prices.html">Fuel prices in Indonesia</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/usd-to-idr.html",
                 "USD to IDR Exchange Rate Today — US Dollar to Rupiah + Converter",
                 "USD to IDR today: around Rp 18,380–18,400 per US dollar (2 December 2026). Converter and explanation of the exchange rate.",
                 "USD to IDR exchange rate today", body,
                 counterpart="kurs-dollar.html")


def page_fuel_en():
    body = f"""
<p class="lead">Fuel prices in Indonesia per litre — for tourists, expats, and drivers. Pertamina data, 1 December 2026.</p>
<p class="updated">Data: 1 December 2026 (Pertamina). Prices may change with government policy.</p>
{ad_slot()}
<table class="data">
<tr><th>Fuel</th><th>Price per litre</th><th>Notes</th></tr>
<tr><td>Pertalite</td><td class="num">Rp 10,000</td><td>Subsidised petrol (RON 90)</td></tr>
<tr><td>Pertamax</td><td class="num">Rp 15,950</td><td>Petrol (RON 92)</td></tr>
<tr><td>BP 92</td><td class="num">Rp 16,130</td><td>Petrol (RON 92, BP stations)</td></tr>
</table>
<p>Prices are in Indonesian rupiah per litre, as of 1 December 2026. Fuel prices can differ between regions and may change at any time following government adjustments and world oil prices.</p>
<h2>Notes for visitors</h2>
<ul class="tight">
<li>Pertalite is subsidised fuel — check whether your vehicle is eligible to use it.</li>
<li>For the latest prices, check official Pertamina announcements or the nearest petrol station.</li>
</ul>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> prices can change. Check official sources before a long trip.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/brent-oil-price.html">World oil price (Brent) today</a>
<a href="/en/gold-price.html">Gold price today in Indonesia</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/fuel-prices.html",
                 "Fuel Prices in Indonesia Today — Pertalite, Pertamax per Litre (Dec 2026)",
                 "Fuel prices in Indonesia per litre: Pertalite Rp 10,000, Pertamax Rp 15,950, BP 92 Rp 16,130 (Pertamina, 1 December 2026).",
                 "Fuel prices in Indonesia", body,
                 counterpart="harga-bbm.html")


def page_holidays_en():
    body = f"""
<p class="lead">Public holidays and school holidays in Indonesia 2026/2027 — for tourists, expats, and families planning a trip.</p>
<p class="updated">Data: 1 December 2026. Dates may vary by province and school.</p>
{ad_slot()}
<h2>School holidays — odd semester</h2>
<p>School holidays for the odd semester start around <strong>9 December 2026</strong>. Exact dates vary by provincial education calendar and each school's announcement — check with the school concerned.</p>
<h2>Christmas &amp; New Year holidays</h2>
<table class="data">
<tr><th>Date</th><th>Holiday</th></tr>
<tr><td>Thursday, 24 December 2026</td><td>Collective leave day (Christmas)</td></tr>
<tr><td>Friday, 25 December 2026</td><td>Christmas Day — public holiday</td></tr>
<tr><td>24–27 December 2026</td><td>Long weekend (Thursday–Sunday)</td></tr>
</table>
<h2>Christmas &amp; New Year travel discounts 2026/2027</h2>
<p>The Indonesian government is offering transport discounts for the Christmas and New Year holidays (Nataru) 2026/2027, including airline tickets free of VAT up to 100%. Check the terms and promo period with the airline or official government channels.</p>
<h2>Public holidays in 2027</h2>
<p>The full 2027 public-holiday calendar is set by the joint ministerial decree (SKB 3 Menteri). Check official sources for the complete list before planning travel.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> school holiday dates follow the regional education calendar. Check official announcements from the school or local education office for exact dates.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/fuel-prices.html">Fuel prices in Indonesia</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/indonesia-holidays.html",
                 "Indonesia Public & School Holidays 2026/2027 — Christmas, New Year",
                 "Indonesia holidays 2026/2027: school holidays from around 9 December 2026, Christmas Day 25 December public holiday, collective leave 24 December, plus Nataru travel discounts.",
                 "Indonesia holidays 2026/2027", body,
                 counterpart="libur-sekolah.html")


def page_world_gold_en():
    body = f"""
<p class="lead">World gold price (spot XAU/USD) today per troy ounce and per gram — in US dollars and Indonesian rupiah.</p>
<p class="updated">Data: 2 December 2026 (GoldPrice.com). The world gold price moves every second while markets are open.</p>
{ad_slot()}
<table class="data">
<tr><th>Unit</th><th>World price (USD)</th><th>In rupiah*</th></tr>
<tr><td>1 troy ounce (31.1035 g)</td><td class="num">$3,600</td><td class="num">about Rp 66.2 million</td></tr>
<tr><td>1 gram</td><td class="num">$115.74</td><td class="num">about Rp 2,129,000</td></tr>
<tr><td>1 kilogram</td><td class="num">$115,743</td><td class="num">about Rp 2.13 billion</td></tr>
</table>
<p>* Rupiah equivalents use the Bank Indonesia mid rate (Rp 18,392 per USD, JISDOR 1 December 2026). They are estimates — retail gold prices in Indonesia are higher because of premiums, minting costs, and taxes.</p>
<p>On 2 December 2026 the world gold price was around $3,600 per troy ounce, down from $3,653 on 1 December 2026 (GoldPrice.com).</p>
<h2>How does this compare with gold in Indonesia?</h2>
<p>The world price is the international spot price for pure gold bullion. <a href="/en/gold-price.html">Antam gold in Indonesia</a> (Rp 2,535,000 per gram, 2 December 2026) costs more than the rupiah equivalent of the world price because it already includes producer premiums, minting, distribution, and taxes.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the world gold price changes constantly while markets are open. The figures on this page are the 2 December 2026 reference — check official sources (GoldPrice.com or LBMA) for the latest price before buying or selling.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/gold-price.html">Gold price today in Indonesia</a>
<a href="/en/bitcoin-price.html">Bitcoin price today</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/world-gold-price.html",
                 "World Gold Price Today — XAU/USD per Troy Ounce & Gram (Dec 2, 2026)",
                 "World gold price today: $3,600 per troy ounce, $115.74 per gram (about Rp 2,129,000/g). Spot XAU/USD, GoldPrice.com, 2 December 2026.",
                 "World gold price today", body,
                 counterpart="harga-emas-dunia.html")


def page_bitcoin_en():
    body = f"""
<p class="lead">Bitcoin (BTC) and Ethereum (ETH) price today in US dollars and Indonesian rupiah.</p>
<p class="updated">Data: 2 December 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Crypto prices change every second.</p>
{ad_slot()}
<table class="data">
<tr><th>Crypto</th><th>Price (USD)</th><th>In rupiah*</th><th>Last 30 days</th></tr>
<tr><td>Bitcoin (BTC)</td><td class="num">about $60,200</td><td class="num">about Rp 1.11 billion</td><td class="num">down ~23%</td></tr>
<tr><td>Ethereum (ETH)</td><td class="num">about $1,676</td><td class="num">about Rp 30.8 million</td><td class="num">down ~24%</td></tr>
</table>
<p>* Rupiah equivalents use the Bank Indonesia mid rate (Rp 18,392 per USD, JISDOR 1 December 2026). Bitcoin traded in a range of $59,500–$61,500 during 2 December 2026 (Binance via Finnhub); Ethereum around $1,676.</p>
<p>Bitcoin is trying to stabilise around $60,000 after falling about 23% over the past month — its worst month of 2026 (FXStreet, 2 December 2026). Ethereum is down about 24% over the same period.</p>
<h2>Before buying crypto</h2>
<ul class="tight">
<li>Crypto prices are extremely volatile — they can move thousands of dollars in a single day.</li>
<li>This page shows market prices only; it is <strong>not investment advice</strong>.</li>
<li>In Indonesia, crypto is traded as an asset on exchanges licensed by Bappebti — check a platform's legality before trading.</li>
</ul>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> prices on this page are the 2 December 2026 reference, not live prices. Check CoinGecko or CoinMarketCap for the latest price before trading.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/world-gold-price.html">World gold price today</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/bitcoin-price.html",
                 "Bitcoin Price Today — BTC & ETH in USD and Rupiah (Dec 2, 2026)",
                 "Bitcoin price today: about $60,200 (Rp 1.11 billion), Ethereum about $1,676 (Rp 30.8 million). CoinGecko / CoinMarketCap, 2 December 2026.",
                 "Bitcoin price today", body,
                 counterpart="harga-bitcoin.html")


CONVERTER_RATES_JS = """
<script>
var KURS_DUNIA_EN = {USD: 18392, EUR: 20068.43, GBP: 24042.02, JPY: 115.12, SGD: 14259.58, AUD: 12224.24, CNY: 2764.40};
function hitungKursDuniaEn() {
  var jml = parseFloat(document.getElementById('amt').value) || 0;
  var kode = document.getElementById('cur').value;
  var idr = jml * KURS_DUNIA_EN[kode];
  document.getElementById('hasilRates').textContent =
    'Rp ' + Math.round(idr).toLocaleString('en-US');
}
</script>
"""


def page_world_rates_en():
    body = f"""
<p class="lead">Major world currencies against the Indonesian rupiah — Bank Indonesia reference rates, 1 December 2026.</p>
<p class="updated">Data: 1 December 2026 (Bank Indonesia — transaction rates &amp; non-USD/IDR reference rates).</p>
{ad_slot()}
<table class="data">
<tr><th>Currency</th><th>Code</th><th>Mid rate (Rp)</th></tr>
<tr><td>US Dollar</td><td>USD</td><td class="num">18,392.00</td></tr>
<tr><td>Euro</td><td>EUR</td><td class="num">20,068.43</td></tr>
<tr><td>British Pound</td><td>GBP</td><td class="num">24,042.02</td></tr>
<tr><td>Japanese Yen (per 1 yen)</td><td>JPY</td><td class="num">115.12</td></tr>
<tr><td>Singapore Dollar</td><td>SGD</td><td class="num">14,259.58</td></tr>
<tr><td>Australian Dollar</td><td>AUD</td><td class="num">12,224.24</td></tr>
<tr><td>Chinese Yuan</td><td>CNY</td><td class="num">2,764.40</td></tr>
</table>
<p>These are Bank Indonesia reference rates for 1 December 2026. For the Japanese yen, Bank Indonesia sets Rp 11,512.27 per 100 yen — the table above already divides that into Rp 115.12 per 1 yen.</p>
<div class="converter">
<p><strong>Currency to rupiah converter</strong></p>
<label for="amt">Amount</label>
<input id="amt" type="number" value="100" min="0" oninput="hitungKursDuniaEn()">
<label for="cur">Currency</label>
<select id="cur" onchange="hitungKursDuniaEn()">
<option value="USD">USD — US Dollar</option>
<option value="EUR">EUR — Euro</option>
<option value="GBP">GBP — British Pound</option>
<option value="JPY">JPY — Japanese Yen</option>
<option value="SGD">SGD — Singapore Dollar</option>
<option value="AUD">AUD — Australian Dollar</option>
<option value="CNY">CNY — Chinese Yuan</option>
</select>
<p class="result" id="hasilRates">Rp 1,839,200</p>
<p style="font-size:14px;color:#6b7280;">This calculator uses Bank Indonesia reference rates of 1 December 2026 and is not a live rate. Banks and money changers use buying and selling rates that differ from the mid rate.</p>
</div>
{CONVERTER_RATES_JS}
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the figures on this page are the 1 December 2026 reference rates. For transactions, use your bank or money changer rate, and check the <a href="https://www.bi.go.id/en/statistik/informasi-kurs/kurs-acuan-non-usd-idr/Default.aspx" target="_blank" rel="noopener">official Bank Indonesia rates</a> for the latest data.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/usd-to-idr.html">USD to IDR today + converter</a>
<a href="/en/world-gold-price.html">World gold price today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/world-currency-rates.html",
                 "World Currency Rates to Rupiah Today — USD, EUR, GBP, JPY, SGD (BI, Dec 1, 2026)",
                 "World currency rates to rupiah today (Bank Indonesia, Dec 1, 2026): USD Rp 18,392, EUR Rp 20,068, GBP Rp 24,042, JPY Rp 115, SGD Rp 14,260, AUD Rp 12,224, CNY Rp 2,764. Plus converter.",
                 "World currency rates today", body,
                 counterpart="kurs-mata-uang-dunia.html")


def page_brent_en():
    body = f"""
<p class="lead">World crude oil price (Brent) today per barrel — in US dollars and Indonesian rupiah.</p>
<p class="updated">Data: 2 December 2026 (Reuters; OilPriceAPI). Oil prices change every trading day.</p>
{ad_slot()}
<table class="data">
<tr><th>Crude oil</th><th>Price per barrel</th><th>In rupiah*</th></tr>
<tr><td>Brent (ICE, world benchmark)</td><td class="num">$94.79</td><td class="num">about Rp 1.74 million</td></tr>
</table>
<p>* Rupiah equivalent uses the Bank Indonesia mid rate (Rp 18,392 per USD, JISDOR 1 December 2026). One barrel of oil = 159 litres, so the price above is about Rp 10,960 per litre of crude oil.</p>
<p>Brent rose about 5% on 1 December 2026 to $94.79 a barrel and held near $95 on 2 December 2026, after attacks on tankers in the Persian Gulf (Reuters, 2 December 2026).</p>
<h2>Why the world oil price matters for Indonesia</h2>
<p>The world crude oil price is one of the main drivers of <a href="/en/fuel-prices.html">fuel prices in Indonesia</a>. When Brent rises and the rupiah weakens, fuel import costs go up — and vice versa. Brent is the benchmark for about two-thirds of the world's internationally traded crude oil.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the price on this page is the 2 December 2026 reference, not a live price. Check official sources (OilPriceAPI or Reuters) for the latest price.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/fuel-prices.html">Fuel prices in Indonesia</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/brent-oil-price.html",
                 "World Oil Price Today — Brent per Barrel in USD & Rupiah (Dec 2, 2026)",
                 "World oil price today: Brent $94.79 per barrel (about Rp 1.74 million). OilPriceAPI & Reuters, 2 December 2026.",
                 "World oil price today", body,
                 counterpart="harga-minyak-dunia.html")


def page_prayer_times_en():
    jkt = _sholat_rows("data/sholat-jakarta-des2026.json", "tabel-jakarta", "Dec")
    lpg = _sholat_rows("data/sholat-lampung-des2026.json", "tabel-lampung", "Dec")
    sby = _sholat_rows("data/sholat-surabaya-des2026.json", "tabel-surabaya", "Dec")
    bdg = _sholat_rows("data/sholat-bandung-des2026.json", "tabel-bandung", "Dec")
    mdn = _sholat_rows("data/sholat-medan-des2026.json", "tabel-medan", "Dec")
    mks = _sholat_rows("data/sholat-makassar-des2026.json", "tabel-makassar", "Dec")
    body = f"""
<p class="lead">Indonesia prayer times for December 2026 in 6 major cities — Jakarta, Surabaya, Bandung, Medan, Makassar, and Bandar Lampung (WIB, except Makassar in WITA): Fajr, Dhuhr, Asr, Maghrib, and Isha. Today's row is highlighted in yellow automatically.</p>
<p class="updated">Period: 1–31 December 2026 (21 Jumada al-Akhirah – 22 Rajab 1448 AH). Source: AlAdhan API, using the method of the Indonesian Ministry of Religious Affairs (Kemenag).</p>
{ad_slot()}
<h2>Jakarta (WIB)</h2>
<table class="data" id="tabel-jakarta">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{jkt}
</table>
<h2>Bandar Lampung (WIB)</h2>
<table class="data" id="tabel-lampung">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{lpg}
</table>
<h2>Surabaya (WIB)</h2>
<table class="data" id="tabel-surabaya">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{sby}
</table>
<h2>Bandung (WIB)</h2>
<table class="data" id="tabel-bandung">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{bdg}
</table>
<h2>Medan (WIB)</h2>
<table class="data" id="tabel-medan">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{mdn}
</table>
<h2>Makassar (WITA)</h2>
<table class="data" id="tabel-makassar">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{mks}
</table>
{_SHOLAT_SCRIPT}
<p>Prayer times can differ by a few minutes between areas, even within one city. For the official schedule, check the <a href="https://bimasislam.kemenag.go.id/jadwalshalat" target="_blank" rel="noopener">Kemenag prayer timetable (Bimas Islam)</a> or your nearest mosque. The times above use the Kemenag calculation method (Fajr 20°, Isha 18°).</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the January 2027 timetable will be added towards the end of December.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/indonesia-holidays.html">Indonesia holidays</a>
<a href="/jadwal-sholat.html">Jadwal sholat (Bahasa Indonesia)</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/prayer-times.html",
                 "Indonesia Prayer Times December 2026 — 6 Major Cities",
                 "Indonesia prayer times December 2026 in 6 major cities (Jakarta, Surabaya, Bandung, Medan, Makassar, Bandar Lampung): Fajr, Dhuhr, Asr, Maghrib, Isha. Kemenag method, 1–31 December 2026.",
                 "Indonesia prayer times — December 2026", body,
                 counterpart="jadwal-sholat.html")


PAGES_EN = [
    page_index_en, page_gold_en, page_world_gold_en, page_bitcoin_en,
    page_usd_en, page_world_rates_en, page_fuel_en, page_brent_en,
    page_holidays_en, page_prayer_times_en,
]

SITEMAP_PAGES = [
    "index.html", "harga-emas.html", "harga-emas-dunia.html",
    "harga-bitcoin.html", "harga-bbm.html", "harga-minyak-dunia.html",
    "kurs-dollar.html", "kurs-mata-uang-dunia.html",
    "libur-sekolah.html", "jadwal-sholat.html", "cek-bsu.html", "cpns-2026.html", "tentang.html",
    "kontak.html", "kebijakan-privasi.html",
    "en/index.html", "en/gold-price.html", "en/world-gold-price.html",
    "en/bitcoin-price.html", "en/usd-to-idr.html",
    "en/world-currency-rates.html", "en/fuel-prices.html",
    "en/brent-oil-price.html", "en/indonesia-holidays.html",
    "en/prayer-times.html",
]


def main():
    import re
    for fn in PAGES_ID + PAGES_EN:
        html = fn()
        m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        slug = m.group(1).replace(BASE + "/", "")
        write(slug, html)
    # sitemap.xml
    urls = "\n".join(
        f"  <url><loc>{BASE}/{p}</loc></url>" for p in SITEMAP_PAGES)
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               f"{urls}\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    print("wrote sitemap.xml")
    # robots.txt
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    print("wrote robots.txt")


if __name__ == "__main__":
    main()
