import streamlit as st

st.set_page_config(
    page_title="WONDHO | Katalog Harga",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Data dipertahankan sesuai daftar harga pada file Excel pengguna.
DATA = [
    ("Piring Ceper", 550, "Peralatan makan"),
    ("Piring Ceper Tanggung", 500, "Peralatan makan"),
    ("Piring Cekung Besar", 550, "Peralatan makan"),
    ("Piring Cekung Tanggung", 500, "Peralatan makan"),
    ("Piring Es Keramik", 500, "Peralatan makan"),
    ("Piring Snack", 500, "Peralatan makan"),
    ("Piring Kotak", 500, "Peralatan makan"),
    ("Mangkok sub", 450, "Peralatan makan"),
    ("Mangkok soto", 650, "Peralatan makan"),
    ("Mangkok Bakso/laksa", 750, "Peralatan makan"),
    ("Mangkok Sukiyaki + Lepek", 950, "Peralatan makan"),
    ("Gelas Sofdring", 450, "Gelas dan cangkir"),
    ("Gelas Koktail", 500, "Gelas dan cangkir"),
    ("Gelas Tea", 500, "Gelas dan cangkir"),
    ("Gelas Goblet", 1100, "Gelas dan cangkir"),
    ("Cangkir + Lepek", 1000, "Gelas dan cangkir"),
    ("Sendok Besar", 250, "Alat makan"),
    ("Sendok Kecil", 225, "Alat makan"),
    ("Sendok Bebek", 225, "Alat makan"),
    ("Garpu", 250, "Alat makan"),
    ("Entong Nasi", 4000, "Peralatan saji"),
    ("Entong Sup", 4000, "Peralatan saji"),
    ("Entong Sayur", 3500, "Peralatan saji"),
    ("Capit", 3500, "Peralatan saji"),
    ("Entong Koktail", 4500, "Peralatan saji"),
    ("Tempat Koktail", 35000, "Peralatan saji"),
    ("Pemanas Besar", 35000, "Pemanas makanan"),
    ("Pemanas Tanggung", 30000, "Pemanas makanan"),
    ("Pemanas Kecil", 25000, "Pemanas makanan"),
    ("Pemanas Kuningan", 80000, "Pemanas makanan"),
    ("Pemanas VIB", 35000, "Pemanas makanan"),
    ("Pemanas Roltop Kecil", 55000, "Pemanas makanan"),
    ("Pemanas Roltop Besar", 65000, "Pemanas makanan"),
    ("Kontainer", 12000, "Perlengkapan lainnya"),
    ("Nampan Snack", 5500, "Perlengkapan lainnya"),
    ("Bungkus Kursi + Pita", 5000, "Perlengkapan lainnya"),
    ("Meja Bulat + Taplak", 35000, "Meja dan perlengkapan"),
    ("Meja Kotak + Taplak", 30000, "Meja dan perlengkapan"),
    ("Pondokan + 2 meja", 150000, "Meja dan perlengkapan"),
    ("Dispenser", 60000, "Perlengkapan lainnya"),
    ("Toples", 30000, "Perlengkapan lainnya"),
]

ICONS = {
    "Semua kategori": "✦",
    "Peralatan makan": "🍽️",
    "Gelas dan cangkir": "🥂",
    "Alat makan": "🥄",
    "Peralatan saji": "🍴",
    "Pemanas makanan": "♨️",
    "Meja dan perlengkapan": "🪑",
    "Perlengkapan lainnya": "✨",
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');
:root { --forest:#173b32; --forest2:#245445; --gold:#c9a45c; --cream:#f7f4ec; --ink:#20352e; }
.stApp { background: #f7f6f1; color: var(--ink); }
.main .block-container { max-width: 1240px; padding-top: 1.4rem; padding-bottom: 3rem; }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.hero { position:relative; overflow:hidden; background:linear-gradient(120deg,#14372e 0%,#245746 62%,#326b53 100%); border-radius:26px; padding:36px 40px 32px; color:#fff; margin-bottom:24px; box-shadow:0 16px 38px rgba(23,59,50,.16); }
.hero:after { content:'W'; position:absolute; right:34px; top:-66px; font-family:'Playfair Display',serif; font-size:260px; line-height:1; color:rgba(255,255,255,.055); font-weight:800; pointer-events:none; }
.eyebrow { color:#e0c58e; font-size:11px; font-weight:800; letter-spacing:3px; text-transform:uppercase; margin-bottom:10px; }
.brand { font-family:'Playfair Display',serif; font-size:clamp(38px,5vw,58px); font-weight:800; line-height:1.05; letter-spacing:1px; margin:0; color:#fff; }
.hero-sub { color:#e6eee8; font-size:15px; margin-top:9px; }
.gold-line { width:64px; height:3px; border-radius:4px; background:var(--gold); margin:19px 0 17px; }
.contact { color:#e8eee9; font-size:12px; line-height:1.9; }
.hero-tag { display:inline-block; margin-top:17px; padding:7px 13px; border:1px solid rgba(226,203,151,.48); color:#f0d9a8; border-radius:30px; font-size:11px; letter-spacing:1px; font-weight:700; }
.section-kicker { color:#a1844d; font-size:10px; letter-spacing:2.2px; font-weight:800; text-transform:uppercase; margin:0 0 4px; }
.section-title { font-family:'Playfair Display',serif; font-size:27px; color:#1c3e32; font-weight:700; margin:0 0 4px; }
.section-note { color:#77847d; font-size:13px; margin-bottom:17px; }
.stat-card { background:#fff; border:1px solid #e9e6dc; border-radius:16px; padding:15px 17px; min-height:85px; box-shadow:0 4px 14px rgba(34,54,44,.035); }
.stat-label { color:#78847c; font-size:11px; font-weight:700; letter-spacing:.7px; text-transform:uppercase; }
.stat-value { color:#1c4638; font-size:23px; font-weight:800; margin-top:5px; }
.item-card { background:#fff; border:1px solid #e9e7df; border-radius:15px; padding:15px 16px 14px; min-height:112px; box-shadow:0 4px 13px rgba(34,54,44,.035); transition:all .18s ease; }
.item-card:hover { border-color:#c9a45c; transform:translateY(-2px); box-shadow:0 9px 20px rgba(34,54,44,.08); }
.item-top { display:flex; align-items:center; justify-content:space-between; gap:8px; }
.item-number { color:#a4aaa4; font-size:10px; font-weight:700; letter-spacing:1px; }
.item-icon { background:#f3f1e9; border-radius:10px; width:31px; height:31px; display:flex; align-items:center; justify-content:center; font-size:16px; }
.item-name { color:#263b32; font-size:13px; font-weight:700; line-height:1.4; margin:11px 0 9px; min-height:18px; }
.item-price { color:#1c5943; font-size:17px; font-weight:800; }
.item-unit { color:#89938c; font-size:10px; margin-left:4px; font-weight:500; }
.category-pill { display:inline-block; color:#7a6844; background:#f7f2e6; border-radius:20px; padding:5px 10px; font-size:10px; font-weight:700; }
.footer { margin-top:30px; padding:19px 22px; border-radius:16px; background:#173b32; color:#e8eee9; text-align:center; font-size:12px; }
.footer strong { color:#e0c58e; letter-spacing:1px; }
div[data-testid="stTextInput"] input { border-radius:12px; border:1px solid #deded4; background:#fff; padding:12px 14px; }
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div { border-radius:12px; border-color:#deded4; background:#fff; }
.stCaption { color:#7d8981; }
@media (max-width: 700px) { .hero { padding:27px 23px; border-radius:20px; } .hero:after { right:4px; font-size:170px; } .main .block-container { padding-left:1rem; padding-right:1rem; } }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="eyebrow">Rental • Event • Celebration</div>
  <h1 class="brand">WONDHO</h1>
  <div class="hero-sub">Persewaan Alat-Alat Pesta</div>
  <div class="gold-line"></div>
  <div class="contact">📍 Jl. Ringen Telu RT 09 RW 01 (Depan Pabrik ALDAS)<br>☎ 024 76631539 &nbsp; · &nbsp; WhatsApp 085105304020</div>
  <div class="hero-tag">MELENGKAPI SETIAP MOMEN ISTIMEWA</div>
</div>
""", unsafe_allow_html=True)

categories = ["Semua kategori"] + list(dict.fromkeys(row[2] for row in DATA))

st.markdown('<div class="section-kicker">Katalog resmi</div><div class="section-title">Daftar Harga</div><div class="section-note">Temukan perlengkapan pesta yang Anda butuhkan.</div>', unsafe_allow_html=True)

m1, m2 = st.columns(2)
with m1:
    st.markdown(f'<div class="stat-card"><div class="stat-label">Pilihan perlengkapan</div><div class="stat-value">{len(DATA)} <span style="font-size:13px;font-weight:600;color:#849087">jenis barang</span></div></div>', unsafe_allow_html=True)
with m2:
    st.markdown(f'<div class="stat-card"><div class="stat-label">Kategori tersedia</div><div class="stat-value">{len(categories)-1} <span style="font-size:13px;font-weight:600;color:#849087">kategori</span></div></div>', unsafe_allow_html=True)

st.write("")
search_col, category_col = st.columns([1.5, 1])
with search_col:
    search = st.text_input("🔎  Cari perlengkapan", placeholder="Contoh: piring, gelas, pemanas...", label_visibility="collapsed")
with category_col:
    selected_category = st.selectbox("Kategori", categories, format_func=lambda x: f"{ICONS.get(x, '•')}  {x}", label_visibility="collapsed")

filtered = [row for row in DATA if (selected_category == "Semua kategori" or row[2] == selected_category) and search.casefold() in row[0].casefold()]

st.markdown(f'<div style="display:flex;justify-content:space-between;align-items:center;margin:15px 2px 13px"><span style="font-size:12px;color:#77847d;font-weight:600">MENAMPILKAN {len(filtered)} DARI {len(DATA)} BARANG</span><span class="category-pill">{ICONS.get(selected_category, "✦")} {selected_category}</span></div>', unsafe_allow_html=True)

if filtered:
    # Kartu katalog; tidak ada input jumlah maupun perhitungan transaksi.
    cols_per_row = 3
    for start in range(0, len(filtered), cols_per_row):
        cols = st.columns(cols_per_row, gap="medium")
        for col, (name, price, category) in zip(cols, filtered[start:start + cols_per_row]):
            number = DATA.index((name, price, category)) + 1
            with col:
                st.markdown(f"""
                <div class="item-card">
                  <div class="item-top"><span class="item-number">ITEM {number:02d}</span><span class="item-icon">{ICONS.get(category, '✦')}</span></div>
                  <div class="item-name">{name}</div>
                  <div><span class="item-price">Rp {price:,.0f}</span><span class="item-unit">/ harga tertera</span></div>
                </div>
                """.replace(",", "."), unsafe_allow_html=True)
else:
    st.info("Barang tidak ditemukan. Coba kata pencarian atau kategori lain.")

st.markdown("""
<div class="footer">
  <strong>WONDHO</strong><br>
  Terima kasih telah memilih perlengkapan pesta kami.<br>
  Informasi lebih lanjut: 024 76631539 · 085105304020
</div>
""", unsafe_allow_html=True)
