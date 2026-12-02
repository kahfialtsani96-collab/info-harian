#!/usr/bin/env python3
"""Update build.py bagian EN + halaman sholat (4 kota baru)."""
import sys

PATH = "build.py"
src = open(PATH, encoding="utf-8").read()

pairs = [
    # ---- indeks EN ----
    ("<p class=\"updated\">Last updated: 1 December 2026.",
     "<p class=\"updated\">Last updated: 2 December 2026.", 1),
    ('<span class="label">Gold Price · 30 Nov 2026</span><span class="value">Antam Rp 2,552,000</span><span class="desc">per gram (Pegadaian). About US$138.70–138.81 per gram.</span>',
     '<span class="label">Gold Price · 2 Dec 2026</span><span class="value">Antam Rp 2,535,000</span><span class="desc">per gram (Pegadaian). About US$137.77–137.92 per gram.</span>', 1),
    ('<span class="label">Exchange Rate · late Nov 2026</span><span class="value">Rp 18,385–18,400</span>',
     '<span class="label">Exchange Rate · 2 Dec 2026</span><span class="value">Rp 18,380–18,400</span>', 1),
    ('<span class="label">World Gold · 1 Dec 2026</span><span class="value">$3,653 / oz</span><span class="desc">Spot XAU/USD. Per gram $117.46, about Rp 2,160,000.</span>',
     '<span class="label">World Gold · 2 Dec 2026</span><span class="value">$3,600 / oz</span><span class="desc">Spot XAU/USD. Per gram $115.74, about Rp 2,129,000.</span>', 1),
    ('<span class="label">Bitcoin · 1 Dec 2026</span><span class="value">about $60,500</span><span class="desc">About Rp 1.11 billion. Ethereum about $1,700.</span>',
     '<span class="label">Bitcoin · 2 Dec 2026</span><span class="value">about $60,200</span><span class="desc">About Rp 1.11 billion. Ethereum about $1,676.</span>', 1),
    ('Jakarta &amp; Bandar Lampung, Kemenag method. Today\'s row is highlighted.',
     '6 major cities, Kemenag method. Today\'s row is highlighted.', 1),
    ('<span class="label">Brent Oil · 1 Dec 2026</span><span class="value">$91.53 / barrel</span><span class="desc">About Rp 1.68 million per barrel. Up ~2% today.</span>',
     '<span class="label">Brent Oil · 2 Dec 2026</span><span class="value">$94.79 / barrel</span><span class="desc">About Rp 1.74 million per barrel. Up ~5% on 1 Dec.</span>', 1),
    ("all figures on this site come from official sources as of 1 December 2026 and may change.",
     "daily price figures on this site were updated 2 December 2026 from official sources and may change.", 1),
    # ---- gold EN ----
    ('for name, idr in [("Antam", 2552000), ("UBS", 2395000), ("Galeri 24", 2372000)]:',
     'for name, idr in [("Antam", 2535000), ("UBS", 2384000), ("Galeri 24", 2361000)]:', 1),
    ('<p class="lead">Gold price in Indonesia today — Pegadaian data, 30 November 2026.</p>',
     '<p class="lead">Gold price in Indonesia today — Pegadaian data, 2 December 2026.</p>', 1),
    ('<p class="updated">Data: 30 November 2026 (Pegadaian). Gold prices change every day.</p>',
     '<p class="updated">Data: 2 December 2026 (Pegadaian). Gold prices change every day.</p>', 1),
    ("using the late-November 2026 exchange rate of Rp 18,385–18,400 per USD",
     "using the 2 December 2026 exchange rate of Rp 18,380–18,400 per USD", 1),
    ("The prices above are selling prices per gram on 30 November 2026 according to Pegadaian.",
     "The prices above are selling prices per gram on 2 December 2026 according to Pegadaian.", 1),
    ('"Gold price today in Indonesia: Antam Rp 2,552,000 per gram (about US$138.70–138.81/g, US$4,314–4,317 per troy oz), UBS and Galeri 24 included. Pegadaian, 30 Nov 2026.",',
     '"Gold price today in Indonesia: Antam Rp 2,535,000 per gram (about US$137.77–137.92/g, US$4,285–4,290 per troy oz), UBS and Galeri 24 included. Pegadaian, 2 Dec 2026.",', 1),
    # ---- usd EN ----
    ('<p class="updated">Data: late November 2026. Exchange rates move every day.</p>',
     '<p class="updated">Data: 2 December 2026. Exchange rates move every day.</p>', 1),
    ("<p><strong>USD to IDR today: around Rp 18,385 – Rp 18,400 per 1 US dollar.</strong></p>",
     "<p><strong>USD to IDR today: around Rp 18,380 – Rp 18,400 per 1 US dollar.</strong></p>", 1),
    ("This calculator uses the 1 December 2026 reference figure and is not a live rate.",
     "This calculator uses the 2 December 2026 reference figure and is not a live rate.", 1),
    ("<p>The rupiah traded around Rp 18,385–18,400 per US dollar in late November 2026.",
     "<p>The rupiah traded around Rp 18,380–18,400 per US dollar on 2 December 2026.", 1),
    ("the figures on this page are the late-November 2026 range, not a live rate.",
     "the figures on this page are the 2 December 2026 range, not a live rate.", 1),
    ('"USD to IDR today: around Rp 18,385–18,400 per US dollar (late November 2026). Converter and explanation of the exchange rate.",',
     '"USD to IDR today: around Rp 18,380–18,400 per US dollar (2 December 2026). Converter and explanation of the exchange rate.",', 1),
    # ---- world gold EN ----
    ("<p class=\"updated\">Data: 1 December 2026, 4:12 AM New York time (GoldPrice.com).",
     "<p class=\"updated\">Data: 2 December 2026 (GoldPrice.com).", 1),
    ('<tr><td>1 troy ounce (31.1035 g)</td><td class="num">$3,653.33</td><td class="num">about Rp 67.2 million</td></tr>',
     '<tr><td>1 troy ounce (31.1035 g)</td><td class="num">$3,600</td><td class="num">about Rp 66.2 million</td></tr>', 1),
    ('<tr><td>1 gram</td><td class="num">$117.46</td><td class="num">about Rp 2,160,000</td></tr>',
     '<tr><td>1 gram</td><td class="num">$115.74</td><td class="num">about Rp 2,129,000</td></tr>', 1),
    ('<tr><td>1 kilogram</td><td class="num">$117,457</td><td class="num">about Rp 2.16 billion</td></tr>',
     '<tr><td>1 kilogram</td><td class="num">$115,743</td><td class="num">about Rp 2.13 billion</td></tr>', 1),
    ("* Rupiah equivalents use the Bank Indonesia mid rate of 1 December 2026 (Rp 18,392 per USD). They are estimates — retail gold prices in Indonesia are higher because of premiums, minting costs, and taxes.",
     "* Rupiah equivalents use the Bank Indonesia mid rate (Rp 18,392 per USD, JISDOR 1 December 2026). They are estimates — retail gold prices in Indonesia are higher because of premiums, minting costs, and taxes.", 1),
    ("<p>During 1 December 2026 the world gold price traded in a range of about $3,587–$3,657 per troy ounce (SilverTrade market data, 1 December 2026), roughly flat against the previous LBMA fix (GoldPrice.com).</p>",
     "<p>On 2 December 2026 the world gold price was around $3,600 per troy ounce, down from $3,653 on 1 December 2026 (GoldPrice.com).</p>", 1),
    ('<a href="/en/gold-price.html">Antam gold in Indonesia</a> (Rp 2,552,000 per gram, 30 November 2026)',
     '<a href="/en/gold-price.html">Antam gold in Indonesia</a> (Rp 2,535,000 per gram, 2 December 2026)', 1),
    ("The figures on this page are the 1 December 2026 reference — check official sources (GoldPrice.com or LBMA) for the latest price before buying or selling.",
     "The figures on this page are the 2 December 2026 reference — check official sources (GoldPrice.com or LBMA) for the latest price before buying or selling.", 1),
    ('"World Gold Price Today — XAU/USD per Troy Ounce & Gram (Dec 1, 2026)",',
     '"World Gold Price Today — XAU/USD per Troy Ounce & Gram (Dec 2, 2026)",', 1),
    ('"World gold price today: $3,653.33 per troy ounce, $117.46 per gram (about Rp 2,160,000/g). Spot XAU/USD, GoldPrice.com, 1 December 2026.",',
     '"World gold price today: $3,600 per troy ounce, $115.74 per gram (about Rp 2,129,000/g). Spot XAU/USD, GoldPrice.com, 2 December 2026.",', 1),
    # ---- bitcoin EN ----
    ("<p class=\"updated\">Data: 1 December 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Crypto prices change every second.</p>",
     "<p class=\"updated\">Data: 2 December 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Crypto prices change every second.</p>", 1),
    ('<tr><td>Bitcoin (BTC)</td><td class="num">about $60,500</td><td class="num">about Rp 1.11 billion</td><td class="num">down ~22%</td></tr>',
     '<tr><td>Bitcoin (BTC)</td><td class="num">about $60,200</td><td class="num">about Rp 1.11 billion</td><td class="num">down ~23%</td></tr>', 1),
    ('<tr><td>Ethereum (ETH)</td><td class="num">about $1,700</td><td class="num">about Rp 31.3 million</td><td class="num">down ~24%</td></tr>',
     '<tr><td>Ethereum (ETH)</td><td class="num">about $1,676</td><td class="num">about Rp 30.8 million</td><td class="num">down ~24%</td></tr>', 1),
    ("* Rupiah equivalents use the Bank Indonesia mid rate of 1 December 2026 (Rp 18,392 per USD). Bitcoin traded in a range of $57,900–$61,300 and Ethereum in a range of $1,618–$1,716 during 1 December 2026 (Binance via Finnhub).",
     "* Rupiah equivalents use the Bank Indonesia mid rate (Rp 18,392 per USD, JISDOR 1 December 2026). Bitcoin traded in a range of $59,500–$61,500 during 2 December 2026 (Binance via Finnhub); Ethereum around $1,676.", 1),
    ("<p>Bitcoin is trying to stabilise around $60,000 after falling about 22% over the past month — its worst month of 2026 (CoinMarketCap, 1 December 2026). Ethereum is down about 24% over the same period.</p>",
     "<p>Bitcoin is trying to stabilise around $60,000 after falling about 23% over the past month — its worst month of 2026 (FXStreet, 2 December 2026). Ethereum is down about 24% over the same period.</p>", 1),
    ("prices on this page are the 1 December 2026 reference, not live prices.",
     "prices on this page are the 2 December 2026 reference, not live prices.", 1),
    ('"Bitcoin Price Today — BTC & ETH in USD and Rupiah (Dec 1, 2026)",',
     '"Bitcoin Price Today — BTC & ETH in USD and Rupiah (Dec 2, 2026)",', 1),
    ('"Bitcoin price today: about $60,500 (Rp 1.11 billion), Ethereum about $1,700 (Rp 31.3 million). CoinGecko / CoinMarketCap, 1 December 2026.",',
     '"Bitcoin price today: about $60,200 (Rp 1.11 billion), Ethereum about $1,676 (Rp 30.8 million). CoinGecko / CoinMarketCap, 2 December 2026.",', 1),
    # ---- brent EN ----
    ("<p class=\"updated\">Data: 1 December 2026 (OilPriceAPI, 09:01 UTC; Reuters). Oil prices change every trading day.</p>",
     "<p class=\"updated\">Data: 2 December 2026 (Reuters; OilPriceAPI). Oil prices change every trading day.</p>", 1),
    ('<tr><td>Brent (ICE, world benchmark)</td><td class="num">$91.53</td><td class="num">about Rp 1.68 million</td></tr>',
     '<tr><td>Brent (ICE, world benchmark)</td><td class="num">$94.79</td><td class="num">about Rp 1.74 million</td></tr>', 1),
    ("* Rupiah equivalent uses the Bank Indonesia mid rate of 1 December 2026 (Rp 18,392 per USD). One barrel of oil = 159 litres, so the price above is about Rp 10,580 per litre of crude oil.",
     "* Rupiah equivalent uses the Bank Indonesia mid rate (Rp 18,392 per USD, JISDOR 1 December 2026). One barrel of oil = 159 litres, so the price above is about Rp 10,960 per litre of crude oil.", 1),
    ("<p>Brent rose about 2% on 1 December 2026 and traded in a range of $90.47–$92.64 per barrel, as Middle East disruptions countered concerns about a supply glut (Reuters, 1 December 2026).</p>",
     "<p>Brent rose about 5% on 1 December 2026 to $94.79 a barrel and held near $95 on 2 December 2026, after attacks on tankers in the Persian Gulf (Reuters, 2 December 2026).</p>", 1),
    ("the price on this page is the 1 December 2026 reference, not a live price.",
     "the price on this page is the 2 December 2026 reference, not a live price.", 1),
    ('"World Oil Price Today — Brent per Barrel in USD & Rupiah (Dec 1, 2026)",',
     '"World Oil Price Today — Brent per Barrel in USD & Rupiah (Dec 2, 2026)",', 1),
    ('"World oil price today: Brent $91.53 per barrel (about Rp 1.68 million). OilPriceAPI & Reuters, 1 December 2026.",',
     '"World oil price today: Brent $94.79 per barrel (about Rp 1.74 million). OilPriceAPI & Reuters, 2 December 2026.",', 1),
    # ---- sholat: helper & script ----
    ('clean = lambda k: t[k].replace(" (WIB)", "")',
     'clean = lambda k: t[k].split(" (")[0]', 1),
    ('["tabel-jakarta","tabel-lampung"]',
     '["tabel-jakarta","tabel-lampung","tabel-surabaya","tabel-bandung","tabel-medan","tabel-makassar"]', 1),
    # ---- sholat ID ----
    ('    jkt = _sholat_rows("data/sholat-jakarta-des2026.json", "tabel-jakarta", "Des")\n    lpg = _sholat_rows("data/sholat-lampung-des2026.json", "tabel-lampung", "Des")',
     '    jkt = _sholat_rows("data/sholat-jakarta-des2026.json", "tabel-jakarta", "Des")\n    lpg = _sholat_rows("data/sholat-lampung-des2026.json", "tabel-lampung", "Des")\n    sby = _sholat_rows("data/sholat-surabaya-des2026.json", "tabel-surabaya", "Des")\n    bdg = _sholat_rows("data/sholat-bandung-des2026.json", "tabel-bandung", "Des")\n    mdn = _sholat_rows("data/sholat-medan-des2026.json", "tabel-medan", "Des")\n    mks = _sholat_rows("data/sholat-makassar-des2026.json", "tabel-makassar", "Des")', 1),
    ("<p class=\"lead\">Jadwal sholat Desember 2026 untuk Jakarta dan Bandar Lampung (WIB): Subuh, Dzuhur, Ashar, Maghrib, dan Isya. Baris hari ini ditandai kuning secara otomatis.</p>",
     "<p class=\"lead\">Jadwal sholat Desember 2026 untuk 6 kota besar — Jakarta, Surabaya, Bandung, Medan, Makassar (WITA), dan Bandar Lampung: Subuh, Dzuhur, Ashar, Maghrib, dan Isya. Baris hari ini ditandai kuning secara otomatis.</p>", 1),
    ("""<h2>Bandar Lampung (WIB)</h2>
<table class="data" id="tabel-lampung">
<tr><th>Tanggal</th><th>Subuh</th><th>Dzuhur</th><th>Ashar</th><th>Maghrib</th><th>Isya</th></tr>
{lpg}
</table>""",
     """<h2>Bandar Lampung (WIB)</h2>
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
</table>""", 1),
    ('<div class="note"><strong>Catatan:</strong> jadwal bulan Januari 2027 akan ditambahkan menjelang akhir Desember. Kota lain (Surabaya, Medan, Makassar, Bandung) menyusul bila halaman ini banyak dicari.</div>',
     '<div class="note"><strong>Catatan:</strong> jadwal bulan Januari 2027 akan ditambahkan menjelang akhir Desember.</div>', 1),
    ('"Jadwal Sholat Desember 2026 — Jakarta & Bandar Lampung (WIB)",',
     '"Jadwal Sholat Desember 2026 — 6 Kota Besar",', 1),
    ('"Jadwal sholat Desember 2026 Jakarta dan Bandar Lampung (WIB): Subuh, Dzuhur, Ashar, Maghrib, Isya. Metode Kemenag, 1–31 Desember 2026.",',
     '"Jadwal sholat Desember 2026 di 6 kota besar (Jakarta, Surabaya, Bandung, Medan, Makassar, Bandar Lampung): Subuh, Dzuhur, Ashar, Maghrib, Isya. Metode Kemenag, 1–31 Desember 2026.",', 1),
    # ---- sholat EN ----
    ('    jkt = _sholat_rows("data/sholat-jakarta-des2026.json", "tabel-jakarta", "Dec")\n    lpg = _sholat_rows("data/sholat-lampung-des2026.json", "tabel-lampung", "Dec")',
     '    jkt = _sholat_rows("data/sholat-jakarta-des2026.json", "tabel-jakarta", "Dec")\n    lpg = _sholat_rows("data/sholat-lampung-des2026.json", "tabel-lampung", "Dec")\n    sby = _sholat_rows("data/sholat-surabaya-des2026.json", "tabel-surabaya", "Dec")\n    bdg = _sholat_rows("data/sholat-bandung-des2026.json", "tabel-bandung", "Dec")\n    mdn = _sholat_rows("data/sholat-medan-des2026.json", "tabel-medan", "Dec")\n    mks = _sholat_rows("data/sholat-makassar-des2026.json", "tabel-makassar", "Dec")', 1),
    ("<p class=\"lead\">Indonesia prayer times for December 2026 in Jakarta and Bandar Lampung (Western Indonesian Time, WIB): Fajr, Dhuhr, Asr, Maghrib, and Isha. Today's row is highlighted in yellow automatically.</p>",
     "<p class=\"lead\">Indonesia prayer times for December 2026 in 6 major cities — Jakarta, Surabaya, Bandung, Medan, Makassar, and Bandar Lampung (WIB, except Makassar in WITA): Fajr, Dhuhr, Asr, Maghrib, and Isha. Today's row is highlighted in yellow automatically.</p>", 1),
    ("""<h2>Bandar Lampung (WIB)</h2>
<table class="data" id="tabel-lampung">
<tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
{lpg}
</table>""",
     """<h2>Bandar Lampung (WIB)</h2>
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
</table>""", 1),
    ('<div class="note"><strong>Note:</strong> the January 2027 timetable will be added towards the end of December. More cities (Surabaya, Medan, Makassar, Bandung) will follow if this page is popular.</div>',
     '<div class="note"><strong>Note:</strong> the January 2027 timetable will be added towards the end of December.</div>', 1),
    ('"Indonesia Prayer Times December 2026 — Jakarta & Bandar Lampung (WIB)",',
     '"Indonesia Prayer Times December 2026 — 6 Major Cities",', 1),
    ('"Indonesia prayer times December 2026 in Jakarta and Bandar Lampung (WIB): Fajr, Dhuhr, Asr, Maghrib, Isha. Kemenag method, 1–31 December 2026.",',
     '"Indonesia prayer times December 2026 in 6 major cities (Jakarta, Surabaya, Bandung, Medan, Makassar, Bandar Lampung): Fajr, Dhuhr, Asr, Maghrib, Isha. Kemenag method, 1–31 December 2026.",', 1),
]

failed = []
for old, new, want in pairs:
    n = src.count(old)
    if n != want:
        failed.append((n, want, old[:70]))
    else:
        src = src.replace(old, new)

if failed:
    print("GAGAL — jumlah tidak cocok:")
    for n, want, s in failed:
        print(f"  found={n} want={want} :: {s!r}")
    sys.exit(1)

open(PATH, "w", encoding="utf-8").write(src)
print(f"OK: {len(pairs)} penggantian diterapkan ke {PATH}")
