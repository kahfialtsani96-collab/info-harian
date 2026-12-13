#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generator situs statis Info Harian (infoharian).
Jalankan:  python3 build.py
Menghasilkan semua file .html dari template + konten di bawah ini.
Semua angka berasal dari riset 1 Des 2026; jangan menambah angka tanpa sumber.
"""
import os
import re as _re
import json as _json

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
    ("jadwal-bola.html", "Jadwal Bola"),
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


# Gambar hero di-hotlink dari sumber aslinya (Wikimedia Commons / Flickr / Rawpixel,
# semua bebas lisensi, atribusi di caption). Alasan: push file biner JPG lewat
# GitHub MCP tidak bisa (push-files hanya UTF-8); upload via browser butuh laptop
# Ketua online. File lokal di images/ tetap disimpan sebagai cadangan + bukti
# lisensi (lihat images/SUMBER-GAMBAR.md). Bila nanti file lokal berhasil di-push
# ke repo, ganti lagi ke path /images/...
REMOTE_IMG = {
    "jakarta-skyline.jpg": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b6/Jakarta_Skyline_Part_2.jpg/1280px-Jakarta_Skyline_Part_2.jpg",
    "emas-batangan.jpg": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/34/400-oz-Gold-Bars-AB-01.jpg/1280px-400-oz-Gold-Bars-AB-01.jpg",
    "emas-dunia.jpg": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e7/UBS_gold_bars_with_mirrors.jpg/1280px-UBS_gold_bars_with_mirrors.jpg",
    "bitcoin.jpg": "https://live.staticflickr.com/5544/10307542203_8ecae47c05_b.jpg",
    "spbu.jpg": "https://live.staticflickr.com/3748/12697998334_5fb15a5897_b.jpg",
    "minyak-brent.jpg": "https://live.staticflickr.com/65535/54558886845_f101b1ff47_b.jpg",
    "dollar.jpg": "https://images.rawpixel.com/editor_1024/czNmcy1wcml2YXRlL3Jhd3BpeGVsX2ltYWdlcy93ZWJzaXRlX2NvbnRlbnQvbHIvcHg2NTgzNTAtaW1hZ2Uta3d2djhsbzIuanBn.jpg",
    "kurs-dunia.jpg": "https://live.staticflickr.com/3294/5857220614_2dab24d89a_b.jpg",
    "libur-sekolah.jpg": "https://live.staticflickr.com/4113/4837735722_78661eabf7_b.jpg",
    "masjid-istiqlal.jpg": "https://live.staticflickr.com/6034/6217081311_bbd544b0e4_b.jpg",
    "pekerja.jpg": "https://live.staticflickr.com/5043/5279325617_09c46cd325_b.jpg",
    "monas.jpg": "https://live.staticflickr.com/8515/8523747760_2d95fa2bb1_b.jpg",
    # Foto pemain bola tidak terkenal, lisensi Pexels (bebas dipakai, atribusi di caption)
    "bola-tendang.jpg": "https://images.pexels.com/photos/9367715/pexels-photo-9367715.jpeg?auto=compress&w=1260&h=750&dpr=1",
    "bola-kiper.jpg": "https://images.pexels.com/photos/31543263/pexels-photo-31543263/free-photo-of-soccer-goalkeeper-in-action-during-match.jpeg?auto=compress&w=1260&h=750&dpr=1",
    "bola-selebrasi.jpg": "https://images.pexels.com/photos/32110393/pexels-photo-32110393/free-photo-of-excited-soccer-players-celebrating-a-goal.jpeg?auto=compress&w=1260&h=750&dpr=1",
}


def hero(img, alt, credit, pos="center"):
    """Gambar pembuka halaman (hero) + kredit sumber (lisensi bebas, lihat images/SUMBER-GAMBAR.md).
    pos: posisi crop (object-position) — "top" untuk gambar potret seperti Monas."""
    src = REMOTE_IMG.get(img, "/images/" + img)
    return ('<figure class="hero"><img src="' + src + '" alt="' + alt +
            '" loading="lazy" style="object-position:' + pos + '"><figcaption>' + credit + '</figcaption></figure>')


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


def _strip_tags(t):
    return _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", t)).strip()

def _seo_head(lang, slug, title, desc, body):
    """JSON-LD WebPage + BreadcrumbList + FAQPage (bila ada bagian FAQ), og:image dari hero."""
    url = BASE + "/" + slug
    graph = [
        {"@type": "WebSite", "name": "Info Harian", "alternateName": "Daily Info Indonesia", "url": BASE + "/"},
        {"@type": "WebPage", "name": title, "description": desc, "url": url,
         "inLanguage": "id-ID" if lang == "id" else "en",
         "isPartOf": {"@type": "WebSite", "url": BASE + "/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Info Harian" if lang == "id" else "Daily Info Indonesia",
             "item": BASE + ("/index.html" if lang == "id" else "/en/index.html")},
            {"@type": "ListItem", "position": 2, "name": title, "item": url}]},
    ]
    faq = _re.search(r"<h2>(?:Pertanyaan yang sering ditanyakan|Frequently asked questions)</h2>(.*?)(?:<h2>|<div class=\"note\">|<div class=\"related\">|\{ad_slot|</main>|$)", body, _re.S)
    if faq:
        qa = _re.findall(r"<p><strong>(.*?)</strong>\s*(.*?)</p>", faq.group(1), _re.S)
        if qa:
            graph.append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": _strip_tags(q),
                 "acceptedAnswer": {"@type": "Answer", "text": _strip_tags(a)}} for q, a in qa]})
    ld = _json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    img = _re.search(r'<figure class="hero"><img src="([^"]+)" alt="([^"]*)"', body)
    og_img = ""
    if not img:
        og_img = (f'<meta property="og:image" content="{REMOTE_IMG["jakarta-skyline.jpg"]}">\n'
                  f'<meta name="twitter:image" content="{REMOTE_IMG["jakarta-skyline.jpg"]}">\n')
    if img:
        og_img = (f'<meta property="og:image" content="{img.group(1)}">\n'
                  f'<meta property="og:image:alt" content="{img.group(2)}">\n'
                  f'<meta name="twitter:image" content="{img.group(1)}">\n')
    return ld, og_img


def render(lang, slug, title, desc, h1, body, counterpart=None):
    """counterpart: slug halaman bahasa lain yang setara, atau None."""
    nav = nav_html(slug, lang, counterpart)
    site = SITE_ID if lang == "id" else SITE_EN
    home = "index.html" if lang == "id" else "en/index.html"
    about = "tentang.html" if lang == "id" else "en/about.html"
    contact = "kontak.html" if lang == "id" else "en/contact.html"
    privacy = "kebijakan-privasi.html" if lang == "id" else "en/privacy-policy.html"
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
        foot_links = (f"<a href=\"/{about}\">About</a> · "
                      f"<a href=\"/{contact}\">Contact</a> · "
                      f"<a href=\"/{privacy}\">Privacy Policy</a> · "
                      f"<a href=\"/index.html\">Versi Bahasa Indonesia</a>")
    ld_json, og_img = _seo_head(lang, slug, title, desc, body)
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
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}/{slug}">
<meta property="og:locale" content="{"id_ID" if lang == "id" else "en_US"}">
<meta property="og:site_name" content="{site}">
{og_img}<meta name="twitter:card" content="summary_large_image">
<meta name="robots" content="index, follow">
<script type="application/ld+json">{ld_json}</script>
<!-- ANALITIK PENGUNJUNG (Google Analytics 4, ID G-LFTZCWL0M7 — properti "Info Harian" dibuat 2 Des 2026 di akun mutsani.kahfi@gmail.com. Vercel Web Analytics TIDAK dipakai lagi: script-nya 404 di deployment drag-and-drop. Jangan hapus: tanpanya tidak ada data pengunjung.) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-LFTZCWL0M7"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-LFTZCWL0M7');
</script>
<!-- IKLAN ADSENSE (kode situs AdSense, publisher ca-pub-1509742746435785 — dipasang 4 Des 2026 atas perintah Bos setelah akun AdSense diaktifkan kembali. Jangan hapus: tanpanya AdSense tidak bisa memverifikasi situs.) -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1509742746435785" crossorigin="anonymous"></script>
<script defer src="/_vercel/insights/script.js"></script>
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
<p>&copy; 2026 {site}. Data per 13 Desember 2026 kecuali dinyatakan lain.</p>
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
{hero("jakarta-skyline.jpg", "Langit kota Jakarta saat senja", "Foto: Yohanes Budiyanto, Wikimedia Commons (CC BY 2.0)")}
<p class="updated">Terakhir diperbarui: 13 Desember 2026. Harga dan jadwal dapat berubah — periksa sumber resmi.</p>
{ad_slot()}
<h2>Ringkasan hari ini</h2>
<div class="cards">
<a class="card" href="/harga-emas.html"><span class="label">Harga Emas · 13 Des 2026</span><span class="value">Antam Rp 2.533.000</span><span class="desc">per gram (Pegadaian, data 12 Des). UBS Rp 2.389.000, Galeri 24 Rp 2.366.000.</span></a>
<a class="card" href="/harga-bbm.html"><span class="label">Harga BBM · 1 Des 2026</span><span class="value">Pertalite Rp 10.000</span><span class="desc">per liter. Pertamax Rp 15.950, BP 92 Rp 16.130.</span></a>
<a class="card" href="/kurs-dollar.html"><span class="label">Kurs Dollar · 13 Des 2026</span><span class="value">Rp 18.407–18.423</span><span class="desc">per 1 dollar AS. Kurs berfluktuasi setiap hari.</span></a>
<a class="card" href="/libur-sekolah.html"><span class="label">Libur Sekolah</span><span class="value">Mulai ± 9 Des 2026</span><span class="desc">Libur semester ganjil. Natal 25 Des, cuti bersama 24 Des.</span></a>
<a class="card" href="/cek-bsu.html"><span class="label">BSU 2026</span><span class="value">Rp 900.000</span><span class="desc">Bantuan subsidi upah, cair Nov–Des 2026. Cek di portal resmi Kemnaker.</span></a>
<a class="card" href="/cpns-2026.html"><span class="label">CPNS 2026</span><span class="value">2.364 formasi</span><span class="desc">Kementerian Pertanian. Pendaftaran mulai 27 Nov 2026 di SSCASN.</span></a>
<a class="card" href="/harga-emas-dunia.html"><span class="label">Emas Dunia · 13 Des 2026</span><span class="value">US$ 3.731 / ons</span><span class="desc">Spot XAU/USD. Per gram US$ 119,95 ≈ Rp 2.210.000.</span></a>
<a class="card" href="/harga-bitcoin.html"><span class="label">Bitcoin · 13 Des 2026</span><span class="value">≈ US$ 47.700</span><span class="desc">Sekitar Rp 879 juta. Ethereum ≈ US$ 1.461.</span></a>
<a class="card" href="/kurs-mata-uang-dunia.html"><span class="label">Kurs Dunia · 1 Des 2026</span><span class="value">EUR Rp 20.068</span><span class="desc">Kurs acuan BI: GBP Rp 24.042, SGD Rp 14.260, JPY Rp 115.</span></a>
<a class="card" href="/jadwal-sholat.html"><span class="label">Jadwal Sholat · Des 2026</span><span class="value">Subuh 04:04 WIB</span><span class="desc">6 kota besar, metode Kemenag. Baris hari ini ditandai otomatis.</span></a>
<a class="card" href="/harga-minyak-dunia.html"><span class="label">Minyak Dunia · 13 Des 2026</span><span class="value">Brent US$ 84,77</span><span class="desc">Per barel, sekitar Rp 1,56 juta. Turun ~6,0% pada 11 Des.</span></a>
<a class="card" href="/jadwal-bola.html"><span class="label">Jadwal Bola · 13 Des 2026</span><span class="value">Borneo FC vs Persebaya 19.00</span><span class="desc">BRI Super League malam ini, plus derbi Lazio vs AS Roma 18.30 WIB.</span></a>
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
<li><a href="/jadwal-bola.html">Jadwal bola hari ini: Liga Indonesia &amp; Premier League</a></li>
<li><a href="/libur-sekolah.html">Jadwal libur sekolah semester ganjil 2026</a></li>
</ul>
<div class="note"><strong>Catatan:</strong> angka harga harian di situs ini diperbarui 13 Desember 2026 dari sumber resmi dan dapat berubah. Harga emas dan kurs dollar bergerak setiap hari; jadwal libur sekolah dapat berbeda antar daerah — periksa pengumuman sekolah masing-masing.</div>
"""
    return render("id", "index.html",
                 "Harga Emas, BBM & Kurs Dollar Hari Ini — Info Harian (Desember 2026)",
                 "Info praktis harian: harga emas Antam, harga BBM Pertamina, kurs dollar ke rupiah, jadwal libur sekolah, cara cek BSU 2026, dan info CPNS 2026.",
                 "Info praktis hari ini", body)


def page_emas_id():
    body = f"""
<p class="lead">Harga emas per gram di Indonesia — data Pegadaian per 12 Desember 2026.</p>
{hero("emas-batangan.jpg", "Batangan emas Antam untuk harga emas hari ini per gram", "Foto: Andrzej Barabasz, Wikimedia Commons (CC BY-SA 4.0)")}
<p class="updated">Data: 12 Desember 2026 (Pegadaian). Harga emas berubah setiap hari.</p>
{ad_slot()}
<table class="data">
<tr><th>Jenis emas</th><th>Harga per gram</th></tr>
<tr><td>Antam</td><td class="num">Rp 2.533.000</td></tr>
<tr><td>UBS</td><td class="num">Rp 2.389.000</td></tr>
<tr><td>Galeri 24</td><td class="num">Rp 2.366.000</td></tr>
</table>
<p>Harga di atas adalah harga jual per gram pada 12 Desember 2026 menurut Pegadaian. Harga buyback (jual kembali) umumnya berbeda — periksa langsung di Pegadaian atau toko emas resmi sebelum bertransaksi.</p>
<h2>Yang memengaruhi harga emas</h2>
<p>Harga emas dunia bergerak mengikuti harga emas internasional, nilai tukar rupiah terhadap dollar AS, dan kondisi ekonomi global. Karena itu harga emas dalam rupiah dapat naik atau turun setiap hari meskipun harga emas dunia relatif stabil.</p>
<h2>Cara membaca harga emas</h2>
<p>Harga emas di halaman ini adalah <strong>harga jual per gram</strong>, yaitu harga yang Anda bayar saat membeli emas batangan. Ada tiga angka yang perlu dibedakan saat bertransaksi. Pertama, harga jual, yaitu harga beli dari toko. Kedua, harga <strong>buyback</strong>, yaitu harga saat Anda menjual kembali emas ke toko yang sama; harga buyback hampir selalu lebih rendah dari harga jual, dan selisihnya adalah margin toko. Ketiga, harga emas dunia, yaitu harga acuan internasional yang menjadi dasar harga emas di semua negara, termasuk Indonesia.</p>
<p>Emas batangan yang dijual Antam, UBS, dan Galeri 24 adalah emas bersertifikat dengan kadar kemurnian tinggi. Setiap keping disertai sertifikat yang mencantumkan berat dan kadarnya — simpan sertifikat itu bersama nota pembelian, karena keduanya dibutuhkan saat Anda menjual kembali emas tersebut.</p>
<h2>Tips membeli emas batangan</h2>
<ul class="tight">
<li><strong>Beli di tempat resmi.</strong> Pegadaian, gerai resmi Antam, dan toko emas terpercaya adalah pilihan yang aman. Hindari membeli dari penjual yang tidak jelas asal-usulnya.</li>
<li><strong>Perhatikan selisih jual dan buyback.</strong> Semakin kecil selisihnya, semakin cepat Anda bisa untung saat menjual kembali. Bandingkan selisih di beberapa tempat sebelum membeli.</li>
<li><strong>Beli bertahap.</strong> Membeli sedikit demi sedikit setiap bulan meratakan harga beli Anda, sehingga Anda tidak membeli semuanya saat harga sedang tinggi.</li>
<li><strong>Simpan sertifikat dan nota.</strong> Tanpa sertifikat, harga jual kembali emas Anda bisa jauh lebih rendah.</li>
<li><strong>Simpan dengan aman.</strong> Gunakan brankas rumah atau safe deposit box di bank untuk emas dalam jumlah besar.</li>
</ul>
<h2>Emas sebagai simpanan jangka panjang</h2>
<p>Emas umumnya dipakai sebagai simpanan jangka panjang, bukan untuk diperjualbelikan dalam hitungan hari. Nilainya cenderung bertahan saat inflasi naik dan saat pasar saham bergejolak, karena itulah banyak orang memakai emas untuk menjaga nilai tabungan. Meski begitu, harga emas tetap bisa turun dalam jangka pendek, jadi jangan memakai dana kebutuhan sehari-hari untuk membeli emas.</p>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Kapan waktu terbaik membeli emas?</strong> Tidak ada yang bisa memastikan kapan harga berada di titik terendah. Cara yang paling masuk akal adalah membeli bertahap dan memegang emas untuk jangka panjang, bukan untuk dijual dalam hitungan hari.</p>
<p><strong>Apakah harga emas di Pegadaian sama dengan harga Antam?</strong> Belum tentu sama persis. Pegadaian menjual emas dari beberapa produsen, dan tiap produsen menetapkan harga jualnya sendiri di atas harga acuan dunia. Karena itu bandingkan harga sebelum membeli.</p>
<p><strong>Di mana saya bisa menjual emas kembali?</strong> Di Pegadaian, gerai resmi produsen, atau toko emas tempat Anda membeli. Periksa dulu harga buyback hari itu, karena tiap tempat bisa berbeda.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga dapat berubah sewaktu-waktu. Periksa harga terbaru di sumber resmi (Pegadaian / Antam) sebelum membeli atau menjual.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-emas-dunia.html">Harga emas dunia hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/harga-bbm.html">Harga BBM hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-emas.html",
                 "Harga Emas Hari Ini — Antam, UBS, Galeri 24 per Gram (13 Des 2026)",
                 "Harga emas hari ini per gram: Antam Rp 2.533.000, UBS Rp 2.389.000, Galeri 24 Rp 2.366.000 (Pegadaian, 12 Desember 2026).",
                 "Harga emas hari ini", body,
                 counterpart="en/gold-price.html")


def page_bbm_id():
    body = f"""
<p class="lead">Harga BBM per liter di Indonesia — data Pertamina per 1 Desember 2026.</p>
{hero("spbu.jpg", "SPBU Pertamina tempat harga BBM hari ini per liter", "Foto: Sean MacEntee, Flickr (CC BY 2.0)")}
<p class="updated">Data: 1 Desember 2026 (Pertamina). Harga dapat berubah mengikuti kebijakan pemerintah.</p>
{ad_slot()}
<table class="data">
<tr><th>Jenis BBM</th><th>Harga per liter</th></tr>
<tr><td>Pertalite</td><td class="num">Rp 10.000</td></tr>
<tr><td>Pertamax</td><td class="num">Rp 15.950</td></tr>
<tr><td>BP 92</td><td class="num">Rp 16.130</td></tr>
</table>
<p>Harga di atas adalah harga per 1 Desember 2026. Harga BBM dapat berbeda antar daerah dan dapat berubah sewaktu-waktu mengikuti penyesuaian pemerintah dan harga minyak dunia.</p>
<h2>Jenis BBM yang dijual di Indonesia</h2>
<p>BBM yang dijual di SPBU Indonesia dibedakan dari angka oktan (RON, singkatan dari Research Octane Number). Semakin tinggi angka RON, semakin tahan BBM tersebut terhadap ketukan mesin (ngelitik) dan semakin cocok untuk mesin berkompresi tinggi. Jenis yang paling umum: <strong>Pertalite</strong> (RON 90, BBM bersubsidi), <strong>Pertamax</strong> (RON 92), <strong>Pertamax Turbo</strong> (RON 98), serta <strong>Dexlite</strong> dan <strong>Pertamina Dex</strong> untuk mesin diesel.</p>
<p>Gunakan BBM sesuai rekomendasi pabrikan kendaraan Anda. BBM dengan RON lebih tinggi dari yang dibutuhkan tidak otomatis membuat kendaraan lebih irit atau lebih bertenaga — yang terpenting adalah kecocokan dengan spesifikasi mesin.</p>
<h2>Bagaimana harga BBM ditentukan</h2>
<p>Harga BBM di Indonesia dibedakan menjadi dua kelompok. BBM bersubsidi, seperti Pertalite, harganya ditetapkan pemerintah dan dijaga agar tetap terjangkau. BBM non-subsidi, seperti Pertamax, harganya mengikuti harga minyak mentah dunia, nilai tukar rupiah terhadap dollar, dan pajak — sehingga bisa berubah mengikuti pasar. Harga BBM juga dapat berbeda antar daerah karena biaya distribusi dan pajak daerah yang tidak sama.</p>
<p>Karena itu, saat harga minyak dunia naik tajam atau rupiah melemah, harga BBM non-subsidi biasanya ikut naik. Sebaliknya, harga BBM bersubsidi hanya berubah bila pemerintah memutuskan penyesuaian.</p>
<h2>Tips hemat BBM</h2>
<ul class="tight">
<li><strong>Berkendara halus.</strong> Hindari akselerasi dan pengereman mendadak; kecepatan yang stabil memakai BBM lebih sedikit.</li>
<li><strong>Periksa tekanan ban.</strong> Ban yang kurang angin membuat mesin bekerja lebih berat dan boros BBM.</li>
<li><strong>Servis berkala.</strong> Filter udara kotor dan busi aus membuat pembakaran tidak sempurna dan BBM terbuang.</li>
<li><strong>Matikan mesin saat berhenti lama.</strong> Menyalakan mesin lebih dari beberapa menit saat berhenti hanya membuang BBM.</li>
<li><strong>Kurangi beban berlebih.</strong> Barang yang tidak perlu di bagasi menambah berat kendaraan dan konsumsi BBM.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Kenapa harga BBM berbeda antar daerah?</strong> Karena biaya pengiriman BBM ke tiap daerah berbeda dan ada pajak daerah yang tidak sama. Daerah yang jauh dari kilang atau pelabuhan umumnya memiliki harga yang sedikit lebih tinggi.</p>
<p><strong>Di mana cek harga BBM terbaru?</strong> Di pengumuman resmi Pertamina, aplikasi MyPertamina, atau papan harga di SPBU terdekat.</p>
<p><strong>Apakah Pertalite boleh dipakai semua kendaraan?</strong> Pertalite adalah BBM bersubsidi yang ditujukan bagi kendaraan yang berhak. Pastikan kendaraan Anda termasuk yang berhak menggunakannya.</p>
<p><strong>Apakah boleh mencampur Pertalite dan Pertamax?</strong> Secara teknis keduanya sama-sama bensin sehingga bisa dicampur, tetapi hasilnya hanya rata-rata dari keduanya. Mencampur tidak membuat kualitasnya naik dan tidak disarankan sebagai kebiasaan — ikuti rekomendasi pabrikan kendaraan Anda.</p>
<p><strong>Kenapa harga BBM di SPBU swasta bisa berbeda dengan SPBU Pertamina?</strong> Harga BBM bersubsidi ditetapkan pemerintah dan sama di semua SPBU. Harga BBM non-subsidi ditetapkan masing-masing operator, sehingga bisa berbeda antar SPBU dan antar daerah.</p>
<p><strong>Apakah harga BBM naik saat Lebaran?</strong> Harga BBM bersubsidi tidak berubah hanya karena musim mudik, karena harganya ditetapkan pemerintah. Harga BBM non-subsidi bisa bergerak mengikuti harga minyak dunia dan kurs pada saat itu. Pemerintah biasanya menambah pasokan dan membuka posko SPBU di jalur mudik agar ketersediaan terjaga.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga dapat berubah. Periksa sumber resmi sebelum bepergian jauh.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-minyak-dunia.html">Harga minyak dunia hari ini</a>
<a href="/harga-emas.html">Harga emas hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-bbm.html",
                 "Harga BBM Hari Ini — Pertalite, Pertamax & Solar per Liter (Desember 2026)",
                 "Harga BBM hari ini per liter: Pertalite Rp 10.000, Pertamax Rp 15.950, BP 92 Rp 16.130 (Pertamina, 1 Desember 2026).",
                 "Harga BBM hari ini", body,
                 counterpart="en/fuel-prices.html")


CONVERTER_JS = """
<script>
function hitungKurs() {
  var usd = parseFloat(document.getElementById('usd').value) || 0;
  var rate = parseFloat(document.getElementById('rate').value) || 18417;
  var idr = usd * rate;
  document.getElementById('hasil').textContent =
    'Rp ' + idr.toLocaleString('id-ID');
}
</script>
"""


def page_kurs_id():
    body = f"""
<p class="lead">Nilai tukar rupiah terhadap dollar Amerika Serikat hari ini.</p>
{hero("dollar.jpg", "Uang kertas dollar AS", "Foto: Rawpixel (CC0)")}
<p class="updated">Data: 13 Desember 2026. Kurs berfluktuasi setiap hari.</p>
{ad_slot()}
<div class="converter">
<p><strong>Kurs dollar hari ini: sekitar Rp 18.407 – Rp 18.423 per 1 dollar AS.</strong></p>
<label for="usd">Jumlah (USD)</label>
<input id="usd" type="number" value="100" min="0" oninput="hitungKurs()">
<label for="rate">Kurs acuan (Rp per USD) — dapat diubah</label>
<input id="rate" type="number" value="18423" min="0" oninput="hitungKurs()">
<p class="result" id="hasil">Rp 1.840.000</p>
<p style="font-size:14px;color:#6b7280;">Kalkulator ini memakai angka acuan 13 Desember 2026 dan bukan kurs real-time. Untuk transaksi, gunakan kurs bank atau money changer.</p>
</div>
{CONVERTER_JS}
<p>Rupiah terhadap dollar AS bergerak di kisaran Rp 18.407–18.423 menjelang perdagangan 13 Desember 2026, dengan kurs referensi JISDOR Bank Indonesia terakhir Rp 18.423 per USD (11 Desember 2026). Kurs dapat berubah setiap hari mengikuti kondisi pasar dan kebijakan Bank Indonesia.</p>
<h2>Periksa kurs resmi</h2>
<p>Untuk kurs acuan resmi, periksa situs Bank Indonesia. Bank dan money changer memakai kurs jual dan kurs beli yang berbeda dengan kurs tengah.</p>
<h2>Kurs tengah, kurs jual, dan kurs beli</h2>
<p>Ada tiga jenis kurs yang sering membingungkan. <strong>Kurs tengah</strong> adalah kurs acuan yang diterbitkan Bank Indonesia (untuk dollar AS disebut JISDOR) — angka ini dipakai sebagai patokan, bukan sebagai harga jual-beli. <strong>Kurs jual</strong> adalah harga saat bank atau money changer menjual dollar kepada Anda, sedangkan <strong>kurs beli</strong> adalah harga saat mereka membeli dollar dari Anda. Kurs jual selalu lebih tinggi dari kurs beli, dan selisih keduanya disebut spread — itulah keuntungan bank atau money changer.</p>
<p>Karena itu, jangan kaget bila kurs yang Anda dapat di bank berbeda dari kurs acuan Bank Indonesia. Angka acuan hanyalah patokan; harga transaksi Anda mengikuti kurs jual atau kurs beli di tempat penukaran.</p>
<h2>Apa yang menggerakkan kurs rupiah</h2>
<p>Nilai tukar rupiah terhadap dollar bergerak karena banyak hal. Yang paling berpengaruh antara lain suku bunga Amerika Serikat dan Bank Indonesia, harga komoditas ekspor Indonesia seperti batu bara dan minyak sawit, arus modal asing yang masuk atau keluar, kondisi ekonomi global, serta cadangan devisa. Saat dollar menguat di pasar dunia, rupiah umumnya melemah — dan sebaliknya.</p>
<p>Kurs juga bergerak karena sentimen pasar: kabar baik tentang ekonomi Indonesia bisa menguatkan rupiah, sementara ketidakpastian global bisa melemahkannya dalam waktu singkat.</p>
<h2>Tips menukar dollar</h2>
<ul class="tight">
<li><strong>Bandingkan beberapa tempat.</strong> Kurs di tiap money changer dan bank bisa berbeda cukup jauh dalam satu hari yang sama.</li>
<li><strong>Hindari penukaran di bandara dan hotel.</strong> Kurs di sana umumnya kurang menguntungkan dibanding money changer berizin di kota.</li>
<li><strong>Periksa kurs acuan Bank Indonesia dulu.</strong> Dengan begitu Anda tahu apakah kurs yang ditawarkan masih wajar.</li>
<li><strong>Hitung uang di tempat.</strong> Pastikan jumlah yang Anda terima sesuai sebelum meninggalkan loket.</li>
<li><strong>Simpan bukti penukaran.</strong> Berguna bila ada selisih atau bila Anda perlu menukar kembali sisa uang.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Kenapa kurs di bank berbeda dengan kurs Bank Indonesia?</strong> Karena bank memakai kurs jual dan kurs beli yang sudah ditambah spread dan biaya operasional, sedangkan kurs Bank Indonesia adalah kurs acuan tengah.</p>
<p><strong>Kapan kurs diperbarui?</strong> Kurs acuan Bank Indonesia diterbitkan setiap hari kerja. Di akhir pekan dan hari libur, kurs yang berlaku adalah kurs hari kerja terakhir.</p>
<p><strong>Apakah kalkulator di halaman ini kurs real-time?</strong> Bukan. Kalkulator ini memakai angka acuan tanggal yang tercantum di halaman dan hanya untuk perkiraan. Untuk transaksi, gunakan kurs bank atau money changer Anda.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> angka di halaman ini adalah kisaran 13 Desember 2026, bukan kurs real-time. Periksa sumber resmi sebelum bertransaksi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/kurs-mata-uang-dunia.html">Kurs mata uang dunia ke rupiah</a>
<a href="/harga-emas.html">Harga emas hari ini</a>
<a href="/harga-bbm.html">Harga BBM hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "kurs-dollar.html",
                 "Kurs Dollar Hari Ini — Rupiah ke USD + Kalkulator (Des 2026)",
                 "Kurs dollar hari ini: sekitar Rp 18.407–18.423 per USD (13 Desember 2026). Kalkulator USD ke rupiah dan penjelasan kurs.",
                 "Kurs dollar hari ini", body,
                 counterpart="en/usd-to-idr.html")


def page_libur_id():
    body = f"""
<p class="lead">Jadwal libur sekolah semester ganjil dan libur Natal &amp; Tahun Baru 2026/2027.</p>
{hero("libur-sekolah.jpg", "Gedung sekolah saat libur sekolah semester ganjil", "Foto: matsuyuki, Flickr (CC BY-SA 2.0)")}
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
<h2>Kalender pendidikan: bagaimana tanggal libur ditentukan</h2>
<p>Tanggal libur sekolah tidak ditetapkan secara nasional dalam satu tanggal yang sama. Setiap provinsi menyusun <strong>kalender pendidikan</strong> melalui dinas pendidikan, yang mengatur awal dan akhir semester, libur semester, serta libur hari besar keagamaan. Karena itu libur semester ganjil bisa dimulai pada tanggal yang berbeda antara satu provinsi dengan provinsi lain, dan antar sekolah pun bisa berbeda beberapa hari.</p>
<p>Selain libur semester, ada libur nasional dan cuti bersama yang ditetapkan pemerintah melalui Surat Keputusan Bersama (SKB) 3 Menteri — Menteri Agama, Menteri Ketenagakerjaan, dan Menteri PANRB. SKB ini mengatur hari libur nasional dan cuti bersama untuk satu tahun ke depan, termasuk Natal dan Tahun Baru.</p>
<h2>Libur nasional dan cuti bersama</h2>
<p><strong>Libur nasional</strong> adalah hari libur yang berlaku untuk semua orang, seperti Hari Raya Natal. <strong>Cuti bersama</strong> adalah hari libur tambahan yang ditetapkan pemerintah untuk memperpanjang akhir pekan — umumnya diikuti pegawai negeri dan banyak kantor swasta, meskipun tidak semua perusahaan wajib mengikutinya. Kombinasi libur nasional dan cuti bersama inilah yang menciptakan long weekend.</p>
<h2>Tips merencanakan liburan sekolah</h2>
<ul class="tight">
<li><strong>Pesan transportasi dan penginapan lebih awal.</strong> Harga tiket dan hotel naik saat musim liburan, terutama untuk Natal dan Tahun Baru.</li>
<li><strong>Periksa pengumuman sekolah.</strong> Tanggal pasti libur mengikuti kalender pendidikan daerah dan pengumuman sekolah masing-masing.</li>
<li><strong>Manfaatkan diskon Nataru.</strong> Periksa promo transportasi resmi pemerintah untuk periode libur Natal dan Tahun Baru.</li>
<li><strong>Siapkan dokumen perjalanan.</strong> Untuk perjalanan jauh bersama anak, pastikan tiket, identitas, dan perlengkapan sudah siap sejak jauh hari.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Apakah semua sekolah libur di tanggal yang sama?</strong> Tidak. Tanggal libur mengikuti kalender pendidikan tiap provinsi dan pengumuman tiap sekolah. Periksa pengumuman sekolah anak Anda untuk tanggal pastinya.</p>
<p><strong>Apakah cuti bersama wajib diikuti semua kantor?</strong> Cuti bersama terutama berlaku bagi pegawai negeri. Kantor swasta boleh mengikuti atau tidak, mengikuti kebijakan perusahaan masing-masing.</p>
<p><strong>Di mana melihat daftar libur nasional setahun penuh?</strong> Di Surat Keputusan Bersama (SKB) 3 Menteri yang diterbitkan pemerintah, atau di pengumuman resmi kementerian terkait.</p>
<h2>Libur semester genap</h2>
<p>Selain libur semester ganjil di bulan Desember, ada libur semester genap yang biasanya jatuh sekitar Juni–Juli, di akhir tahun ajaran. Libur ini umumnya lebih panjang dan sering dipakai keluarga untuk berlibur atau untuk persiapan masuk tahun ajaran baru. Seperti libur semester ganjil, tanggal pastinya mengikuti kalender pendidikan tiap provinsi dan pengumuman sekolah masing-masing. Di tengah semester genap juga biasanya ada libur hari raya Idulfitri yang tanggalnya mengikuti kalender Hijriah.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> jadwal libur sekolah mengikuti kalender pendidikan daerah. Periksa pengumuman resmi sekolah atau dinas pendidikan setempat untuk tanggal pastinya.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/cek-bsu.html">Cara cek BSU 2026</a>
<a href="/cpns-2026.html">Info CPNS 2026</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "libur-sekolah.html",
                 "Libur Sekolah Desember 2026 — Libur Semester Ganjil, Natal & Tahun Baru",
                 "Jadwal libur sekolah semester ganjil mulai sekitar 9 Desember 2026, Natal 25 Desember libur nasional, cuti bersama 24 Desember, plus diskon transportasi Nataru.",
                 "Libur sekolah & libur Natal 2026", body,
                 counterpart="en/indonesia-holidays.html")


def page_bsu_id():
    body = f"""
<p class="lead">Bantuan Subsidi Upah (BSU) 2026 sebesar Rp 900.000 — jadwal pencairan, syarat umum, dan cara cek status penerima di kanal resmi.</p>
{hero("pekerja.jpg", "Pekerja garmen di pabrik", "Foto: Kheel Center, Cornell University Library, Flickr (CC BY 2.0)")}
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
<h2>Bagaimana BSU disalurkan</h2>
<p>Pencairan BSU dilakukan <strong>bertahap per gelombang</strong> selama November–Desember 2026. Dana disalurkan melalui bank-bank Himbara bagi penerima yang sudah memiliki rekening, dan melalui PT Pos Indonesia bagi penerima yang belum memiliki rekening atau rekeningnya bermasalah. Karena penyaluran bertahap, tidak semua penerima menerima dana di hari yang sama — ada yang lebih dulu dan ada yang belakangan.</p>
<p>Setelah dana masuk, penerima dapat menariknya melalui ATM, kantor bank, atau kantor pos sesuai jalur penyalurannya masing-masing. Periksa status Anda secara berkala di kanal resmi agar tidak ketinggalan informasi gelombang pencairan.</p>
<h2>Sudah cek tapi status belum muncul?</h2>
<p>Jika status Anda belum muncul, kemungkinan besar pencairan Anda masih menunggu giliran gelombang berikutnya. Hal yang perlu diperiksa: pastikan NIK KTP Anda aktif dan data kepesertaan BPJS Ketenagakerjaan Anda sesuai. Jika data bermasalah, perbaiki dulu melalui BPJS Ketenagakerjaan atau Kemnaker, karena data yang tidak cocok bisa membuat Anda tidak masuk daftar penerima.</p>
<p>Jangan percaya pada pihak yang mengaku bisa memasukkan nama Anda ke daftar penerima dengan membayar sejumlah uang — itu penipuan. Daftar penerima ditetapkan dari data resmi, bukan dari perantara.</p>
<h2>Hal yang perlu diwaspadai</h2>
<ul class="tight">
<li><strong>BSU tidak dipungut biaya.</strong> Tidak ada biaya pendaftaran, biaya pencairan, atau biaya “percepatan” apa pun.</li>
<li><strong>Jangan bagikan OTP.</strong> Kode OTP dari bank atau aplikasi hanya untuk Anda; petugas resmi tidak pernah meminta OTP.</li>
<li><strong>Waspada tautan palsu.</strong> Situs pengecekan BSU yang asli hanya bsu.kemnaker.go.id dan kanal resmi BPJS Ketenagakerjaan. Tautan lain yang mirip bisa jadi situs penipuan.</li>
<li><strong>Jangan serahkan KTP asli.</strong> Pengecekan BSU hanya butuh nomor NIK, bukan KTP fisik Anda.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Apakah BSU bisa dicek tanpa NIK?</strong> Tidak. Pengecekan status penerima memakai 16 digit NIK KTP sebagai kunci pencariannya.</p>
<p><strong>Apakah harus punya rekening bank untuk menerima BSU?</strong> Tidak harus. Penerima yang tidak memiliki rekening dapat mencairkan dana melalui PT Pos Indonesia.</p>
<p><strong>Sampai kapan BSU 2026 dicairkan?</strong> Penyaluran dijadwalkan selama November–Desember 2026 secara bertahap per gelombang. Periksa status Anda berkala di kanal resmi.</p>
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
{hero("monas.jpg", "Monumen Nasional (Monas), Jakarta", "Foto: Prayitno, Flickr (CC BY 2.0)", "top")}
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
<h2>Tahapan seleksi CPNS</h2>
<p>Seleksi CPNS umumnya melalui beberapa tahap. Pertama, <strong>seleksi administrasi</strong>, yaitu pemeriksaan dokumen dan kecocokan kualifikasi dengan formasi yang dilamar. Kedua, <strong>Seleksi Kompetensi Dasar (SKD)</strong> yang menguji Tes Wawasan Kebangsaan (TWK), Tes Intelegensia Umum (TIU), dan Tes Karakteristik Pribadi (TKP). Ketiga, <strong>Seleksi Kompetensi Bidang (SKB)</strong> yang menguji kemampuan sesuai jabatan yang dilamar. Setelah itu ada pengumuman akhir dan pemberkasan bagi yang dinyatakan lulus.</p>
<p>Tiap tahap bersifat gugur — hanya peserta yang lolos satu tahap yang bisa lanjut ke tahap berikutnya. Karena itu persiapkan setiap tahap sejak awal, jangan hanya fokus pada satu tahap saja.</p>
<h2>Dokumen yang biasanya disiapkan</h2>
<ul class="tight">
<li><strong>KTP</strong> dan Kartu Keluarga untuk data identitas.</li>
<li><strong>Ijazah dan transkrip nilai</strong> sesuai kualifikasi pendidikan formasi yang dilamar.</li>
<li><strong>Pas foto</strong> terbaru dengan latar sesuai ketentuan pengumuman.</li>
<li><strong>Surat lamaran</strong> dan dokumen pendukung lain sesuai formasi, misalnya surat keterangan sehat atau sertifikat keahlian bila diminta.</li>
<li>Pastikan hasil pindaian (scan) dokumen jelas, tidak terpotong, dan ukuran berkasnya sesuai batas yang ditetapkan.</li>
</ul>
<h2>Tips lolos seleksi administrasi</h2>
<ul class="tight">
<li><strong>Baca pengumuman formasi sampai habis.</strong> Banyak yang gugur karena melewatkan satu syarat kecil yang tertulis di pengumuman.</li>
<li><strong>Pastikan kualifikasi pendidikan sesuai.</strong> Jurusan dan jenjang pendidikan harus cocok dengan yang diminta formasi — jangan memaksakan formasi yang tidak sesuai.</li>
<li><strong>Unggah dokumen yang benar.</strong> Periksa lagi nama berkas dan isinya sebelum mengirim; dokumen yang tertukar atau buram adalah penyebab gugur yang paling umum.</li>
<li><strong>Daftar jauh sebelum batas akhir.</strong> Server SSCASN sering padat di hari-hari terakhir pendaftaran.</li>
<li><strong>Simpan bukti pendaftaran.</strong> Simpan kartu pendaftaran dan tangkapan layar pengumuman hasil seleksi sebagai arsip.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Apakah pendaftaran CPNS berbayar?</strong> Tidak. Pendaftaran CPNS tidak dipungut biaya apa pun. Siapa pun yang meminta bayaran dengan janji meloloskan Anda adalah penipu.</p>
<p><strong>Di mana melihat formasi instansi lain?</strong> Di portal SSCASN (sscasn.bkn.go.id). Setiap instansi mengumumkan formasi, syarat, dan jadwalnya masing-masing di portal yang sama.</p>
<p><strong>Apakah lulusan baru boleh mendaftar?</strong> Boleh, selama memenuhi syarat pendidikan dan dokumen yang diminta formasi. Periksa kualifikasi tiap formasi sebelum memilih.</p>
<h2>Setelah dinyatakan lulus</h2>
<p>Peserta yang dinyatakan lulus masih harus melalui <strong>pemberkasan</strong>, yaitu pengumpulan dan pemeriksaan dokumen asli untuk penetapan Nomor Induk Pegawai (NIP). Setelah itu ada masa percobaan sebagai CPNS sebelum diangkat menjadi Pegawai Negeri Sipil (PNS) penuh. Selama masa percobaan, CPNS mengikuti orientasi dan pelatihan dasar sesuai ketentuan instansi masing-masing.</p>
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
{hero("emas-dunia.jpg", "Batangan emas UBS untuk harga emas dunia XAU USD", "Foto: Kotivalo, Wikimedia Commons (CC BY-SA 3.0)")}
<p class="updated">Data: 13 Desember 2026 (GoldPrice.com). Harga emas dunia bergerak setiap detik selama pasar buka.</p>
{ad_slot()}
<table class="data">
<tr><th>Satuan</th><th>Harga dunia (USD)</th><th>Setara rupiah*</th></tr>
<tr><td>1 troy ons (31,1035 gram)</td><td class="num">US$ 3.731</td><td class="num">sekitar Rp 68,7 juta</td></tr>
<tr><td>1 gram</td><td class="num">US$ 119,95</td><td class="num">sekitar Rp 2.210.000</td></tr>
<tr><td>1 kilogram</td><td class="num">US$ 119.954</td><td class="num">sekitar Rp 2,21 miliar</td></tr>
</table>
<p>* Setara rupiah dihitung dari harga dollar di atas dengan kurs tengah Bank Indonesia (Rp 18.423 per USD, JISDOR 11 Desember 2026). Angka rupiah adalah perkiraan — harga jual emas di Indonesia berbeda karena ada premi, ongkos cetak, dan pajak.</p>
<p>Pada Minggu pagi 13 Desember 2026 harga emas dunia berada di sekitar US$ 3.731 per troy ons, nyaris tidak berubah dari sekitar US$ 3.729 pada Sabtu pagi 12 Desember 2026; pasar dunia tutup akhir pekan (GoldPrice.com).</p>
<h2>Bedanya dengan harga emas Antam?</h2>
<p>Harga emas dunia adalah harga spot internasional untuk emas batangan murni. Harga <a href="/harga-emas.html">emas Antam di Indonesia</a> (Rp 2.533.000 per gram, 12 Desember 2026) lebih tinggi dari setara rupiah harga dunia karena sudah termasuk premi produsen, ongkos cetak, distribusi, dan pajak. Karena itu harga emas Antam tidak sama persis dengan harga dunia yang dikonversi ke rupiah.</p>
<h2>Apa itu troy ons?</h2>
<p>Harga emas dunia dinyatakan per <strong>troy ons</strong>, satuan standar dalam perdagangan emas internasional. Satu troy ons sama dengan 31,1035 gram — berbeda dengan ons biasa yang dipakai untuk menimbang barang sehari-hari (28,35 gram). Karena itu, saat mengonversi harga emas dunia ke harga per gram, harus dipakai angka 31,1035, bukan 28,35. Tabel di atas sudah menghitung konversinya untuk Anda.</p>
<h2>Apa yang menggerakkan harga emas dunia</h2>
<p>Harga emas dunia bergerak karena beberapa hal. Pertama, <strong>nilai dollar AS</strong>: emas diperdagangkan dalam dollar, jadi saat dollar melemah, emas cenderung lebih murah bagi pembeli dari negara lain dan harganya naik. Kedua, <strong>suku bunga</strong>: saat suku bunga naik, emas menjadi kurang menarik karena emas tidak memberikan bunga. Ketiga, <strong>inflasi</strong>: banyak investor membeli emas untuk melindungi nilai uangnya saat harga-harga naik. Keempat, <strong>ketegangan geopolitik</strong>: saat dunia tidak menentu, investor cenderung beralih ke emas sebagai aset yang dianggap aman. Kelima, <strong>permintaan bank sentral dan perhiasan</strong>, terutama dari negara-negara besar.</p>
<h2>Cara membaca harga spot</h2>
<p>Harga yang tercantum di halaman ini adalah harga <strong>spot</strong>, yaitu harga pasar saat itu juga untuk penyerahan segera. Harga spot berubah terus selama pasar buka — dalam satu hari bisa bergerak naik-turun berkali-kali. Harga acuan yang dipakai pasar dunia salah satunya adalah harga LBMA (London Bullion Market Association). Angka di halaman ini adalah acuan pada tanggal yang tercantum; untuk harga saat ini juga, periksa sumber harga emas dunia yang diperbarui terus-menerus.</p>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Kenapa harga emas Antam lebih mahal dari harga dunia?</strong> Karena harga Antam sudah termasuk premi produsen, ongkos cetak, biaya distribusi, dan pajak. Harga dunia adalah harga emas batangan murni di pasar internasional, sebelum semua biaya itu.</p>
<p><strong>Bisakah membeli emas dunia secara langsung?</strong> Emas dunia diperdagangkan antar lembaga keuangan dalam jumlah besar. Perorangan umumnya membeli emas melalui produk investasi yang tersedia di pasar modal atau perbankan, sesuai ketentuan yang berlaku — atau membeli emas batangan fisik seperti Antam yang harganya mengikuti harga dunia.</p>
<p><strong>Apakah harga emas dunia sama di semua negara?</strong> Harga acuannya sama, tetapi harga jual di tiap negara berbeda karena kurs mata uang, pajak, dan biaya distribusi masing-masing.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga emas dunia berubah terus selama pasar buka. Angka di halaman ini adalah acuan 13 Desember 2026 — periksa sumber resmi (GoldPrice.com atau LBMA) untuk harga terbaru sebelum bertransaksi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-emas.html">Harga emas Antam hari ini</a>
<a href="/harga-bitcoin.html">Harga Bitcoin hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-emas-dunia.html",
                 "Harga Emas Dunia Hari Ini — XAU/USD per Troy Ons & Gram (13 Des 2026)",
                 "Harga emas dunia hari ini: US$ 3.731 per troy ons, US$ 119,95 per gram (sekitar Rp 2.210.000/gram). Spot price XAU/USD, GoldPrice.com, 13 Desember 2026.",
                 "Harga emas dunia hari ini", body,
                 counterpart="en/world-gold-price.html")


def page_bitcoin_id():
    body = f"""
<p class="lead">Harga Bitcoin (BTC) dan Ethereum (ETH) hari ini dalam dollar AS dan rupiah.</p>
{hero("bitcoin.jpg", "Koin fisik Bitcoin untuk harga Bitcoin hari ini", "Foto: antanacoins, Flickr (CC BY-SA 2.0)")}
<p class="updated">Data: 13 Desember 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Harga kripto berubah setiap detik.</p>
{ad_slot()}
<table class="data">
<tr><th>Kripto</th><th>Harga (USD)</th><th>Setara rupiah*</th><th>Sebulan terakhir</th></tr>
<tr><td>Bitcoin (BTC)</td><td class="num">sekitar US$ 47.700</td><td class="num">sekitar Rp 879 juta</td><td class="num">turun ~29%</td></tr>
<tr><td>Ethereum (ETH)</td><td class="num">sekitar US$ 1.461</td><td class="num">sekitar Rp 26,9 juta</td><td class="num">turun ~24%</td></tr>
</table>
<p>* Setara rupiah dihitung dengan kurs tengah Bank Indonesia (Rp 18.423 per USD, JISDOR 11 Desember 2026). Bitcoin bergerak di kisaran US$ 46.942–48.216 sepanjang 12 Desember 2026 (Binance via Finnhub); Ethereum sekitar US$ 1.461.</p>
<p>Bitcoin diperdagangkan sekitar US$ 47.700 pada Minggu pagi 13 Desember 2026 (Binance via Finnhub). Ethereum berada di sekitar US$ 1.461, masih melemah sekitar 24% dalam sebulan terakhir.</p>
<h2>Yang perlu diketahui sebelum membeli kripto</h2>
<ul class="tight">
<li>Harga kripto sangat fluktuatif — bisa naik atau turun ribuan dollar dalam sehari.</li>
<li>Halaman ini hanya menampilkan harga pasar, <strong>bukan saran investasi</strong>.</li>
<li>Di Indonesia, kripto diperdagangkan sebagai aset di bursa berizin Bappebti — periksa legalitas platform sebelum bertransaksi.</li>
</ul>
<h2>Apa itu Bitcoin dan Ethereum?</h2>
<p><strong>Bitcoin (BTC)</strong> adalah aset kripto pertama, dibuat tahun 2009 dan berjalan di jaringan yang terdesentralisasi — tidak ada bank sentral atau perusahaan tunggal yang mengendalikannya. Pasokannya dibatasi hanya 21 juta koin, dan kelangkaan inilah yang menjadi salah satu alasan nilainya. <strong>Ethereum (ETH)</strong> adalah platform blockchain yang memungkinkan kontrak pintar (smart contract) dan aplikasi terdesentralisasi; koin ETH dipakai untuk membayar biaya transaksi di jaringan tersebut.</p>
<p>Keduanya adalah dua aset kripto terbesar berdasarkan nilai pasar. Meski sering disebut bersamaan, fungsi dan teknologinya berbeda: Bitcoin lebih dipakai sebagai penyimpan nilai, sementara Ethereum lebih dipakai sebagai platform aplikasi.</p>
<h2>Kenapa harga kripto sangat fluktuatif</h2>
<p>Harga kripto bisa bergerak ribuan dollar dalam sehari karena beberapa hal. Pertama, pasar kripto buka 24 jam setiap hari, sehingga berita apa pun langsung tercermin ke harga tanpa jeda. Kedua, likuiditasnya lebih kecil dibanding pasar saham atau emas, sehingga transaksi besar lebih mudah menggerakkan harga. Ketiga, sentimen dan berita — pernyataan pejabat, kabar regulasi, atau isu keamanan — bisa memicu jual-beli besar dalam hitungan jam. Keempat, likuidasi posisi ber-leverage: saat harga bergerak tajam, banyak posisi pinjaman yang terpaksa ditutup sekaligus dan memperbesar gerakan harga.</p>
<h2>Cara membeli kripto dengan aman di Indonesia</h2>
<ul class="tight">
<li><strong>Pilih bursa berizin Bappebti.</strong> Periksa daftar pedagang aset kripto yang terdaftar resmi sebelum membuat akun.</li>
<li><strong>Aktifkan verifikasi dua langkah (2FA).</strong> Jangan hanya mengandalkan kata sandi untuk melindungi akun Anda.</li>
<li><strong>Jangan simpan semua aset di bursa.</strong> Untuk jumlah besar, pindahkan ke dompet pribadi yang kuncinya hanya Anda yang pegang.</li>
<li><strong>Waspada penipuan.</strong> Tidak ada pihak yang bisa menjamin keuntungan atau menggandakan aset Anda. Tawaran seperti itu hampir pasti penipuan.</li>
<li><strong>Mulai dari jumlah kecil.</strong> Pelajari dulu cara kerja bursa dan fluktuasi harga sebelum memakai dana besar — dan jangan memakai dana kebutuhan sehari-hari.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Apakah kripto legal di Indonesia?</strong> Ya, sebagai aset yang diperdagangkan di bursa berizin Bappebti. Kripto bukan alat pembayaran yang sah di Indonesia — rupiah tetap satu-satunya alat pembayaran resmi.</p>
<p><strong>Apakah halaman ini saran investasi?</strong> Bukan. Halaman ini hanya menampilkan harga pasar. Keputusan membeli atau menjual adalah tanggung jawab Anda sepenuhnya.</p>
<p><strong>Kenapa harga Bitcoin bisa jatuh belasan persen dalam sehari?</strong> Karena pasar kripto sangat sensitif terhadap berita dan likuidasi posisi ber-leverage. Penurunan tajam seperti yang terjadi pada 3 Desember 2026 adalah hal yang pernah terjadi berkali-kali dalam sejarah Bitcoin.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga di halaman ini adalah acuan 13 Desember 2026, bukan harga real-time. Periksa harga terbaru di CoinGecko atau CoinMarketCap sebelum bertransaksi.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-emas-dunia.html">Harga emas dunia hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-bitcoin.html",
                 "Harga Bitcoin Hari Ini — BTC & ETH dalam USD dan Rupiah (13 Des 2026)",
                 "Harga Bitcoin hari ini: sekitar US$ 47.700 (Rp 879 juta), Ethereum sekitar US$ 1.461 (Rp 26,9 juta). CoinGecko / CoinMarketCap, 13 Desember 2026.",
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
{hero("kurs-dunia.jpg", "Uang kertas berbagai mata uang dunia", "Foto: Images_of_Money, Flickr (CC BY 2.0)")}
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
<h2>Apa itu kurs acuan Bank Indonesia</h2>
<p>Bank Indonesia menerbitkan kurs acuan setiap hari kerja. Untuk dollar AS, kurs acuan itu disebut JISDOR (Jakarta Interbank Spot Dollar Rate), sedangkan untuk mata uang lain diterbitkan kurs acuan non-USD/IDR. Kurs acuan dihitung dari transaksi pasar valuta asing dan dipakai sebagai patokan bersama — oleh bank, perusahaan, dan pemerintah. Kurs acuan berbeda dengan kurs transaksi: kurs transaksi adalah kurs yang dipakai bank untuk jual-beli dengan nasabahnya, dan biasanya sedikit berbeda dari kurs acuan.</p>
<h2>Kurs tengah, kurs jual, kurs beli</h2>
<p><strong>Kurs tengah</strong> adalah angka patokan di tengah-tengah kurs jual dan kurs beli. <strong>Kurs jual</strong> adalah harga saat bank atau money changer menjual mata uang asing kepada Anda, sedangkan <strong>kurs beli</strong> adalah harga saat mereka membeli mata uang asing dari Anda. Selisih keduanya disebut spread. Karena itu, menukar uang bolak-balik dalam waktu singkat hampir selalu merugikan — Anda membeli di kurs jual yang tinggi dan menjual kembali di kurs beli yang rendah.</p>
<h2>Mata uang untuk apa saja</h2>
<ul class="tight">
<li><strong>USD (dollar AS)</strong> — mata uang perdagangan dunia dan cadangan devisa. Dipakai hampir di semua transaksi internasional.</li>
<li><strong>EUR (euro)</strong> — mata uang 20 negara Uni Eropa. Dipakai untuk perjalanan dan bisnis ke Eropa.</li>
<li><strong>GBP (poundsterling)</strong> — mata uang Inggris. Salah satu mata uang dengan nilai tertinggi terhadap rupiah.</li>
<li><strong>JPY (yen)</strong> — mata uang Jepang. Karena nilainya kecil per 1 yen, kurs yen sering dinyatakan per 100 yen.</li>
<li><strong>SGD (dollar Singapura)</strong> — mata uang Singapura, tujuan wisata dan bisnis yang paling dekat dari Indonesia.</li>
<li><strong>AUD (dollar Australia)</strong> — mata uang Australia, tujuan populer untuk studi dan wisata.</li>
<li><strong>CNY (yuan)</strong> — mata uang Tiongkok, mitra dagang terbesar Indonesia.</li>
</ul>
<h2>Tips untuk wisatawan</h2>
<ul class="tight">
<li><strong>Tukar secukupnya sebelum berangkat.</strong> Siapkan uang tunai untuk kebutuhan awal, sisanya bisa ditarik di ATM tujuan.</li>
<li><strong>Bandingkan kurs.</strong> Kurs di money changer berizin umumnya lebih baik daripada di bandara.</li>
<li><strong>Kartu debit dan kredit.</strong> Untuk transaksi besar, kartu sering memberi kurs yang lebih baik daripada uang tunai — tetapi periksa biaya transaksinya.</li>
<li><strong>Simpan bukti penukaran.</strong> Berguna bila Anda perlu menukar kembali sisa uang asing sepulang perjalanan.</li>
</ul>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Di mana cek kurs terbaru?</strong> Di situs resmi Bank Indonesia untuk kurs acuan, atau di bank dan money changer untuk kurs transaksi hari ini.</p>
<p><strong>Kenapa kurs yen dinyatakan per 1 yen di tabel ini?</strong> Karena Bank Indonesia menetapkan kurs yen per 100 yen. Tabel ini sudah membaginya menjadi per 1 yen agar mudah dipakai di kalkulator.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> angka di halaman ini adalah kurs acuan 1 Desember 2026. Untuk transaksi, gunakan kurs bank atau money changer Anda, dan periksa <a href="https://www.bi.go.id/id/statistik/informasi-kurs/transaksi-bi/Default.aspx" target="_blank" rel="noopener">kurs resmi Bank Indonesia</a> untuk data terbaru.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/kurs-dollar.html">Kurs dollar hari ini + kalkulator</a>
<a href="/harga-emas-dunia.html">Harga emas dunia hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "kurs-mata-uang-dunia.html",
                 "Kurs Mata Uang Dunia Hari Ini — USD, EUR, GBP, JPY, SGD ke Rupiah (Des 2026)",
                 "Kurs mata uang dunia ke rupiah hari ini (Bank Indonesia, 1 Des 2026): USD Rp 18.392, EUR Rp 20.068, GBP Rp 24.042, JPY Rp 115, SGD Rp 14.260, AUD Rp 12.224, CNY Rp 2.764. Plus kalkulator.",
                 "Kurs mata uang dunia hari ini", body,
                 counterpart="en/world-currency-rates.html")


def page_minyak_dunia_id():
    body = f"""
<p class="lead">Harga minyak mentah dunia (Brent) hari ini per barel — dalam dollar AS dan rupiah.</p>
{hero("minyak-brent.jpg", "Pompa minyak (pumpjack) di ladang minyak", "Foto: Tony Webster, Flickr (CC BY 2.0)")}
<p class="updated">Data: 13 Desember 2026 (Reuters; OilPriceAPI). Harga minyak berubah setiap hari perdagangan.</p>
{ad_slot()}
<table class="data">
<tr><th>Minyak mentah</th><th>Harga per barel</th><th>Setara rupiah*</th></tr>
<tr><td>Brent (ICE, patokan dunia)</td><td class="num">US$ 84,77</td><td class="num">sekitar Rp 1,56 juta</td></tr>
</table>
<p>* Setara rupiah dihitung dengan kurs tengah Bank Indonesia (Rp 18.423 per USD, JISDOR 11 Desember 2026). Satu barel minyak = 159 liter, jadi harga di atas setara sekitar Rp 9.820 per liter minyak mentah.</p>
<p>Minyak Brent turun sekitar 6,0% pada 11 Desember 2026 menjadi US$ 84,77 per barel, terendah sejak Agustus, karena harapan meredanya perang Iran mengurangi premi risiko harga minyak (Reuters, 11 Desember 2026).</p>
<h2>Kenapa harga minyak dunia penting untuk Indonesia?</h2>
<p>Harga minyak mentah dunia adalah salah satu penentu <a href="/harga-bbm.html">harga BBM di Indonesia</a>. Saat harga Brent naik dan rupiah melemah, biaya impor BBM ikut naik — dan sebaliknya. Brent adalah patokan harga untuk sekitar dua pertiga minyak mentah yang diperdagangkan di dunia.</p>
<h2>Brent vs WTI: dua patokan minyak dunia</h2>
<p>Harga minyak dunia memiliki dua patokan utama. <strong>Brent</strong> adalah minyak mentah dari Laut Utara (antara Inggris dan Norwegia) dan menjadi patokan harga untuk sebagian besar minyak yang diperdagangkan secara internasional, termasuk minyak yang dibeli Indonesia. <strong>WTI (West Texas Intermediate)</strong> adalah patokan minyak Amerika Serikat, yang harganya lebih mencerminkan pasar dalam negeri AS. Harga Brent dan WTI biasanya berdekatan, tetapi bisa berbeda beberapa dollar bila pasokan atau permintaan di salah satu kawasan berubah.</p>
<h2>Apa yang menggerakkan harga minyak</h2>
<p>Harga minyak bergerak karena keseimbangan pasokan dan permintaan. Yang paling berpengaruh: keputusan <strong>OPEC+</strong> (kelompok negara pengekspor minyak) tentang membatasi atau menambah produksi; <strong>stok minyak Amerika Serikat</strong> — bila stok naik, harga cenderung turun; <strong>produksi</strong> dari negara-negara besar; <strong>ketegangan geopolitik</strong> di kawasan penghasil minyak, seperti Teluk Persia; serta <strong>permintaan global</strong>, misalnya saat musim dingin kebutuhan bahan bakar pemanas meningkat atau saat ekonomi dunia melambat.</p>
<h2>Dari minyak mentah ke BBM</h2>
<p>Minyak mentah bukan BBM yang langsung dipakai kendaraan. Minyak mentah diolah di kilang menjadi bensin, solar, dan produk lainnya. Karena itu harga BBM di SPBU tidak hanya mengikuti harga minyak mentah — ada tambahan biaya pengolahan, distribusi, pajak, dan, untuk BBM bersubsidi, kebijakan pemerintah. Inilah sebabnya harga BBM tidak selalu bergerak secepat harga minyak dunia.</p>
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>1 barel minyak berapa liter?</strong> Satu barel minyak sama dengan 159 liter. Harga Brent per barel di atas, bila dibagi 159, setara dengan harga minyak mentah per liternya.</p>
<p><strong>Kenapa harga minyak naik-turun setiap hari?</strong> Karena minyak diperdagangkan di pasar berjangka yang buka setiap hari perdagangan. Kabar tentang stok, produksi, atau ketegangan geopolitik langsung tercermin ke harga pada hari yang sama.</p>
<p><strong>Apakah harga minyak dunia memengaruhi harga BBM bersubsidi?</strong> Secara tidak langsung, ya. Bila harga minyak dunia naik tinggi, biaya impor BBM naik dan beban subsidi pemerintah ikut membesar — itulah sebabnya harga minyak dunia selalu diawasi pemerintah.</p>
<p><strong>Apa itu OPEC+?</strong> OPEC+ adalah kelompok negara pengekspor minyak (OPEC) ditambah beberapa negara produsen besar di luar OPEC. Kelompok ini berkoordinasi menentukan jumlah produksi minyak dunia — bila produksinya dibatasi, harga cenderung naik; bila produksi ditambah, harga cenderung turun. Karena itu setiap keputusan OPEC+ selalu diikuti pasar minyak dunia.</p>
{ad_slot(box=True)}
<div class="note"><strong>Catatan:</strong> harga di halaman ini adalah acuan 13 Desember 2026, bukan harga real-time. Periksa sumber resmi (OilPriceAPI atau Reuters) untuk harga terbaru.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/harga-bbm.html">Harga BBM hari ini</a>
<a href="/kurs-dollar.html">Kurs dollar hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "harga-minyak-dunia.html",
                 "Harga Minyak Dunia Hari Ini — Brent per Barel dalam USD & Rupiah (13 Des 2026)",
                 "Harga minyak dunia hari ini: Brent US$ 84,77 per barel (sekitar Rp 1,56 juta). OilPriceAPI & Reuters, 13 Desember 2026.",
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
                 "Tentang Info Harian", body,
                 counterpart="en/about.html")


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
                 "Kontak kami", body,
                 counterpart="en/contact.html")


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
                 "Kebijakan privasi", body,
                 counterpart="en/privacy-policy.html")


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
{hero("masjid-istiqlal.jpg", "Masjid Istiqlal, Jakarta", "Foto: Prayudi Hartono, Flickr (CC BY 2.0)")}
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
                 "Jadwal Sholat Hari Ini Desember 2026 — Jakarta, Surabaya, Bandung & 3 Kota",
                 "Jadwal sholat Desember 2026 di 6 kota besar (Jakarta, Surabaya, Bandung, Medan, Makassar, Bandar Lampung): Subuh, Dzuhur, Ashar, Maghrib, Isya. Metode Kemenag, 1–31 Desember 2026.",
                 "Jadwal sholat Desember 2026", body,
                 counterpart="en/prayer-times.html")


def _bola_karakter(jenis):
    """Ilustrasi SVG karakter pemain bola generik buatan sendiri (tanpa foto
    pemain asli / logo klub), warna neon menyatu tema futuristik situs."""
    if jenis == "penendang":
        label = "Ilustrasi karakter pemain bola generik menendang bola"
        isi = """
<defs><linearGradient id="bk1" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#06b6d4"/><stop offset="1" stop-color="#7c3aed"/></linearGradient></defs>
<circle cx="150" cy="42" r="17" fill="#fbbf24"/>
<path d="M150 60 L138 112 L112 150" fill="none" stroke="url(#bk1)" stroke-width="17" stroke-linecap="round"/>
<path d="M138 112 L188 128 L232 112" fill="none" stroke="#2563eb" stroke-width="15" stroke-linecap="round"/>
<path d="M146 74 L104 96" fill="none" stroke="#06b6d4" stroke-width="12" stroke-linecap="round"/>
<path d="M146 74 L190 58" fill="none" stroke="#7c3aed" stroke-width="12" stroke-linecap="round"/>
<path d="M128 66 L166 62 L160 104 L132 108 Z" fill="url(#bk1)" opacity="0.9"/>
<circle cx="262" cy="104" r="24" fill="#f8fafc" stroke="#0b1530" stroke-width="3"/>
<path d="M262 88 l10 8 -4 12 h-12 l-4 -12 Z" fill="#0b1530"/>
<path d="M20 168 H300" stroke="#06b6d4" stroke-width="3" stroke-linecap="round" opacity="0.6"/>
<path d="M236 84 q22 -14 44 -8 M232 126 q24 8 46 0" fill="none" stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/>"""
    elif jenis == "kiper":
        label = "Ilustrasi karakter kiper generik melompat menangkap bola"
        isi = """
<defs><linearGradient id="bk2" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#f59e0b"/><stop offset="1" stop-color="#ec4899"/></linearGradient></defs>
<path d="M28 24 V168 M28 24 H292" fill="none" stroke="#e5e7eb" stroke-width="5" stroke-linecap="round" opacity="0.8"/>
<circle cx="196" cy="58" r="16" fill="#fbbf24"/>
<path d="M184 70 L140 104 L104 142" fill="none" stroke="url(#bk2)" stroke-width="16" stroke-linecap="round"/>
<path d="M140 104 L168 148" fill="none" stroke="#ec4899" stroke-width="14" stroke-linecap="round"/>
<path d="M188 66 L232 44" fill="none" stroke="#f59e0b" stroke-width="12" stroke-linecap="round"/>
<path d="M184 76 L226 78" fill="none" stroke="#ec4899" stroke-width="12" stroke-linecap="round"/>
<circle cx="254" cy="38" r="21" fill="#f8fafc" stroke="#0b1530" stroke-width="3"/>
<path d="M254 24 l9 7 -3 11 h-12 l-3 -11 Z" fill="#0b1530"/>
<path d="M20 168 H300" stroke="#ec4899" stroke-width="3" stroke-linecap="round" opacity="0.6"/>"""
    else:  # selebrasi
        label = "Ilustrasi karakter pemain bola generik selebrasi mengangkat tangan"
        isi = """
<defs><linearGradient id="bk3" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#06b6d4"/></linearGradient></defs>
<circle cx="160" cy="52" r="17" fill="#fbbf24"/>
<path d="M160 70 V118" fill="none" stroke="url(#bk3)" stroke-width="17" stroke-linecap="round"/>
<path d="M160 118 L132 162 M160 118 L190 162" fill="none" stroke="#06b6d4" stroke-width="14" stroke-linecap="round"/>
<path d="M160 80 L116 40 M160 80 L204 40" fill="none" stroke="#22c55e" stroke-width="12" stroke-linecap="round"/>
<circle cx="112" cy="36" r="8" fill="#fbbf24"/><circle cx="208" cy="36" r="8" fill="#fbbf24"/>
<circle cx="238" cy="146" r="20" fill="#f8fafc" stroke="#0b1530" stroke-width="3"/>
<path d="M238 133 l8 6 -3 10 h-10 l-3 -10 Z" fill="#0b1530"/>
<path d="M66 34 l4 10 10 1 -8 7 2 10 -8 -5 -8 5 2 -10 -8 -7 10 -1 Z" fill="#f59e0b"/>
<path d="M252 52 l3 8 8 1 -6 5 2 8 -7 -4 -7 4 2 -8 -6 -5 8 -1 Z" fill="#f59e0b"/>
<path d="M20 168 H300" stroke="#22c55e" stroke-width="3" stroke-linecap="round" opacity="0.6"/>"""
    return ('<figure class="hero" style="text-align:center">'
            f'<svg viewBox="0 0 320 180" width="100%" height="auto" role="img" '
            f'aria-label="{label}" style="max-width:520px;display:block;margin:0 auto">'
            f'<title>{label}</title>{isi}</svg>'
            '<figcaption>Ilustrasi karakter pemain bola generik — Info Harian.</figcaption></figure>')


def page_jadwal_bola_id():
    body = f"""
<p class="lead">Jadwal bola hari ini, Minggu 13 Desember 2026, sampai Senin 14 Desember 2026 dini hari WIB: BRI Super League (Liga Indonesia), Premier League Inggris, LaLiga Spanyol, Serie A Italia, Bundesliga Jerman, dan Ligue 1 Prancis — lengkap dengan jam kick-off WIB dan siaran TV resmi.</p>
{hero("bola-tendang.jpg", "Pemain bola menendang bola di lapangan hijau untuk jadwal bola hari ini", "Foto: Omar Ramadan, Pexels (lisensi Pexels)")}
<p class="updated">Terakhir diperbarui: 13 Desember 2026. Semua jam dalam WIB. Jadwal dan siaran dapat berubah — periksa pengumuman resmi liga dan stasiun TV.</p>
{ad_slot()}
<h2>BRI Super League (Liga Indonesia) — Minggu, 13 Desember 2026</h2>
<table class="data">
<tr><th>Jam (WIB)</th><th>Pertandingan</th><th>Siaran TV / Streaming</th></tr>
<tr><td class="num">15.30</td><td>Java United vs PSM Makassar</td><td>Vidio; laga pilihan Indosiar</td></tr>
<tr><td class="num">19.00</td><td>Borneo FC vs Persebaya Surabaya</td><td>Vidio; laga pilihan Indosiar</td></tr>
<tr><td class="num">19.00</td><td>Garudayaksa FC vs Dewa United</td><td>Vidio; laga pilihan Indosiar</td></tr>
</table>
{hero("bola-kiper.jpg", "Kiper menangkap bola dalam pertandingan jadwal bola hari ini", "Foto: Franco Monsalvo, Pexels (lisensi Pexels)")}
<h2>Premier League Inggris — Minggu malam s.d. Senin dini hari</h2>
<table class="data">
<tr><th>Jam (WIB)</th><th>Pertandingan</th><th>Siaran TV / Streaming</th></tr>
<tr><td class="num">21.00</td><td>Arsenal vs Bournemouth</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">21.00</td><td>Brighton vs Everton</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">21.00</td><td>Sunderland vs Nottingham Forest</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">23.30</td><td>Coventry City vs Aston Villa</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">02.00</td><td>Crystal Palace vs Manchester United</td><td>Periksa panduan TV resmi</td></tr>
</table>
<p>Pertandingan pukul 02.00 WIB berlangsung pada Senin, 14 Desember 2026 dini hari.</p>
<h2>LaLiga Spanyol — Minggu malam s.d. Senin dini hari</h2>
<table class="data">
<tr><th>Jam (WIB)</th><th>Pertandingan</th><th>Siaran TV / Streaming</th></tr>
<tr><td class="num">20.00</td><td>Atlético Madrid vs Valencia</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">22.15</td><td>Deportivo La Coruña vs Athletic Club</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">00.30</td><td>Real Sociedad vs Getafe</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">03.00</td><td>Real Madrid vs Osasuna</td><td>Periksa panduan TV resmi</td></tr>
</table>
<h2>Serie A Italia — Minggu sore s.d. Senin dini hari</h2>
<table class="data">
<tr><th>Jam (WIB)</th><th>Pertandingan</th><th>Siaran TV / Streaming</th></tr>
<tr><td class="num">18.30</td><td>Lazio vs AS Roma</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">21.00</td><td>Inter Milan vs Torino</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">00.00</td><td>Parma vs Fiorentina</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">02.45</td><td>Napoli vs AC Milan</td><td>Periksa panduan TV resmi</td></tr>
</table>
<h2>Bundesliga Jerman — Minggu malam s.d. Senin dini hari</h2>
<table class="data">
<tr><th>Jam (WIB)</th><th>Pertandingan</th><th>Siaran TV / Streaming</th></tr>
<tr><td class="num">21.30</td><td>Mainz 05 vs Freiburg</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">23.30</td><td>Hoffenheim vs Bayern München</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">01.30</td><td>Werder Bremen vs Bayer Leverkusen</td><td>Periksa panduan TV resmi</td></tr>
</table>
<h2>Ligue 1 Prancis — Minggu malam s.d. Senin dini hari</h2>
<table class="data">
<tr><th>Jam (WIB)</th><th>Pertandingan</th><th>Siaran TV / Streaming</th></tr>
<tr><td class="num">21.00</td><td>Lorient vs Lille</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">23.15</td><td>Rennes vs Monaco</td><td>Periksa panduan TV resmi</td></tr>
<tr><td class="num">02.45</td><td>Lyon vs Marseille</td><td>Periksa panduan TV resmi</td></tr>
</table>
<p>Pertandingan pukul 02.45 WIB berlangsung pada Senin, 14 Desember 2026 dini hari.</p>
{ad_slot(box=True)}
<h2>Cara nonton resmi</h2>
<ul class="tight">
<li><strong>BRI Super League:</strong> streaming resmi di Vidio, dengan laga pilihan disiarkan Indosiar. Periksa panduan acara Indosiar dan aplikasi Vidio untuk pembagian siarannya.</li>
<li><strong>Premier League:</strong> pertandingan pilihan disiarkan SCTV dan streaming resmi di Vidio; pertandingan lain mengikuti pemegang hak siar resmi Premier League di Indonesia.</li>
<li><strong>Liga Eropa lainnya:</strong> LaLiga, Serie A, Bundesliga, dan Ligue 1 disiarkan pemegang hak siar resmi masing-masing liga di Indonesia melalui TV berbayar dan aplikasi streaming resmi mereka.</li>
<li>Gunakan hanya siaran TV dan layanan streaming resmi pemegang hak siar. Situs streaming ilegal berisiko malware, iklan berbahaya, dan melanggar hak cipta.</li>
</ul>
{hero("bola-selebrasi.jpg", "Pemain bola merayakan gol pada jadwal bola hari ini", "Foto: Franco Monsalvo, Pexels (lisensi Pexels)")}
<h2>Pertanyaan yang sering ditanyakan</h2>
<p><strong>Borneo FC vs Persebaya jam berapa?</strong> Borneo FC vs Persebaya Surabaya kick-off pukul 19.00 WIB pada Minggu, 13 Desember 2026, streaming resmi di Vidio dan laga pilihan di Indosiar.</p>
<p><strong>Lazio vs AS Roma jam berapa?</strong> Derbi Lazio vs AS Roma kick-off pukul 18.30 WIB pada Minggu, 13 Desember 2026.</p>
<p><strong>Nonton jadwal bola hari ini di mana?</strong> Di siaran TV dan streaming resmi pemegang hak siar: Indosiar/Vidio untuk BRI Super League, SCTV/Vidio untuk pertandingan Premier League pilihan, dan TV berbayar atau aplikasi resmi pemegang hak siar untuk liga Eropa lainnya.</p>
<p><strong>Apakah jadwal ini bisa berubah?</strong> Bisa. Jam kick-off dan pilihan siaran dapat berubah mengikuti keputusan liga, cuaca, dan stasiun TV. Periksa pengumuman resmi menjelang pertandingan.</p>
<div class="note"><strong>Catatan:</strong> jadwal di halaman ini untuk Minggu, 13 Desember 2026 sampai Senin, 14 Desember 2026 dini hari WIB dan dapat berubah. Selalu periksa sumber resmi liga dan stasiun TV sebelum menonton.</div>
<div class="related"><strong>Lihat juga:</strong>
<a href="/jadwal-sholat.html">Jadwal sholat Desember 2026</a>
<a href="/libur-sekolah.html">Jadwal libur sekolah</a>
<a href="/harga-emas.html">Harga emas hari ini</a>
<a href="/index.html">Beranda</a></div>
"""
    return render("id", "jadwal-bola.html",
                 "Jadwal Bola Hari Ini — Minggu, 13 Desember 2026 | Info Harian",
                 "Jadwal bola hari ini Minggu 13 Desember 2026: BRI Super League Liga Indonesia, Premier League, LaLiga, Serie A, Bundesliga, Ligue 1 — jam kick-off WIB dan siaran TV resmi.",
                 "Jadwal bola hari ini", body)


PAGES_ID = [
    page_index_id, page_emas_id, page_emas_dunia_id, page_bitcoin_id,
    page_bbm_id, page_minyak_dunia_id, page_kurs_id, page_kurs_dunia_id,
    page_libur_id, page_bsu_id, page_cpns_id,
    page_jadwal_sholat_id, page_jadwal_bola_id,
    page_tentang_id, page_kontak_id, page_privasi_id,
]

# =====================================================================
# KONTEN BAHASA INGGRIS
# (Hanya untuk halaman yang dicari pengunjung luar negeri.
#  Semua angka diturunkan dari data 1 Des 2026 yang sama.)
# =====================================================================

GRAMS_PER_TROY_OZ = 31.1035
RATE_LO, RATE_HI = 18407, 18423  # Rp per USD, 13 Des 2026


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
{hero("jakarta-skyline.jpg", "Jakarta skyline at dusk", "Foto: Yohanes Budiyanto, Wikimedia Commons (CC BY 2.0)")}
<p class="updated">Last updated: 13 December 2026. Prices and schedules can change — always check official sources.</p>
{ad_slot()}
<h2>Today at a glance</h2>
<div class="cards">
<a class="card" href="/en/gold-price.html"><span class="label">Gold Price · 13 Dec 2026</span><span class="value">Antam Rp 2,533,000</span><span class="desc">per gram (Pegadaian, 12 Dec data). About US$137.49–137.61 per gram.</span></a>
<a class="card" href="/en/usd-to-idr.html"><span class="label">Exchange Rate · 13 Dec 2026</span><span class="value">Rp 18,407–18,423</span><span class="desc">per 1 US dollar. The rate moves every day.</span></a>
<a class="card" href="/en/fuel-prices.html"><span class="label">Fuel Prices · 1 Dec 2026</span><span class="value">Pertalite Rp 10,000</span><span class="desc">per litre. Pertamax Rp 15,950, BP 92 Rp 16,130.</span></a>
<a class="card" href="/en/indonesia-holidays.html"><span class="label">Holidays</span><span class="value">Christmas 25 Dec 2026</span><span class="desc">Public holiday. School holidays start around 9 Dec 2026.</span></a>
<a class="card" href="/en/world-gold-price.html"><span class="label">World Gold · 13 Dec 2026</span><span class="value">$3,731 / oz</span><span class="desc">Spot XAU/USD. Per gram $119.95, about Rp 2,210,000.</span></a>
<a class="card" href="/en/bitcoin-price.html"><span class="label">Bitcoin · 13 Dec 2026</span><span class="value">about $47,700</span><span class="desc">About Rp 879 million. Ethereum about $1,461.</span></a>
<a class="card" href="/en/world-currency-rates.html"><span class="label">World Rates · 1 Dec 2026</span><span class="value">EUR Rp 20,068</span><span class="desc">Bank Indonesia rates: GBP Rp 24,042, SGD Rp 14,260, JPY Rp 115.</span></a>
<a class="card" href="/en/prayer-times.html"><span class="label">Prayer Times · Dec 2026</span><span class="value">Fajr 04:04 WIB</span><span class="desc">6 major cities, Kemenag method. Today's row is highlighted.</span></a>
<a class="card" href="/en/brent-oil-price.html"><span class="label">Brent Oil · 13 Dec 2026</span><span class="value">$84.77 / barrel</span><span class="desc">About Rp 1.56 million per barrel. Down ~6.0% on 11 Dec.</span></a>
</div>
<h2>Christmas &amp; New Year travel 2026/2027</h2>
<p>The Indonesian government is offering transport discounts for the Christmas and New Year holidays (Nataru) 2026/2027, including airline tickets free of VAT up to 100%. Christmas Day (25 December 2026) is a public holiday, with a collective leave day on Thursday, 24 December 2026 — a long weekend from 24 to 27 December 2026. <a href="/en/indonesia-holidays.html">See the full holiday list →</a></p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> daily price figures on this site were updated 13 December 2026 from official sources and may change. Gold prices and exchange rates move daily; school holiday dates vary by province — check local announcements.</div>
<p>Looking for more topics in Indonesian? Visit the <a href="/index.html">Bahasa Indonesia version</a> (daily prices, BSU aid, CPNS 2026).</p>
"""
    return render("en", "en/index.html",
                 "Daily Info Indonesia — Gold Price, USD to IDR, Fuel Prices & Holidays",
                 "Daily practical information about Indonesia in English: gold price today, USD to IDR exchange rate, fuel prices, and public & school holidays 2026/2027.",
                 "Daily info about Indonesia", body)


def page_gold_en():
    rows = []
    for name, idr in [("Antam", 2533000), ("UBS", 2389000), ("Galeri 24", 2366000)]:
        g_lo, g_hi, oz_lo, oz_hi = usd_range(idr)
        rows.append(
            f"<tr><td>{name}</td><td class=\"num\">Rp {idr:,}</td>"
            f"<td class=\"num\">{fmt_usd(g_lo)}–{fmt_usd(g_hi)}</td>"
            f"<td class=\"num\">{fmt_usd(oz_lo)}–{fmt_usd(oz_hi)}</td></tr>")
    body = f"""
<p class="lead">Gold price in Indonesia today — Pegadaian data, 12 December 2026.</p>
{hero("emas-batangan.jpg", "Gold bars", "Foto: Andrzej Barabasz, Wikimedia Commons (CC BY-SA 4.0)")}
<p class="updated">Data: 12 December 2026 (Pegadaian). Gold prices change every day.</p>
{ad_slot()}
<table class="data">
<tr><th>Gold</th><th>IDR / gram</th><th>USD / gram*</th><th>USD / troy oz*</th></tr>
{''.join(rows)}
</table>
<p>* US dollar figures are converted from the rupiah price above using the 13 December 2026 exchange rate of Rp 18,407–18,423 per USD and 1 troy ounce = 31.1035 grams. They are approximate — the rupiah price is the authoritative figure.</p>
<p>The prices above are selling prices per gram on 12 December 2026 according to Pegadaian. Buyback prices (selling your gold back) are usually different — check directly with Pegadaian or an official gold shop before buying or selling.</p>
<h2>What moves the gold price</h2>
<p>The gold price follows the international gold price, the rupiah–US dollar exchange rate, and global economic conditions. That is why the price in rupiah can rise or fall daily even when the world gold price is relatively stable.</p>
<h2>How to read the gold price</h2>
<p>The price on this page is the <strong>selling price per gram</strong> — what you pay when buying a gold bar. Three figures matter when trading. First, the selling price, what the shop charges you. Second, the <strong>buyback price</strong>, what the same shop pays when you sell your gold back to them; the buyback price is almost always lower than the selling price, and the difference is the shop's margin. Third, the world gold price, the international benchmark that underpins gold prices in every country, including Indonesia.</p>
<p>Gold bars sold by Antam, UBS, and Galeri 24 are certified bars of high purity. Each bar comes with a certificate stating its weight and purity — keep the certificate together with the purchase receipt, because both are needed when you sell the gold back.</p>
<h2>Tips for buying gold bars</h2>
<ul class="tight">
<li><strong>Buy from official sellers.</strong> Pegadaian, official Antam outlets, and trusted gold shops are safe choices. Avoid sellers of unclear origin.</li>
<li><strong>Watch the buy-sell spread.</strong> The smaller the gap between selling and buyback prices, the sooner you can profit when you sell. Compare the spread in several places before buying.</li>
<li><strong>Buy gradually.</strong> Buying a little every month averages out your purchase price, so you do not buy everything when the price is high.</li>
<li><strong>Keep the certificate and receipt.</strong> Without a certificate, the resale price of your gold can be much lower.</li>
<li><strong>Store it safely.</strong> Use a home safe or a bank safe deposit box for large amounts.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>When is the best time to buy gold?</strong> Nobody can say for sure when the price is at its lowest. The most sensible approach is to buy gradually and hold gold for the long term, not to trade it within days.</p>
<p><strong>Is the Pegadaian price the same as the Antam price?</strong> Not necessarily. Pegadaian sells gold from several producers, and each producer sets its own selling price above the world benchmark. Compare prices before buying.</p>
<p><strong>Where can I sell my gold back?</strong> At Pegadaian, official producer outlets, or the gold shop where you bought it. Check the buyback price of the day first, because it varies between places.</p>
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
                 "Gold price today in Indonesia: Antam Rp 2,533,000 per gram (about US$137.49–137.61/g, US$4,276–4,280 per troy oz), UBS and Galeri 24 included. Pegadaian, 12 Dec 2026.",
                 "Gold price today in Indonesia", body,
                 counterpart="harga-emas.html")


def page_usd_en():
    body = f"""
<p class="lead">US dollar to Indonesian rupiah exchange rate today.</p>
{hero("dollar.jpg", "US dollar banknote", "Foto: Rawpixel (CC0)")}
<p class="updated">Data: 13 December 2026. Exchange rates move every day.</p>
{ad_slot()}
<div class="converter">
<p><strong>USD to IDR today: around Rp 18,407 – Rp 18,423 per 1 US dollar.</strong></p>
<label for="usd">Amount (USD)</label>
<input id="usd" type="number" value="100" min="0" oninput="hitungKurs()">
<label for="rate">Reference rate (Rp per USD) — you can change it</label>
<input id="rate" type="number" value="18423" min="0" oninput="hitungKurs()">
<p class="result" id="hasil">Rp 1,840,000</p>
<p style="font-size:14px;color:#6b7280;">This calculator uses the 13 December 2026 reference figure and is not a live rate. For transactions, use your bank or money changer rate.</p>
</div>
{CONVERTER_JS}
<p>The rupiah traded around Rp 18,407–18,423 per US dollar heading into 13 December 2026, with the latest Bank Indonesia JISDOR reference rate at Rp 18,423 per USD (11 December 2026). The rate changes daily with market conditions and Bank Indonesia policy.</p>
<h2>Check the official rate</h2>
<p>For the official reference rate, check Bank Indonesia. Banks and money changers use separate buying and selling rates that differ from the mid rate.</p>
<h2>Mid rate, buying rate, and selling rate</h2>
<p>Three kinds of rates are often confused. The <strong>mid rate</strong> is the reference rate published by Bank Indonesia (for the US dollar it is called JISDOR) — it is a benchmark, not a buy-sell price. The <strong>selling rate</strong> is the price at which a bank or money changer sells dollars to you, while the <strong>buying rate</strong> is the price at which they buy dollars from you. The selling rate is always higher than the buying rate, and the gap between them is called the spread — that is how banks and money changers make their money.</p>
<p>So do not be surprised if the rate you get at a bank differs from Bank Indonesia's reference rate. The reference rate is only a benchmark; your transaction follows the buying or selling rate at the counter.</p>
<h2>What moves the rupiah</h2>
<p>The rupiah's value against the dollar moves for many reasons. The most important are US and Bank Indonesia interest rates, the prices of Indonesia's export commodities such as coal and palm oil, foreign capital flowing in or out, global economic conditions, and foreign-exchange reserves. When the dollar strengthens in world markets, the rupiah generally weakens — and vice versa.</p>
<p>Market sentiment matters too: good news about the Indonesian economy can strengthen the rupiah, while global uncertainty can weaken it within a short time.</p>
<h2>Tips for exchanging money</h2>
<ul class="tight">
<li><strong>Compare several places.</strong> Rates at different money changers and banks can differ quite a lot on the same day.</li>
<li><strong>Avoid exchanging at airports and hotels.</strong> Rates there are usually worse than at licensed money changers in town.</li>
<li><strong>Check Bank Indonesia's reference rate first.</strong> That way you know whether the rate offered is still reasonable.</li>
<li><strong>Count the money at the counter.</strong> Make sure the amount you receive matches before you leave.</li>
<li><strong>Keep the receipt.</strong> It is useful if there is a discrepancy or if you need to change leftover money back.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Why is the bank rate different from Bank Indonesia's rate?</strong> Because banks use buying and selling rates that already include the spread and operating costs, while Bank Indonesia's rate is a mid-rate benchmark.</p>
<p><strong>When is the rate updated?</strong> Bank Indonesia's reference rate is published every working day. On weekends and public holidays, the last working day's rate applies.</p>
<p><strong>Is the calculator on this page a live rate?</strong> No. It uses the reference figure dated on this page and is only an estimate. For transactions, use your bank or money changer rate.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the figures on this page are the 13 December 2026 range, not a live rate. Check official sources before any transaction.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/world-currency-rates.html">World currency rates to rupiah</a>
<a href="/en/gold-price.html">Gold price today in Indonesia</a>
<a href="/en/fuel-prices.html">Fuel prices in Indonesia</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/usd-to-idr.html",
                 "USD to IDR Exchange Rate Today — US Dollar to Rupiah + Converter",
                 "USD to IDR today: around Rp 18,407–18,423 per US dollar (13 December 2026). Converter and explanation of the exchange rate.",
                 "USD to IDR exchange rate today", body,
                 counterpart="kurs-dollar.html")


def page_fuel_en():
    body = f"""
<p class="lead">Fuel prices in Indonesia per litre — for tourists, expats, and drivers. Pertamina data, 1 December 2026.</p>
{hero("spbu.jpg", "Petrol station", "Foto: Sean MacEntee, Flickr (CC BY 2.0)")}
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
<h2>Fuel types in Indonesia</h2>
<p>Fuel sold at Indonesian petrol stations is distinguished by its octane number (RON, short for Research Octane Number). The higher the RON, the more resistant the fuel is to engine knocking and the more suitable it is for high-compression engines. The most common types are <strong>Pertalite</strong> (RON 90, subsidised fuel), <strong>Pertamax</strong> (RON 92), <strong>Pertamax Turbo</strong> (RON 98), and <strong>Dexlite</strong> and <strong>Pertamina Dex</strong> for diesel engines.</p>
<p>Use the fuel recommended by your vehicle's manufacturer. Fuel with a higher RON than needed does not automatically make a vehicle more economical or more powerful — what matters is matching the engine's specification.</p>
<h2>How fuel prices are set</h2>
<p>Fuel prices in Indonesia fall into two groups. Subsidised fuel, such as Pertalite, has its price set by the government and kept affordable. Non-subsidised fuel, such as Pertamax, follows the world crude oil price, the rupiah exchange rate, and taxes — so it can change with the market. Prices can also differ between regions because distribution costs and local taxes are not the same everywhere.</p>
<p>So when the world oil price rises sharply or the rupiah weakens, non-subsidised fuel usually becomes more expensive. Subsidised fuel only changes when the government decides to adjust it.</p>
<h2>Tips to save fuel</h2>
<ul class="tight">
<li><strong>Drive smoothly.</strong> Avoid sudden acceleration and braking; a steady speed uses less fuel.</li>
<li><strong>Check tyre pressure.</strong> Under-inflated tyres make the engine work harder and burn more fuel.</li>
<li><strong>Service regularly.</strong> A dirty air filter and worn spark plugs make combustion inefficient and waste fuel.</li>
<li><strong>Turn off the engine when stopped for a long time.</strong> Idling for more than a few minutes only burns fuel.</li>
<li><strong>Remove unnecessary load.</strong> Extra weight in the boot increases fuel consumption.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Why do fuel prices differ between regions?</strong> Because the cost of delivering fuel to each region differs, and local taxes are not the same. Areas far from refineries or ports usually have slightly higher prices.</p>
<p><strong>Where can I check the latest fuel price?</strong> In official Pertamina announcements, the MyPertamina app, or the price board at the nearest petrol station.</p>
<p><strong>Can all vehicles use Pertalite?</strong> Pertalite is subsidised fuel intended for eligible vehicles. Make sure your vehicle is among those allowed to use it.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> prices can change. Check official sources before a long trip.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/brent-oil-price.html">World oil price (Brent) today</a>
<a href="/en/gold-price.html">Gold price today in Indonesia</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/fuel-prices.html",
                 "Fuel Prices in Indonesia Today — Pertalite, Pertamax, Diesel per Litre (Dec 2026)",
                 "Fuel prices in Indonesia per litre: Pertalite Rp 10,000, Pertamax Rp 15,950, BP 92 Rp 16,130 (Pertamina, 1 December 2026).",
                 "Fuel prices in Indonesia", body,
                 counterpart="harga-bbm.html")


def page_holidays_en():
    body = f"""
<p class="lead">Public holidays and school holidays in Indonesia 2026/2027 — for tourists, expats, and families planning a trip.</p>
{hero("libur-sekolah.jpg", "School building", "Foto: matsuyuki, Flickr (CC BY-SA 2.0)")}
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
<h2>How school holiday dates are set</h2>
<p>School holiday dates are not set nationally on a single date. Each province prepares an <strong>education calendar</strong> through its education office, setting the start and end of semesters, semester holidays, and religious holidays. That is why the odd-semester holiday can start on different dates in different provinces, and even schools in the same province can differ by a few days.</p>
<p>On top of school holidays, there are public holidays and collective leave days set by the government through a Joint Decree (SKB) of three ministers — Religious Affairs, Manpower, and Administrative Reform. The SKB sets public holidays and collective leave for the whole year ahead, including Christmas and New Year.</p>
<h2>Public holidays vs collective leave</h2>
<p>A <strong>public holiday</strong> is a day off for everyone, such as Christmas Day. A <strong>collective leave day</strong> is an extra day off set by the government to extend a weekend — it generally applies to civil servants and is followed by many private offices, although not every company is obliged to follow it. The combination of a public holiday and collective leave is what creates a long weekend.</p>
<h2>Tips for planning a school holiday trip</h2>
<ul class="tight">
<li><strong>Book transport and accommodation early.</strong> Ticket and hotel prices rise during holiday season, especially for Christmas and New Year.</li>
<li><strong>Check the school announcement.</strong> Exact dates follow the regional education calendar and each school's announcement.</li>
<li><strong>Use the Nataru discounts.</strong> Check the government's official transport promotions for the Christmas and New Year holiday period.</li>
<li><strong>Prepare travel documents.</strong> For long trips with children, make sure tickets, identification, and supplies are ready well in advance.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Do all schools have holidays on the same dates?</strong> No. Holiday dates follow each province's education calendar and each school's announcement. Check your child's school announcement for the exact dates.</p>
<p><strong>Must all offices follow collective leave days?</strong> Collective leave mainly applies to civil servants. Private offices may or may not follow it, according to each company's policy.</p>
<p><strong>Where can I see the full list of public holidays for a year?</strong> In the Joint Decree (SKB) of three ministers issued by the government, or in official announcements from the relevant ministries.</p>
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
{hero("emas-dunia.jpg", "UBS gold bars", "Foto: Kotivalo, Wikimedia Commons (CC BY-SA 3.0)")}
<p class="updated">Data: 13 December 2026 (GoldPrice.com). The world gold price moves every second while markets are open.</p>
{ad_slot()}
<table class="data">
<tr><th>Unit</th><th>World price (USD)</th><th>In rupiah*</th></tr>
<tr><td>1 troy ounce (31.1035 g)</td><td class="num">$3,731</td><td class="num">about Rp 68.7 million</td></tr>
<tr><td>1 gram</td><td class="num">$119.95</td><td class="num">about Rp 2,210,000</td></tr>
<tr><td>1 kilogram</td><td class="num">$119,954</td><td class="num">about Rp 2.21 billion</td></tr>
</table>
<p>* Rupiah equivalents use the Bank Indonesia mid rate (Rp 18,423 per USD, JISDOR 11 December 2026). They are estimates — retail gold prices in Indonesia are higher because of premiums, minting costs, and taxes.</p>
<p>On Sunday morning, 13 December 2026, the world gold price was around $3,731 per troy ounce, little changed from around $3,729 on Saturday morning, 12 December 2026; world markets are closed for the weekend (GoldPrice.com).</p>
<h2>How does this compare with gold in Indonesia?</h2>
<p>The world price is the international spot price for pure gold bullion. <a href="/en/gold-price.html">Antam gold in Indonesia</a> (Rp 2,533,000 per gram, 12 December 2026) costs more than the rupiah equivalent of the world price because it already includes producer premiums, minting, distribution, and taxes.</p>
<h2>What is a troy ounce?</h2>
<p>The world gold price is quoted per <strong>troy ounce</strong>, the standard unit in international gold trading. One troy ounce equals 31.1035 grams — different from the ordinary ounce used for everyday goods (28.35 grams). So when converting the world gold price to a price per gram, the figure 31.1035 must be used, not 28.35. The table above already does the conversion for you.</p>
<h2>What moves the world gold price</h2>
<p>The world gold price moves for several reasons. First, the <strong>US dollar</strong>: gold is traded in dollars, so when the dollar weakens, gold becomes cheaper for buyers from other countries and its price rises. Second, <strong>interest rates</strong>: when rates rise, gold becomes less attractive because gold pays no interest. Third, <strong>inflation</strong>: many investors buy gold to protect the value of their money when prices rise. Fourth, <strong>geopolitical tension</strong>: when the world is uncertain, investors tend to move into gold as a safe asset. Fifth, <strong>demand from central banks and jewellery</strong>, especially from large countries.</p>
<h2>How to read the spot price</h2>
<p>The price on this page is the <strong>spot price</strong>, the market price right now for immediate delivery. The spot price keeps moving while markets are open — it can go up and down several times within a single day. One of the benchmarks used by the world market is the LBMA (London Bullion Market Association) price. The figures on this page are the reference for the date stated; for the price right now, check a world gold price source that updates continuously.</p>
<h2>Frequently asked questions</h2>
<p><strong>Why is Antam gold more expensive than the world price?</strong> Because the Antam price already includes producer premiums, minting costs, distribution, and taxes. The world price is the price of pure bullion on the international market, before all those costs.</p>
<p><strong>Can I buy world gold directly?</strong> World gold is traded between financial institutions in large amounts. Individuals generally buy gold through investment products available in capital markets or banks, according to the rules that apply — or buy physical gold bars such as Antam, whose price follows the world price.</p>
<p><strong>Is the world gold price the same in every country?</strong> The benchmark price is the same, but retail prices in each country differ because of exchange rates, taxes, and distribution costs.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the world gold price changes constantly while markets are open. The figures on this page are the 13 December 2026 reference — check official sources (GoldPrice.com or LBMA) for the latest price before buying or selling.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/gold-price.html">Gold price today in Indonesia</a>
<a href="/en/bitcoin-price.html">Bitcoin price today</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/world-gold-price.html",
                 "World Gold Price Today — XAU/USD per Troy Ounce & Gram (Dec 13, 2026)",
                 "World gold price today: $3,731 per troy ounce, $119.95 per gram (about Rp 2,210,000/g). Spot XAU/USD, GoldPrice.com, 13 December 2026.",
                 "World gold price today", body,
                 counterpart="harga-emas-dunia.html")


def page_bitcoin_en():
    body = f"""
<p class="lead">Bitcoin (BTC) and Ethereum (ETH) price today in US dollars and Indonesian rupiah.</p>
{hero("bitcoin.jpg", "Physical Bitcoin coins", "Foto: antanacoins, Flickr (CC BY-SA 2.0)")}
<p class="updated">Data: 13 December 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Crypto prices change every second.</p>
{ad_slot()}
<table class="data">
<tr><th>Crypto</th><th>Price (USD)</th><th>In rupiah*</th><th>Last 30 days</th></tr>
<tr><td>Bitcoin (BTC)</td><td class="num">about $47,700</td><td class="num">about Rp 879 million</td><td class="num">down ~29%</td></tr>
<tr><td>Ethereum (ETH)</td><td class="num">about $1,461</td><td class="num">about Rp 26.9 million</td><td class="num">down ~24%</td></tr>
</table>
<p>* Rupiah equivalents use the Bank Indonesia mid rate (Rp 18,423 per USD, JISDOR 11 December 2026). Bitcoin traded in a range of $46,942–$48,216 during 12 December 2026 (Binance via Finnhub); Ethereum around $1,461.</p>
<p>Bitcoin traded around $47,700 on Sunday morning, 13 December 2026 (Binance via Finnhub). Ethereum was around $1,461, still down about 24% over the past month.</p>
<h2>Before buying crypto</h2>
<ul class="tight">
<li>Crypto prices are extremely volatile — they can move thousands of dollars in a single day.</li>
<li>This page shows market prices only; it is <strong>not investment advice</strong>.</li>
<li>In Indonesia, crypto is traded as an asset on exchanges licensed by Bappebti — check a platform's legality before trading.</li>
</ul>
<h2>What are Bitcoin and Ethereum?</h2>
<p><strong>Bitcoin (BTC)</strong> is the first cryptocurrency, created in 2009 and running on a decentralised network — no central bank or single company controls it. Its supply is limited to only 21 million coins, and that scarcity is one of the reasons for its value. <strong>Ethereum (ETH)</strong> is a blockchain platform that enables smart contracts and decentralised applications; the ETH coin is used to pay transaction fees on that network.</p>
<p>The two are the largest crypto assets by market value. Although they are often mentioned together, their functions and technology differ: Bitcoin is used more as a store of value, while Ethereum is used more as an application platform.</p>
<h2>Why crypto is so volatile</h2>
<p>Crypto prices can move thousands of dollars in a single day for several reasons. First, the crypto market is open 24 hours every day, so any news is reflected in the price immediately, with no break. Second, liquidity is smaller than in stock or gold markets, so large trades move the price more easily. Third, sentiment and news — statements by officials, regulatory news, or security issues — can trigger heavy buying or selling within hours. Fourth, liquidations of leveraged positions: when the price moves sharply, many borrowed positions are forced to close at once and amplify the move.</p>
<h2>How to buy crypto safely in Indonesia</h2>
<ul class="tight">
<li><strong>Choose an exchange licensed by Bappebti.</strong> Check the official list of registered crypto asset traders before creating an account.</li>
<li><strong>Turn on two-factor authentication (2FA).</strong> Do not rely on a password alone to protect your account.</li>
<li><strong>Do not keep all your assets on an exchange.</strong> For large amounts, move them to a personal wallet whose keys only you hold.</li>
<li><strong>Beware of scams.</strong> Nobody can guarantee profits or double your assets. Such offers are almost certainly fraud.</li>
<li><strong>Start small.</strong> Learn how the exchange works and how prices move before using large amounts — and never use money you need for daily living.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Is crypto legal in Indonesia?</strong> Yes, as an asset traded on exchanges licensed by Bappebti. Crypto is not a legal means of payment in Indonesia — the rupiah remains the only official means of payment.</p>
<p><strong>Is this page investment advice?</strong> No. This page only shows market prices. The decision to buy or sell is entirely your responsibility.</p>
<p><strong>Why can the Bitcoin price fall by double digits in a day?</strong> Because the crypto market is very sensitive to news and leveraged liquidations. Sharp drops like the one on 3 December 2026 have happened many times in Bitcoin's history.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> prices on this page are the 13 December 2026 reference, not live prices. Check CoinGecko or CoinMarketCap for the latest price before trading.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/world-gold-price.html">World gold price today</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/bitcoin-price.html",
                 "Bitcoin Price Today — BTC & ETH in USD and Rupiah (Dec 13, 2026)",
                 "Bitcoin price today: about $47,700 (Rp 879 million), Ethereum about $1,461 (Rp 26.9 million). CoinGecko / CoinMarketCap, 13 December 2026.",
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
{hero("kurs-dunia.jpg", "Banknotes of various world currencies", "Foto: Images_of_Money, Flickr (CC BY 2.0)")}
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
<h2>What is the Bank Indonesia reference rate?</h2>
<p>Bank Indonesia publishes reference rates every working day. For the US dollar, the reference rate is called JISDOR (Jakarta Interbank Spot Dollar Rate), while other currencies have non-USD/IDR reference rates. Reference rates are calculated from foreign-exchange market transactions and are used as a common benchmark — by banks, companies, and the government. A reference rate differs from a transaction rate: a transaction rate is the rate a bank uses when buying or selling with its customers, and it is usually slightly different from the reference rate.</p>
<h2>Mid, buying, and selling rates</h2>
<p>The <strong>mid rate</strong> is the benchmark figure in the middle of the buying and selling rates. The <strong>selling rate</strong> is the price at which a bank or money changer sells foreign currency to you, while the <strong>buying rate</strong> is the price at which they buy foreign currency from you. The gap between them is called the spread. That is why exchanging money back and forth in a short time almost always loses money — you buy at the high selling rate and sell back at the low buying rate.</p>
<h2>What each currency is used for</h2>
<ul class="tight">
<li><strong>USD (US dollar)</strong> — the world's trading currency and reserve currency. Used in almost all international transactions.</li>
<li><strong>EUR (euro)</strong> — the currency of 20 European Union countries. Used for travel and business to Europe.</li>
<li><strong>GBP (British pound)</strong> — the currency of the United Kingdom. One of the highest-valued currencies against the rupiah.</li>
<li><strong>JPY (Japanese yen)</strong> — the currency of Japan. Because its value per 1 yen is small, yen rates are often quoted per 100 yen.</li>
<li><strong>SGD (Singapore dollar)</strong> — the currency of Singapore, the closest travel and business destination from Indonesia.</li>
<li><strong>AUD (Australian dollar)</strong> — the currency of Australia, a popular destination for study and travel.</li>
<li><strong>CNY (Chinese yuan)</strong> — the currency of China, Indonesia's largest trading partner.</li>
</ul>
<h2>Tips for travellers</h2>
<ul class="tight">
<li><strong>Exchange enough before departure.</strong> Prepare cash for your first needs; the rest can be withdrawn at ATMs at your destination.</li>
<li><strong>Compare rates.</strong> Rates at licensed money changers are usually better than at airports.</li>
<li><strong>Debit and credit cards.</strong> For large transactions, cards often give a better rate than cash — but check the transaction fees.</li>
<li><strong>Keep the exchange receipt.</strong> It is useful if you need to change leftover foreign money back after your trip.</li>
</ul>
<h2>Frequently asked questions</h2>
<p><strong>Where can I check the latest rate?</strong> On Bank Indonesia's official site for reference rates, or at banks and money changers for today's transaction rates.</p>
<p><strong>Why is the yen rate quoted per 1 yen in this table?</strong> Because Bank Indonesia sets the yen rate per 100 yen. This table already divides it into per 1 yen so it is easy to use in the calculator.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the figures on this page are the 1 December 2026 reference rates. For transactions, use your bank or money changer rate, and check the <a href="https://www.bi.go.id/en/statistik/informasi-kurs/kurs-acuan-non-usd-idr/Default.aspx" target="_blank" rel="noopener">official Bank Indonesia rates</a> for the latest data.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/usd-to-idr.html">USD to IDR today + converter</a>
<a href="/en/world-gold-price.html">World gold price today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/world-currency-rates.html",
                 "World Currency Rates Today — USD, EUR, GBP, JPY, SGD to Rupiah (Dec 2026)",
                 "World currency rates to rupiah today (Bank Indonesia, Dec 1, 2026): USD Rp 18,392, EUR Rp 20,068, GBP Rp 24,042, JPY Rp 115, SGD Rp 14,260, AUD Rp 12,224, CNY Rp 2,764. Plus converter.",
                 "World currency rates today", body,
                 counterpart="kurs-mata-uang-dunia.html")


def page_brent_en():
    body = f"""
<p class="lead">World crude oil price (Brent) today per barrel — in US dollars and Indonesian rupiah.</p>
{hero("minyak-brent.jpg", "Oil pumpjack in an oil field", "Foto: Tony Webster, Flickr (CC BY 2.0)")}
<p class="updated">Data: 13 December 2026 (Reuters; OilPriceAPI). Oil prices change every trading day.</p>
{ad_slot()}
<table class="data">
<tr><th>Crude oil</th><th>Price per barrel</th><th>In rupiah*</th></tr>
<tr><td>Brent (ICE, world benchmark)</td><td class="num">$84.77</td><td class="num">about Rp 1.56 million</td></tr>
</table>
<p>* Rupiah equivalent uses the Bank Indonesia mid rate (Rp 18,423 per USD, JISDOR 11 December 2026). One barrel of oil = 159 litres, so the price above is about Rp 9,820 per litre of crude oil.</p>
<p>Brent fell about 6.0% on 11 December 2026 to $84.77 a barrel, its lowest since August, as hopes of easing the Iran war cut the risk premium in oil prices (Reuters, 11 December 2026).</p>
<h2>Why the world oil price matters for Indonesia</h2>
<p>The world crude oil price is one of the main drivers of <a href="/en/fuel-prices.html">fuel prices in Indonesia</a>. When Brent rises and the rupiah weakens, fuel import costs go up — and vice versa. Brent is the benchmark for about two-thirds of the world's internationally traded crude oil.</p>
<h2>Brent vs WTI: the two world oil benchmarks</h2>
<p>The world oil price has two main benchmarks. <strong>Brent</strong> is crude oil from the North Sea (between the United Kingdom and Norway) and is the price benchmark for most oil traded internationally, including the oil Indonesia buys. <strong>WTI (West Texas Intermediate)</strong> is the United States benchmark, and its price reflects the US domestic market more. Brent and WTI prices are usually close, but they can differ by several dollars when supply or demand changes in one region.</p>
<h2>What moves oil prices</h2>
<p>Oil prices move with the balance of supply and demand. The biggest influences are decisions by <strong>OPEC+</strong> (the group of oil-exporting countries) to limit or increase production; <strong>United States oil inventories</strong> — when inventories rise, prices tend to fall; <strong>production</strong> in major countries; <strong>geopolitical tension</strong> in oil-producing regions such as the Persian Gulf; and <strong>global demand</strong>, for example when cold winters raise heating-fuel needs or when the world economy slows down.</p>
<h2>From crude oil to fuel</h2>
<p>Crude oil is not the fuel used directly by vehicles. Crude oil is refined into petrol, diesel, and other products. That is why fuel prices at petrol stations do not only follow the crude oil price — there are additional refining, distribution, and tax costs, and, for subsidised fuel, government policy. This is why fuel prices do not always move as fast as the world oil price.</p>
<h2>Frequently asked questions</h2>
<p><strong>How many litres are in one barrel of oil?</strong> One barrel of oil equals 159 litres. The Brent price per barrel above, divided by 159, gives the crude oil price per litre.</p>
<p><strong>Why do oil prices rise and fall every day?</strong> Because oil is traded on futures markets that open every trading day. News about inventories, production, or geopolitical tension is reflected in the price on the same day.</p>
<p><strong>Does the world oil price affect subsidised fuel prices?</strong> Indirectly, yes. When the world oil price rises sharply, fuel import costs rise and the government's subsidy burden grows — which is why the world oil price is always watched by the government.</p>
{ad_slot(box=True)}
<div class="note"><strong>Note:</strong> the price on this page is the 13 December 2026 reference, not a live price. Check official sources (OilPriceAPI or Reuters) for the latest price.</div>
<div class="related"><strong>See also:</strong>
<a href="/en/fuel-prices.html">Fuel prices in Indonesia</a>
<a href="/en/usd-to-idr.html">USD to IDR today</a>
<a href="/en/index.html">Home</a></div>
"""
    return render("en", "en/brent-oil-price.html",
                 "World Oil Price Today — Brent per Barrel in USD & Rupiah (Dec 13, 2026)",
                 "World oil price today: Brent $84.77 per barrel (about Rp 1.56 million). OilPriceAPI & Reuters, 13 December 2026.",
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
{hero("masjid-istiqlal.jpg", "Istiqlal Mosque, Jakarta", "Foto: Prayudi Hartono, Flickr (CC BY 2.0)")}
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
                 "Prayer Times in Indonesia Today — December 2026, Jakarta & 5 Major Cities",
                 "Indonesia prayer times December 2026 in 6 major cities (Jakarta, Surabaya, Bandung, Medan, Makassar, Bandar Lampung): Fajr, Dhuhr, Asr, Maghrib, Isha. Kemenag method, 1–31 December 2026.",
                 "Indonesia prayer times — December 2026", body,
                 counterpart="jadwal-sholat.html")


def page_about_en():
    body = """
<p class="lead">Daily Info Indonesia is a daily practical-information site in English about Indonesia.</p>
<p>We summarise the information people look up most often about Indonesia every day — gold prices, fuel prices, exchange rates, school and public holidays, and prayer times — in pages that are short and easy to read on a phone.</p>
<h2>Data sources</h2>
<p>Figures on this site come from official sources (including Pegadaian, Pertamina, Bank Indonesia, and the AlAdhan prayer-time API) and world market data (GoldPrice.com, CoinGecko/CoinMarketCap, and OilPriceAPI), and each page shows the date of its data. Because prices and schedules can change, every page states its data date and points readers to the official source for the latest figures.</p>
<h2>Not an official government site</h2>
<p>Daily Info Indonesia is not a government site and is not affiliated with any institution. It only helps summarise public information so it is easy to find.</p>
<h2>Advertising</h2>
<p>This site displays ads from Google AdSense. Advertising helps cover the cost of running the site so it stays free for readers.</p>
<p>Questions or data corrections? Contact us through the <a href="/en/contact.html">contact page</a>.</p>
"""
    return render("en", "en/about.html",
                 "About Daily Info Indonesia — Daily Practical Information about Indonesia",
                 "About Daily Info Indonesia: daily practical information about Indonesia in English — prices, exchange rates, holidays, and prayer times, summarised from official sources.",
                 "About Daily Info Indonesia", body,
                 counterpart="tentang.html")


def page_contact_en():
    body = """
<p class="lead">Questions, data corrections, or topic suggestions? Contact the Daily Info Indonesia editors.</p>
<div class="note"><strong>Editorial email:</strong> <a href="mailto:mutsani.kahfi@gmail.com">mutsani.kahfi@gmail.com</a></div>
<h2>Send a message</h2>
<form class="converter" action="#" method="post" onsubmit="alert('The contact form will be connected to the editorial email.'); return false;">
<label for="nama">Name</label>
<input id="nama" name="nama" type="text" required>
<label for="email">Email</label>
<input id="email" name="email" type="email" required>
<label for="pesan">Message</label>
<input id="pesan" name="pesan" type="text" required>
<p class="result"><button type="submit" style="font-size:17px;padding:10px 18px;cursor:pointer;">Send message</button></p>
</form>
<p>For urgent data corrections, include a link to the official source so we can verify it.</p>
"""
    return render("en", "en/contact.html",
                 "Contact Daily Info Indonesia — Contact the Editors",
                 "Contact the Daily Info Indonesia editors with questions, data corrections, or topic suggestions.",
                 "Contact us", body,
                 counterpart="kontak.html")


def page_privacy_en():
    body = """
<p class="lead">Privacy policy of the Daily Info Indonesia site.</p>
<p class="updated">Last updated: 1 December 2026.</p>
<h2>Data we collect</h2>
<p>This site does not ask you to create an account and does not collect personal data directly, except for messages you send through the contact form (name, email, and message content), which are only used to reply to your message.</p>
<h2>Cookies and advertising</h2>
<p>This site displays ads from <strong>Google AdSense</strong>. Google and third-party vendors use cookies to show ads based on your visits to this site and other sites on the internet.</p>
<p>You can turn off ads personalisation at any time through <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a>. You can also turn off third-party advertising cookies through <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info/choices</a>.</p>
<p>This site also uses <strong>Google Analytics</strong> to count visitors and see which pages are opened most. Google Analytics uses cookies and does not show us visitors' personal identities.</p>
<h2>Outgoing links</h2>
<p>This site links to official government and other institutions' sites. Their privacy policies apply separately and are outside our control.</p>
<h2>Changes to this policy</h2>
<p>This policy may be updated from time to time; the update date will be shown above.</p>
<p>Questions about this policy can be sent through the <a href="/en/contact.html">contact page</a>.</p>
"""
    return render("en", "en/privacy-policy.html",
                 "Privacy Policy — Daily Info Indonesia",
                 "Privacy policy of Daily Info Indonesia: cookies, Google AdSense ads, and the data we collect.",
                 "Privacy policy", body,
                 counterpart="kebijakan-privasi.html")


PAGES_EN = [
    page_index_en, page_gold_en, page_world_gold_en, page_bitcoin_en,
    page_usd_en, page_world_rates_en, page_fuel_en, page_brent_en,
    page_holidays_en, page_prayer_times_en,
    page_about_en, page_contact_en, page_privacy_en,
]

SITEMAP_PAGES = [
    "index.html", "harga-emas.html", "harga-emas-dunia.html",
    "harga-bitcoin.html", "harga-bbm.html", "harga-minyak-dunia.html",
    "kurs-dollar.html", "kurs-mata-uang-dunia.html",
    "libur-sekolah.html", "jadwal-sholat.html", "jadwal-bola.html", "cek-bsu.html", "cpns-2026.html", "tentang.html",
    "kontak.html", "kebijakan-privasi.html",
    "en/index.html", "en/gold-price.html", "en/world-gold-price.html",
    "en/bitcoin-price.html", "en/usd-to-idr.html",
    "en/world-currency-rates.html", "en/fuel-prices.html",
    "en/brent-oil-price.html", "en/indonesia-holidays.html",
    "en/prayer-times.html",
    "en/about.html", "en/contact.html", "en/privacy-policy.html",
]


def main():
    import re
    for fn in PAGES_ID + PAGES_EN:
        html = fn()
        m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        slug = m.group(1).replace(BASE + "/", "")
        write(slug, html)
    # sitemap.xml
    def _sm(p):
        daily = any(k in p for k in ("harga-", "kurs-", "jadwal", "price", "rates", "fuel", "prayer", "usd-to-idr", "brent"))
        prio = "1.0" if p in ("index.html", "en/index.html") else ("0.9" if daily else "0.6")
        freq = "daily" if daily or p in ("index.html", "en/index.html") else "weekly"
        return (f"  <url><loc>{BASE}/{p}</loc><lastmod>2026-12-12</lastmod>"
                f"<changefreq>{freq}</changefreq><priority>{prio}</priority></url>")
    urls = "\n".join(_sm(p) for p in SITEMAP_PAGES)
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
