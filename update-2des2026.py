#!/usr/bin/env python3
"""Update build.py: data harga 2 Des 2026 + 4 kota sholat baru.
Jalankan sekali dari ~/workspace/web-info-harian/. Setiap pasangan
(old, new) dicek jumlah kemunculannya; gagal bila tidak sesuai harapan.
"""
import sys

PATH = "build.py"
src = open(PATH, encoding="utf-8").read()

# (old, new, expected_count)
pairs = [
    # ---- footer & indeks ID ----
    ("Data per 1 Desember 2026 kecuali dinyatakan lain.",
     "Data per 2 Desember 2026 kecuali dinyatakan lain.", 1),
    ('<p class="updated">Terakhir diperbarui: 1 Desember 2026. Harga dan jadwal dapat berubah — periksa sumber resmi.</p>',
     '<p class="updated">Terakhir diperbarui: 2 Desember 2026. Harga dan jadwal dapat berubah — periksa sumber resmi.</p>', 1),
    ("semua angka di situs ini berasal dari sumber resmi per 1 Desember 2026 dan dapat berubah.",
     "angka harga harian di situs ini diperbarui 2 Desember 2026 dari sumber resmi dan dapat berubah.", 1),
    ('<span class="label">Harga Emas · 30 Nov 2026</span><span class="value">Antam Rp 2.552.000</span><span class="desc">per gram (Pegadaian). UBS Rp 2.395.000, Galeri 24 Rp 2.372.000.</span>',
     '<span class="label">Harga Emas · 2 Des 2026</span><span class="value">Antam Rp 2.535.000</span><span class="desc">per gram (Pegadaian). UBS Rp 2.384.000, Galeri 24 Rp 2.361.000.</span>', 1),
    ('<span class="label">Kurs Dollar · akhir Nov 2026</span><span class="value">Rp 18.385–18.400</span>',
     '<span class="label">Kurs Dollar · 2 Des 2026</span><span class="value">Rp 18.380–18.400</span>', 1),
    ('<span class="label">Emas Dunia · 1 Des 2026</span><span class="value">US$ 3.653 / ons</span><span class="desc">Spot XAU/USD. Per gram US$ 117,46 ≈ Rp 2.160.000.</span>',
     '<span class="label">Emas Dunia · 2 Des 2026</span><span class="value">US$ 3.600 / ons</span><span class="desc">Spot XAU/USD. Per gram US$ 115,74 ≈ Rp 2.129.000.</span>', 1),
    ('<span class="label">Bitcoin · 1 Des 2026</span><span class="value">≈ US$ 60.500</span><span class="desc">Sekitar Rp 1,11 miliar. Ethereum ≈ US$ 1.700.</span>',
     '<span class="label">Bitcoin · 2 Des 2026</span><span class="value">≈ US$ 60.200</span><span class="desc">Sekitar Rp 1,11 miliar. Ethereum ≈ US$ 1.676.</span>', 1),
    ('Jakarta &amp; Bandar Lampung, metode Kemenag. Baris hari ini ditandai otomatis.',
     '6 kota besar, metode Kemenag. Baris hari ini ditandai otomatis.', 1),
    ('<span class="label">Minyak Dunia · 1 Des 2026</span><span class="value">Brent US$ 91,53</span><span class="desc">Per barel, sekitar Rp 1,68 juta. Naik ~2% hari ini.</span>',
     '<span class="label">Minyak Dunia · 2 Des 2026</span><span class="value">Brent US$ 94,79</span><span class="desc">Per barel, sekitar Rp 1,74 juta. Naik ~5% pada 1 Des.</span>', 1),
    ('<li><a href="/jadwal-sholat.html">Jadwal sholat Desember 2026 Jakarta &amp; Bandar Lampung</a></li>',
     '<li><a href="/jadwal-sholat.html">Jadwal sholat Desember 2026 — 6 kota besar</a></li>', 1),
    # ---- emas ID ----
    ("Harga emas per gram di Indonesia — data Pegadaian per 30 November 2026.",
     "Harga emas per gram di Indonesia — data Pegadaian per 2 Desember 2026.", 1),
    ("<p class=\"updated\">Data: 30 November 2026 (Pegadaian). Harga emas berubah setiap hari.</p>",
     "<p class=\"updated\">Data: 2 Desember 2026 (Pegadaian). Harga emas berubah setiap hari.</p>", 1),
    ('<tr><td>Antam</td><td class="num">Rp 2.552.000</td></tr>',
     '<tr><td>Antam</td><td class="num">Rp 2.535.000</td></tr>', 1),
    ('<tr><td>UBS</td><td class="num">Rp 2.395.000</td></tr>',
     '<tr><td>UBS</td><td class="num">Rp 2.384.000</td></tr>', 1),
    ('<tr><td>Galeri 24</td><td class="num">Rp 2.372.000</td></tr>',
     '<tr><td>Galeri 24</td><td class="num">Rp 2.361.000</td></tr>', 1),
    ("Harga di atas adalah harga jual per gram pada 30 November 2026 menurut Pegadaian.",
     "Harga di atas adalah harga jual per gram pada 2 Desember 2026 menurut Pegadaian.", 1),
    ('"Harga Emas Hari Ini — Antam, UBS, Galeri 24 per Gram (30 Nov 2026)",',
     '"Harga Emas Hari Ini — Antam, UBS, Galeri 24 per Gram (2 Des 2026)",', 1),
    ("Harga emas hari ini per gram: Antam Rp 2.552.000, UBS Rp 2.395.000, Galeri 24 Rp 2.372.000 (Pegadaian, 30 November 2026).",
     "Harga emas hari ini per gram: Antam Rp 2.535.000, UBS Rp 2.384.000, Galeri 24 Rp 2.361.000 (Pegadaian, 2 Desember 2026).", 1),
    # ---- kurs ID ----
    ("<p class=\"updated\">Data: akhir November 2026. Kurs berfluktuasi setiap hari.</p>",
     "<p class=\"updated\">Data: 2 Desember 2026. Kurs berfluktuasi setiap hari.</p>", 1),
    ("Kurs dollar hari ini: sekitar Rp 18.385 – Rp 18.400 per 1 dollar AS.",
     "Kurs dollar hari ini: sekitar Rp 18.380 – Rp 18.400 per 1 dollar AS.", 1),
    ("Kalkulator ini memakai angka acuan 1 Desember 2026 dan bukan kurs real-time.",
     "Kalkulator ini memakai angka acuan 2 Desember 2026 dan bukan kurs real-time.", 1),
    ("Rupiah terhadap dollar AS bergerak di kisaran Rp 18.385–18.400 pada akhir November 2026.",
     "Rupiah terhadap dollar AS bergerak di kisaran Rp 18.380–18.400 pada 2 Desember 2026.", 1),
    ("angka di halaman ini adalah kisaran akhir November 2026, bukan kurs real-time.",
     "angka di halaman ini adalah kisaran 2 Desember 2026, bukan kurs real-time.", 1),
    ("Kurs dollar hari ini: sekitar Rp 18.385–18.400 per USD (akhir November 2026).",
     "Kurs dollar hari ini: sekitar Rp 18.380–18.400 per USD (2 Desember 2026).", 1),
    # ---- emas dunia ID ----
    ("<p class=\"updated\">Data: 1 Desember 2026, pukul 04:12 waktu New York (GoldPrice.com).",
     "<p class=\"updated\">Data: 2 Desember 2026 (GoldPrice.com).", 1),
    ('<tr><td>1 troy ons (31,1035 gram)</td><td class="num">US$ 3.653,33</td><td class="num">sekitar Rp 67,2 juta</td></tr>',
     '<tr><td>1 troy ons (31,1035 gram)</td><td class="num">US$ 3.600</td><td class="num">sekitar Rp 66,2 juta</td></tr>', 1),
    ('<tr><td>1 gram</td><td class="num">US$ 117,46</td><td class="num">sekitar Rp 2.160.000</td></tr>',
     '<tr><td>1 gram</td><td class="num">US$ 115,74</td><td class="num">sekitar Rp 2.129.000</td></tr>', 1),
    ('<tr><td>1 kilogram</td><td class="num">US$ 117.457</td><td class="num">sekitar Rp 2,16 miliar</td></tr>',
     '<tr><td>1 kilogram</td><td class="num">US$ 115.743</td><td class="num">sekitar Rp 2,13 miliar</td></tr>', 1),
    ("* Setara rupiah dihitung dari harga dollar di atas dengan kurs tengah Bank Indonesia 1 Desember 2026 (Rp 18.392 per USD).",
     "* Setara rupiah dihitung dari harga dollar di atas dengan kurs tengah Bank Indonesia (Rp 18.392 per USD, JISDOR 1 Desember 2026).", 1),
    ("<p>Sepanjang 1 Desember 2026 harga emas dunia bergerak di kisaran US$ 3.587–3.657 per troy ons (SilverTrade, data pasar 1 Desember 2026), relatif stabil terhadap penutupan LBMA sebelumnya (GoldPrice.com).</p>",
     "<p>Pada 2 Desember 2026 harga emas dunia berada di sekitar US$ 3.600 per troy ons, turun dari US$ 3.653 pada 1 Desember 2026 (GoldPrice.com).</p>", 1),
    ('emas Antam di Indonesia</a> (Rp 2.552.000 per gram, 30 November 2026)',
     'emas Antam di Indonesia</a> (Rp 2.535.000 per gram, 2 Desember 2026)', 1),
    ("Angka di halaman ini adalah acuan 1 Desember 2026 — periksa sumber resmi (GoldPrice.com atau LBMA) untuk harga terbaru sebelum bertransaksi.",
     "Angka di halaman ini adalah acuan 2 Desember 2026 — periksa sumber resmi (GoldPrice.com atau LBMA) untuk harga terbaru sebelum bertransaksi.", 1),
    ('"Harga Emas Dunia Hari Ini — XAU/USD per Troy Ons & Gram (1 Des 2026)",',
     '"Harga Emas Dunia Hari Ini — XAU/USD per Troy Ons & Gram (2 Des 2026)",', 1),
    ("Harga emas dunia hari ini: US$ 3.653,33 per troy ons, US$ 117,46 per gram (sekitar Rp 2.160.000/gram). Spot price XAU/USD, GoldPrice.com, 1 Desember 2026.",
     "Harga emas dunia hari ini: US$ 3.600 per troy ons, US$ 115,74 per gram (sekitar Rp 2.129.000/gram). Spot price XAU/USD, GoldPrice.com, 2 Desember 2026.", 1),
    # ---- bitcoin ID ----
    ("<p class=\"updated\">Data: 1 Desember 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Harga kripto berubah setiap detik.</p>",
     "<p class=\"updated\">Data: 2 Desember 2026 (CoinGecko / CoinMarketCap; Binance via Finnhub). Harga kripto berubah setiap detik.</p>", 1),
    ('<tr><td>Bitcoin (BTC)</td><td class="num">sekitar US$ 60.500</td><td class="num">sekitar Rp 1,11 miliar</td><td class="num">turun ~22%</td></tr>',
     '<tr><td>Bitcoin (BTC)</td><td class="num">sekitar US$ 60.200</td><td class="num">sekitar Rp 1,11 miliar</td><td class="num">turun ~23%</td></tr>', 1),
    ('<tr><td>Ethereum (ETH)</td><td class="num">sekitar US$ 1.700</td><td class="num">sekitar Rp 31,3 juta</td><td class="num">turun ~24%</td></tr>',
     '<tr><td>Ethereum (ETH)</td><td class="num">sekitar US$ 1.676</td><td class="num">sekitar Rp 30,8 juta</td><td class="num">turun ~24%</td></tr>', 1),
    ("* Setara rupiah dihitung dengan kurs tengah Bank Indonesia 1 Desember 2026 (Rp 18.392 per USD). Bitcoin bergerak di kisaran US$ 57.900–61.300 dan Ethereum di kisaran US$ 1.618–1.716 sepanjang 1 Desember 2026 (Binance via Finnhub).",
     "* Setara rupiah dihitung dengan kurs tengah Bank Indonesia (Rp 18.392 per USD, JISDOR 1 Desember 2026). Bitcoin bergerak di kisaran US$ 59.500–61.500 sepanjang 2 Desember 2026 (Binance via Finnhub); Ethereum sekitar US$ 1.676.", 1),
    ("<p>Bitcoin berusaha stabil di sekitar US$ 60.000 setelah jatuh sekitar 22% dalam sebulan terakhir — bulan terburuknya di 2026 (CoinMarketCap, 1 Desember 2026). Ethereum juga melemah sekitar 24% dalam sebulan terakhir.</p>",
     "<p>Bitcoin berusaha stabil di sekitar US$ 60.000 setelah jatuh sekitar 23% dalam sebulan terakhir — bulan terburuknya di 2026 (FXStreet, 2 Desember 2026). Ethereum juga melemah sekitar 24% dalam sebulan terakhir.</p>", 1),
    ("harga di halaman ini adalah acuan 1 Desember 2026, bukan harga real-time. Periksa harga terbaru di CoinGecko atau CoinMarketCap sebelum bertransaksi.",
     "harga di halaman ini adalah acuan 2 Desember 2026, bukan harga real-time. Periksa harga terbaru di CoinGecko atau CoinMarketCap sebelum bertransaksi.", 1),
    ("Harga Bitcoin hari ini: sekitar US$ 60.500 (Rp 1,11 miliar), Ethereum sekitar US$ 1.700 (Rp 31,3 juta). CoinGecko / CoinMarketCap, 1 Desember 2026.",
     "Harga Bitcoin hari ini: sekitar US$ 60.200 (Rp 1,11 miliar), Ethereum sekitar US$ 1.676 (Rp 30,8 juta). CoinGecko / CoinMarketCap, 2 Desember 2026.", 1),
    # ---- minyak ID ----
    ("<p class=\"updated\">Data: 1 Desember 2026 (OilPriceAPI, 09:01 UTC; Reuters). Harga minyak berubah setiap hari perdagangan.</p>",
     "<p class=\"updated\">Data: 2 Desember 2026 (Reuters; OilPriceAPI). Harga minyak berubah setiap hari perdagangan.</p>", 1),
    ('<tr><td>Brent (ICE, patokan dunia)</td><td class="num">US$ 91,53</td><td class="num">sekitar Rp 1,68 juta</td></tr>',
     '<tr><td>Brent (ICE, patokan dunia)</td><td class="num">US$ 94,79</td><td class="num">sekitar Rp 1,74 juta</td></tr>', 1),
    ("* Setara rupiah dihitung dengan kurs tengah Bank Indonesia 1 Desember 2026 (Rp 18.392 per USD). Satu barel minyak = 159 liter, jadi harga di atas setara sekitar Rp 10.580 per liter minyak mentah.",
     "* Setara rupiah dihitung dengan kurs tengah Bank Indonesia (Rp 18.392 per USD, JISDOR 1 Desember 2026). Satu barel minyak = 159 liter, jadi harga di atas setara sekitar Rp 10.960 per liter minyak mentah.", 1),
    ("<p>Minyak Brent naik sekitar 2% pada 1 Desember 2026 dan bergerak di kisaran US$ 90,47–92,64 per barel, setelah gangguan di Timur Tengah mengimbangi kekhawatiran kelebihan pasokan (Reuters, 1 Desember 2026).</p>",
     "<p>Minyak Brent naik sekitar 5% pada 1 Desember 2026 menjadi US$ 94,79 per barel dan bertahan di dekat US$ 95 pada 2 Desember 2026, setelah serangan terhadap kapal tanker di Teluk Persia (Reuters, 2 Desember 2026).</p>", 1),
    ("harga di halaman ini adalah acuan 1 Desember 2026, bukan harga real-time. Periksa sumber resmi (OilPriceAPI atau Reuters) untuk harga terbaru.",
     "harga di halaman ini adalah acuan 2 Desember 2026, bukan harga real-time. Periksa sumber resmi (OilPriceAPI atau Reuters) untuk harga terbaru.", 1),
    ('"Harga Minyak Dunia Hari Ini — Brent per Barel dalam USD & Rupiah (1 Des 2026)",',
     '"Harga Minyak Dunia Hari Ini — Brent per Barel dalam USD & Rupiah (2 Des 2026)",', 1),
    ("Harga minyak dunia hari ini: Brent US$ 91,53 per barel (sekitar Rp 1,68 juta). OilPriceAPI & Reuters, 1 Desember 2026.",
     "Harga minyak dunia hari ini: Brent US$ 94,79 per barel (sekitar Rp 1,74 juta). OilPriceAPI & Reuters, 2 Desember 2026.", 1),
    # ---- konstanta kurs ----
    ("RATE_LO, RATE_HI = 18385, 18400  # Rp per USD, akhir Nov 2026",
     "RATE_LO, RATE_HI = 18380, 18400  # Rp per USD, 2 Des 2026", 1),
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
