"""Look & feel: colour palettes, CSS styling, logo and illustrations.

>>> TO CHANGE THE COLOURS: set ACTIVE_PALETTE below to another palette name,
>>> or edit the hex codes inside a palette. Everything in the app updates.
"""

ACTIVE_PALETTE = "olive_rust"

PALETTES = {
    # 0. Olive, Sand & Rust: matches the Pehchan logo (light, flat)  <- ACTIVE
    "olive_rust": dict(
        mode="light", flat=True,
        bg="#EFE8D8", bg2="#E8DFCB", surface="#FBF7EE", primary="#56653A", primary2="#414E2A",
        accent="#B4501F", text="#282C1E", muted="#6C6A56", border="rgba(40,44,30,0.13)",
        good="#5E7A34", bad="#B4501F", warn="#D9781A", screen="#282C1E", frame="#3A3F2E",
        deep="#282C1E", cream="#ECDECB", sage="#9A9F6A", orange="#D9781A",
    ),
    # 1. Deep emerald + gold (dark, glowing)
    "emerald_gold": dict(
        bg="#071A16", bg2="#0C2A23", surface="#0F3029", primary="#22C59B", primary2="#0B8A6A",
        accent="#F4C152", text="#ECF7F3", muted="#93B5AA", border="rgba(255,255,255,0.09)",
        good="#3EE0A1", bad="#FF6B7A", warn="#F4C152",
    ),
    # 2. Chai & Ink: warm cream paper, ink text, terracotta (light, flat)
    "chai_ink": dict(
        mode="light", flat=True,
        bg="#F4EDE2", bg2="#EFE6D8", surface="#FFFCF7", primary="#C0532F", primary2="#9C3F1F",
        accent="#2E6B57", text="#211C17", muted="#6F6458", border="rgba(33,28,23,0.12)",
        good="#2E8B57", bad="#C0392B", warn="#C98A1B", screen="#211C17", frame="#3A322A",
    ),
    # 3. Truck Art: Pakistani truck-art blues, reds and yellows (dark, flat)
    "truck_art": dict(
        flat=True,
        bg="#0E2345", bg2="#0B1C38", surface="#163A6B", primary="#E63946", primary2="#B8222E",
        accent="#FFC93C", text="#FFF6E5", muted="#A9BAD6", border="rgba(255,255,255,0.14)",
        good="#2BB673", bad="#FF5A5F", warn="#FFC93C",
    ),
    # 4. Newsprint: black & white editorial with one red accent (light, flat)
    "newsprint": dict(
        mode="light", flat=True,
        bg="#F7F6F2", bg2="#F1EFE9", surface="#FFFFFF", primary="#111111", primary2="#000000",
        accent="#E4472B", text="#111111", muted="#5E5E5A", border="rgba(17,17,17,0.14)",
        good="#1E8E4E", bad="#E4472B", warn="#B7791F", screen="#111111", frame="#2A2A2A",
    ),
    # 5. Olive & Sand: earthy, calm (light, flat)
    "olive_sand": dict(
        mode="light", flat=True,
        bg="#ECE6D6", bg2="#E6DFCC", surface="#F9F6EE", primary="#566B3B", primary2="#3F5129",
        accent="#C2862B", text="#23271D", muted="#6A6D5C", border="rgba(35,39,29,0.13)",
        good="#4D7C2F", bad="#B5452F", warn="#C2862B", screen="#23271D", frame="#3B3F33",
    ),
    # 6. Navy & Mustard: classic, confident (dark, flat)
    "navy_mustard": dict(
        flat=True,
        bg="#0F1B2D", bg2="#0C1626", surface="#182A43", primary="#E0A030", primary2="#C08419",
        accent="#86C1C6", text="#F3EFE4", muted="#9DABBE", border="rgba(255,255,255,0.11)",
        good="#5CC08A", bad="#E86A5A", warn="#E0A030",
    ),
}

import os as _os
ACTIVE_PALETTE = _os.environ.get("PEHCHAAN_PALETTE", ACTIVE_PALETTE)
P = PALETTES[ACTIVE_PALETTE]

# Colour of each banknote card (inspired by the real note colours)
NOTE_COLORS = {
    10: ("#4E8B3A", "#2C5A20"), 20: ("#D98236", "#9A4F14"), 50: ("#8A5CC2", "#5B3591"),
    100: ("#D04848", "#8E2323"), 500: ("#2F8F6B", "#195C42"), 1000: ("#3A6FC4", "#1F4486"),
    5000: ("#C9A13B", "#8C6A17"),
}


def css(lang):
    urdu = lang == "ur"
    body_font = "'Noto Nastaliq Urdu', 'Plus Jakarta Sans', sans-serif" if urdu else "'Plus Jakarta Sans', sans-serif"
    direction = "rtl" if urdu else "ltr"
    align = "right" if urdu else "left"
    lh = "2.1" if urdu else "1.6"
    light = P.get("mode") == "light"
    flat = P.get("flat", False)
    G = "25,22,18" if light else "255,255,255"
    if flat:
        page_bg = f"linear-gradient(180deg, {P['bg']} 0%, {P['bg2']} 100%)"
    else:
        page_bg = (f"radial-gradient(900px 500px at 85% -10%, {P['primary']}22, transparent 60%),"
                   f"radial-gradient(700px 500px at -10% 30%, {P['accent']}14, transparent 60%),"
                   f"radial-gradient(800px 600px at 50% 120%, {P['primary2']}26, transparent 60%),"
                   f"linear-gradient(180deg, {P['bg']} 0%, {P['bg2']} 100%)")
    btn_bg = "var(--primary)" if flat else "linear-gradient(135deg, var(--primary), var(--primary2))"
    glow = "0 2px 0 rgba(0,0,0,.18)" if flat else f"0 10px 30px {P['primary']}55"
    glow_h = "0 3px 0 rgba(0,0,0,.22)" if flat else f"0 14px 36px {P['primary']}77"
    card_bg = P["surface"] if light else f"linear-gradient(160deg, rgba({G},0.06), rgba({G},0.015))"
    card_sh = "0 1px 2px rgba(0,0,0,.06), 0 10px 30px rgba(0,0,0,.07)" if light else "0 20px 60px rgba(0,0,0,0.35)"
    grad_text = ("color: var(--primary);" if flat else
                 "background: linear-gradient(90deg, var(--primary), var(--accent)); -webkit-background-clip:text; background-clip:text; color:transparent;")
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Noto+Nastaliq+Urdu:wght@400;600;700&display=swap');

:root {{
  --bg:{P['bg']}; --bg2:{P['bg2']}; --surface:{P['surface']}; --primary:{P['primary']}; --primary2:{P['primary2']};
  --accent:{P['accent']}; --text:{P['text']}; --muted:{P['muted']}; --border:{P['border']};
  --good:{P['good']}; --bad:{P['bad']}; --warn:{P['warn']};
}}

/* ---------- page background ---------- */
.stApp {{
  background: {page_bg};
  background-attachment: fixed;
  color: var(--text);
}}
.stApp::before {{
  content:""; position:fixed; inset:0; pointer-events:none; z-index:0;
  background-image: radial-gradient(rgba({G},0.05) 1px, transparent 1px);
  background-size: 26px 26px;
  mask-image: linear-gradient(180deg, black, transparent 75%);
}}
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {{ display:none !important; }}
.block-container {{ padding-top: 1.4rem !important; padding-bottom: 2rem !important; max-width: 1180px; }}

/* ---------- typography ---------- */
html, body, .stApp, p, span, div, label, button, input {{ font-family: {body_font}; }}
[data-testid="stMarkdownContainer"], .pc-text {{ direction:{direction}; text-align:{align}; line-height:{lh}; }}
h1,h2,h3,h4 {{ color: var(--text); font-family: {body_font}; letter-spacing: {'0' if urdu else '-0.02em'}; }}

svg, svg text {{ direction:ltr; unicode-bidi:isolate; }}
.pc-brand, .pc-brand * {{ direction:ltr !important; text-align:left !important; }}
.pc-warn-ico {{ width:150px; height:150px; border-radius:50%; margin:0 auto; display:flex; align-items:center; justify-content:center;
  background: radial-gradient(circle, {P['warn']}33, {P['warn']}0D 70%); border:2px dashed {P['warn']}88; font-size:3.6rem; font-weight:800; color:var(--warn);
  font-family:'Plus Jakarta Sans',sans-serif; animation: floaty 4s ease-in-out infinite; }}

/* ---------- top bar ---------- */
.pc-brand {{ display:flex; align-items:center; gap:14px; direction:ltr; }}
.pc-brand .name {{ font-weight:800; font-size:1.55rem; color:var(--text); line-height:1.1; letter-spacing:-0.02em; font-family:'Plus Jakarta Sans', sans-serif; }}
.pc-brand .name .ur {{ font-family:'Noto Nastaliq Urdu', serif; font-size:1.05rem; color:var(--accent); margin-left:8px; font-weight:600; }}
.pc-brand .sub {{ font-size:.78rem; color:var(--muted); letter-spacing:.14em; text-transform:uppercase; font-weight:600; font-family:'Plus Jakarta Sans', sans-serif; }}
.pc-logo {{ width:52px; height:52px; filter: drop-shadow(0 8px 22px {P['primary']}{'22' if flat else '55'}); transition: transform .4s; }}
.pc-logo:hover {{ transform: rotate(-8deg) scale(1.06); }}

/* ---------- language switch & radio pills ---------- */
[data-testid="stSegmentedControl"] button, div[data-baseweb="button-group"] button {{
  border-radius: 999px !important; border:1px solid var(--border) !important; background: rgba({G},0.04) !important;
  color: var(--muted) !important; font-weight:600 !important;
}}
[data-testid="stSegmentedControl"] button[aria-checked="true"], div[data-baseweb="button-group"] button[kind="segmented_controlActive"] {{
  background: linear-gradient(135deg, var(--primary), var(--primary2)) !important; color:#fff !important; border-color: transparent !important;
}}

/* ---------- hero ---------- */
.pc-badge {{ display:inline-flex; align-items:center; gap:8px; padding:6px 14px; border-radius:999px; font-size:.82rem; font-weight:600;
  background: {P['primary']}1A; color: var(--primary); border:1px solid {P['primary']}44; }}
.pc-badge .dot {{ width:8px; height:8px; border-radius:50%; background:var(--primary); box-shadow:0 0 0 0 {P['primary']}; animation: pulse 2s infinite; }}
@keyframes pulse {{ 0%{{box-shadow:0 0 0 0 {P['primary']}88}} 70%{{box-shadow:0 0 0 10px transparent}} 100%{{box-shadow:0 0 0 0 transparent}} }}
.pc-hero-title {{ font-size: {'2.9rem' if urdu else '3.6rem'}; font-weight:800; line-height:{'1.9' if urdu else '1.05'}; margin:18px 0 14px; color:var(--text); }}
.pc-hero-title .grad {{ {grad_text} }}
.pc-hero-sub {{ color: var(--muted); font-size:1.08rem; max-width: 560px; }}
.pc-stats {{ display:flex; gap:28px; margin-top:26px; flex-wrap:wrap; }}
.pc-stat .v {{ font-size:1.7rem; font-weight:800; color:var(--text); font-family:'Plus Jakarta Sans',sans-serif; }}
.pc-stat .l {{ font-size:.82rem; color:var(--muted); }}
.pc-float {{ animation: floaty 6s ease-in-out infinite; }}
.pc-float2 {{ animation: floaty 7s ease-in-out infinite reverse; }}
@keyframes floaty {{ 0%,100%{{transform:translateY(0)}} 50%{{transform:translateY(-10px)}} }}
.pc-scan {{ animation: scan 2.8s ease-in-out infinite; }}
@keyframes scan {{ 0%,100%{{transform:translateY(0)}} 50%{{transform:translateY(118px)}} }}
.pc-wave {{ animation: wave 1.6s ease-in-out infinite; transform-origin:center; }}
@keyframes wave {{ 0%,100%{{opacity:.35}} 50%{{opacity:1}} }}

/* ---------- section titles ---------- */
.pc-section {{ text-align:center; margin: 46px 0 18px; }}
.pc-section h2 {{ font-size:{'1.8rem' if urdu else '2rem'}; font-weight:800; margin:0; text-align:center; }}
.pc-section p {{ color:var(--muted); margin:6px 0 0; text-align:center; }}

/* ---------- glass cards (containers with key card_*) ---------- */
[class*="st-key-card_"] {{
  background: {card_bg} !important;
  border: 1px solid var(--border) !important; border-radius: 26px !important; padding: 26px 26px 22px !important;
  box-shadow: {card_sh};
  transition: transform .35s cubic-bezier(.2,.8,.2,1), box-shadow .35s, border-color .35s;
  position: relative; overflow:hidden;
}}
[class*="st-key-card_"]:hover {{ transform: translateY(-6px); border-color: {P['primary']}66 !important; box-shadow: {card_sh}, 0 0 0 1px {P['primary']}33; }}
.pc-card-art {{ border-radius:18px; background: radial-gradient(circle at 30% 20%, {P['primary']}2A, transparent 60%), var(--surface); border:1px solid var(--border); display:flex; justify-content:center; padding:10px 0; }}
.pc-card-title {{ font-size:1.5rem; font-weight:800; margin:18px 0 4px; color:var(--text); }}
.pc-card-desc {{ color:var(--muted); font-size:.98rem; min-height: 3.2em; }}
.pc-tag {{ display:inline-block; font-size:.78rem; font-weight:700; padding:4px 12px; border-radius:999px; background:{P['accent']}1F; color:var(--accent); border:1px solid {P['accent']}44; margin-top:6px; }}

/* ---------- buttons ---------- */
.stButton > button {{
  border-radius: 14px !important; padding: .65rem 1.2rem !important; font-weight: 700 !important;
  border: 1px solid var(--border) !important; background: rgba({G},0.05) !important; color: var(--text) !important;
  transition: all .25s !important;
}}
.stButton > button:hover {{ border-color: var(--primary) !important; color: var(--primary) !important; transform: translateY(-1px); }}
[class*="st-key-open_"] button, [class*="st-key-go_"] button {{
  width:100%; background: {btn_bg} !important; color:#fff !important; border:none !important;
  padding: .85rem 1.2rem !important; font-size:1.02rem !important; box-shadow: {glow};
}}
[class*="st-key-open_"] button:hover, [class*="st-key-go_"] button:hover {{ color:#fff !important; filter: brightness(1.08); transform: translateY(-2px); box-shadow: {glow_h}; }}
[class*="st-key-home_"] button {{ background: rgba({G},0.04) !important; border-radius:999px !important; }}

/* ---------- steps ---------- */
.pc-step {{ background: rgba({G},0.03); border:1px solid var(--border); border-radius:22px; padding:22px; height:100%; }}
.pc-step .num {{ width:44px; height:44px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-weight:800;
  background: {btn_bg}; color:#fff; font-family:'Plus Jakarta Sans',sans-serif; box-shadow:{glow}; }}
.pc-step h4 {{ margin:14px 0 4px; font-size:1.12rem; }}
.pc-step p {{ color:var(--muted); margin:0; font-size:.95rem; }}

/* ---------- tool page header ---------- */
.pc-page-head {{ display:flex; align-items:center; gap:18px; margin: 10px 0 8px; }}
.pc-page-head .ico {{ width:64px; height:64px; border-radius:20px; display:flex; align-items:center; justify-content:center;
  background: linear-gradient(135deg, {P['primary']}33, {P['accent']}22); border:1px solid var(--border); flex-shrink:0; }}
.pc-page-head h1 {{ margin:0; font-size:{'2rem' if urdu else '2.3rem'}; font-weight:800; line-height:{'1.8' if urdu else '1.2'}; }}
.pc-page-head p {{ margin:2px 0 0; color:var(--muted); }}

/* ---------- panels & results ---------- */
[class*="st-key-panel_"] {{ background: rgba({G},0.035) !important; border:1px solid var(--border) !important; border-radius:24px !important; padding:22px !important; }}
.pc-label {{ font-size:.8rem; letter-spacing:.12em; text-transform:uppercase; color:var(--muted); font-weight:700; margin-bottom:10px; }}
.pc-empty {{ text-align:center; color:var(--muted); padding: 26px 10px 10px; }}
.pc-verdict {{ text-align:center; padding: 8px 0 4px; }}
.pc-verdict .big {{ font-size:{'1.9rem' if urdu else '2.1rem'}; font-weight:800; margin-top:10px; }}
.pc-verdict .ex {{ color:var(--muted); font-size:.97rem; margin-top:4px; text-align:center; }}
.pc-ring {{ width:170px; height:170px; border-radius:50%; margin: 0 auto; display:flex; align-items:center; justify-content:center; position:relative; }}
.pc-ring .inner {{ width:136px; height:136px; border-radius:50%; background: var(--bg2); display:flex; flex-direction:column; align-items:center; justify-content:center; box-shadow: inset 0 0 30px rgba(0,0,0,{'.06' if light else '.4'}); }}
.pc-ring .pct {{ font-size:2.2rem; font-weight:800; font-family:'Plus Jakarta Sans',sans-serif; }}
.pc-ring .cap {{ font-size:.72rem; color:var(--muted); text-align:center; padding:0 12px; line-height:1.3; }}
.pc-bar {{ height:10px; border-radius:999px; background: rgba({G},0.07); overflow:hidden; }}
.pc-bar > span {{ display:block; height:100%; border-radius:999px; background: linear-gradient(90deg, var(--primary), var(--accent)); }}
.pc-row {{ display:flex; justify-content:space-between; font-size:.9rem; color:var(--muted); margin: 10px 0 4px; direction:ltr; }}
.pc-tip {{ display:flex; gap:10px; align-items:flex-start; color:var(--muted); font-size:.93rem; margin:8px 0; }}
.pc-tip .b {{ color: var(--accent); font-weight:800; }}

/* banknote card */
.pc-note {{ border-radius:20px; padding:22px 24px; color:#fff; position:relative; overflow:hidden; box-shadow: 0 18px 50px rgba(0,0,0,.45); direction:ltr; animation: pop .5s cubic-bezier(.2,1.4,.4,1); }}
@keyframes pop {{ from{{transform:scale(.85); opacity:0}} to{{transform:scale(1); opacity:1}} }}
.pc-note::after {{ content:""; position:absolute; right:-40px; top:-40px; width:180px; height:180px; border-radius:50%; border:22px solid rgba({G},.10); }}
.pc-note::before {{ content:""; position:absolute; left:-30px; bottom:-60px; width:160px; height:160px; border-radius:50%; background: rgba({G},.06); }}
.pc-note .top {{ display:flex; justify-content:space-between; font-size:.78rem; letter-spacing:.18em; opacity:.85; font-weight:700; }}
.pc-note .amt {{ font-size:3.6rem; font-weight:800; line-height:1.1; margin-top:16px; font-family:'Plus Jakarta Sans',sans-serif; }}
.pc-note .amt small {{ font-size:1.2rem; font-weight:700; opacity:.85; margin-right:6px; }}
.pc-note .urdu {{ font-family:'Noto Nastaliq Urdu',serif; font-size:1.3rem; text-align:right; margin-top:2px; line-height:2; }}
.pc-chip-row {{ display:flex; flex-wrap:wrap; gap:8px; direction:ltr; }}
.pc-chip {{ padding:6px 12px; border-radius:10px; font-weight:700; font-size:.85rem; color:#fff; font-family:'Plus Jakarta Sans',sans-serif; }}

/* uploader / camera / tabs */
[data-testid="stFileUploaderDropzone"] {{ background: rgba({G},0.03) !important; border: 2px dashed {P['primary']}66 !important; border-radius: 18px !important; }}
[data-testid="stFileUploaderDropzone"]:hover {{ border-color: var(--primary) !important; background: {P['primary']}0F !important; }}
.stTabs [data-baseweb="tab-list"] {{ gap:6px; background: rgba({G},0.03); padding:6px; border-radius:14px; border:1px solid var(--border); }}
.stTabs [data-baseweb="tab"] {{ border-radius:10px; padding: 8px 16px; color: var(--muted); font-weight:600; }}
.stTabs [aria-selected="true"] {{ background: {P['primary']}22 !important; color: var(--text) !important; }}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {{ display:none; }}
[data-testid="stImage"] img {{ border-radius: 16px; }}
.stAudio {{ margin-top: 6px; }}

/* results page */
.pc-metric {{ background: rgba({G},0.04); border:1px solid var(--border); border-radius:20px; padding:18px 20px; }}
.pc-metric .v {{ font-size:2rem; font-weight:800; font-family:'Plus Jakarta Sans',sans-serif; color:var(--text); }}
.pc-metric .l {{ font-size:.85rem; color:var(--muted); }}
table.pc-cm {{ border-collapse: separate; border-spacing:4px; direction:ltr; margin: 6px auto; font-family:'Plus Jakarta Sans',sans-serif; }}
table.pc-cm td, table.pc-cm th {{ text-align:center; padding:8px 10px; border-radius:8px; font-size:.85rem; min-width:46px; }}
table.pc-cm th {{ color: var(--muted); font-weight:700; }}

/* footer */
.pc-footer {{ text-align:center; color:var(--muted); font-size:.85rem; margin-top:56px; padding-top:22px; border-top:1px solid var(--border); }}

@media (max-width: 760px) {{
  .pc-hero-title {{ font-size: 2.4rem; }}
  .pc-note .amt {{ font-size: 2.8rem; }}
}}
</style>
"""


# ---------------------------------------------------------------- logo & art

def logo_svg(size=52):
    return f"""<svg class="pc-logo" width="{size}" height="{size}" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="lg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P['primary']}"/><stop offset="1" stop-color="{P['primary2']}"/></linearGradient></defs>
<rect x="2" y="2" width="60" height="60" rx="18" fill="url(#lg1)"/>
<path d="M9 33 C17 19 47 19 55 33 C47 47 17 47 9 33 Z" fill="none" stroke="#fff" stroke-width="3.6" stroke-linejoin="round"/>
<circle cx="32" cy="33" r="10" fill="{P['accent']}"/>
<path d="M27.2 33.2 l3.4 3.4 l6.4 -6.8" stroke="{P['bg']}" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M50 9 l1.6 3.6 l3.6 1.6 l-3.6 1.6 l-1.6 3.6 l-1.6 -3.6 l-3.6 -1.6 l3.6 -1.6 z" fill="#fff"/>
</svg>"""


def hero_svg():
    p, a, s, b = P["primary"], P["accent"], P.get("frame", P["surface"]), P.get("screen", P["bg"])
    glow_op = ".14" if P.get("flat") else ".45"
    return f"""<svg viewBox="0 0 460 400" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:500px;display:block;margin:auto">
<defs>
 <linearGradient id="hg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p}"/><stop offset="1" stop-color="{P['primary2']}"/></linearGradient>
 <linearGradient id="hg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2F8F6B"/><stop offset="1" stop-color="#195C42"/></linearGradient>
 <linearGradient id="hscan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p}" stop-opacity="0"/><stop offset="1" stop-color="{p}" stop-opacity=".7"/></linearGradient>
 <radialGradient id="hglow"><stop offset="0" stop-color="{p}" stop-opacity="{glow_op}"/><stop offset="1" stop-color="{p}" stop-opacity="0"/></radialGradient>
 <clipPath id="screen"><rect x="160" y="78" width="140" height="250" rx="18"/></clipPath>
</defs>
<circle cx="230" cy="205" r="180" fill="url(#hglow)"/>
<circle cx="230" cy="205" r="150" fill="none" stroke="{p}" stroke-opacity=".18" stroke-dasharray="4 8"/>
<circle cx="230" cy="205" r="118" fill="none" stroke="{a}" stroke-opacity=".14"/>
<!-- phone -->
<g class="pc-float">
 <rect x="148" y="60" width="164" height="284" rx="30" fill="{s}" stroke="rgba(255,255,255,.18)" stroke-width="2"/>
 <rect x="160" y="78" width="140" height="250" rx="18" fill="{b}"/>
 <rect x="205" y="66" width="50" height="6" rx="3" fill="rgba(255,255,255,.18)"/>
 <g clip-path="url(#screen)">
  <!-- banknote on screen -->
  <g transform="translate(172 130)">
   <rect width="116" height="62" rx="8" fill="url(#hg2)"/>
   <circle cx="88" cy="31" r="17" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3"/>
   <text x="10" y="24" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="18" fill="#fff">500</text>
   <rect x="10" y="36" width="44" height="5" rx="2.5" fill="rgba(255,255,255,.35)"/>
   <rect x="10" y="46" width="30" height="5" rx="2.5" fill="rgba(255,255,255,.25)"/>
   <path d="M0 0 h116" stroke="{a}" stroke-width="3" stroke-opacity=".0"/>
  </g>
  <!-- corner brackets -->
  <g stroke="{a}" stroke-width="3" fill="none" stroke-linecap="round">
   <path d="M166 122 v-10 h10"/><path d="M294 122 v-10 h-10"/><path d="M166 200 v10 h10"/><path d="M294 200 v10 h-10"/>
  </g>
  <rect class="pc-scan" x="160" y="96" width="140" height="22" fill="url(#hscan)"/>
  <!-- result pill -->
  <rect x="176" y="236" width="108" height="34" rx="17" fill="{p}"/>
  <text x="230" y="258" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="13" fill="#fff">Rs. 500 ✓</text>
  <g class="pc-wave" fill="{a}"><rect x="206" y="284" width="5" height="16" rx="2.5"/><rect x="215" y="279" width="5" height="26" rx="2.5"/><rect x="224" y="286" width="5" height="12" rx="2.5"/><rect x="233" y="281" width="5" height="22" rx="2.5"/><rect x="242" y="287" width="5" height="10" rx="2.5"/><rect x="251" y="283" width="5" height="18" rx="2.5"/></g>
 </g>
</g>
<!-- floating photo card: REAL -->
<g transform="translate(28 92) rotate(-8)"><g class="pc-float2">
 <rect width="118" height="96" rx="14" fill="{s}" stroke="rgba(255,255,255,.16)"/>
 <rect x="9" y="9" width="100" height="58" rx="8" fill="#1d4f6e"/>
 <circle cx="88" cy="26" r="9" fill="{a}"/>
 <path d="M9 60 l28 -26 l20 18 l14 -12 l38 28 v-1 h-100z" fill="#2e8a63"/>
 <rect x="9" y="76" width="46" height="9" rx="4.5" fill="{P['good']}"/>
 <text x="32" y="83.5" text-anchor="middle" font-size="7.5" font-weight="800" fill="{b}" font-family="Plus Jakarta Sans, sans-serif">REAL</text>
</g></g>
<!-- floating photo card: AI -->
<g transform="translate(326 222) rotate(7)"><g class="pc-float">
 <rect width="112" height="94" rx="14" fill="{s}" stroke="rgba(255,255,255,.16)"/>
 <rect x="9" y="9" width="94" height="56" rx="8" fill="#3a2a66"/>
 <path d="M30 20 l3 7 l7 3 l-7 3 l-3 7 l-3 -7 l-7 -3 l7 -3z" fill="#fff"/>
 <path d="M70 30 l2 5 l5 2 l-5 2 l-2 5 l-2 -5 l-5 -2 l5 -2z" fill="{a}"/>
 <circle cx="60" cy="52" r="4" fill="#b892ff"/>
 <rect x="9" y="74" width="40" height="9" rx="4.5" fill="{P['bad']}"/>
 <text x="29" y="81.5" text-anchor="middle" font-size="7.5" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans, sans-serif">AI</text>
</g></g>
<!-- magnifier -->
<g transform="translate(338 70)"><g class="pc-float2">
 <circle cx="30" cy="30" r="24" fill="{p}" fill-opacity=".12" stroke="{p}" stroke-width="5"/>
 <path d="M48 48 l20 20" stroke="{p}" stroke-width="9" stroke-linecap="round"/>
 <path d="M20 30 l7 7 l13 -14" stroke="{a}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</g></g>
<!-- sound bubble -->
<g transform="translate(40 268)"><g class="pc-float2">
 <rect width="96" height="50" rx="25" fill="{a}"/>
 <path d="M24 18 h6 l8 -7 v28 l-8 -7 h-6z" fill="{b}"/>
 <path d="M46 17 q6 8 0 16 M54 12 q11 13 0 26" stroke="{b}" stroke-width="3.5" fill="none" stroke-linecap="round"/>
 <circle cx="76" cy="25" r="5" fill="{b}" class="pc-wave"/>
</g></g>
<g fill="{a}"><circle cx="120" cy="60" r="3"/><circle cx="410" cy="190" r="2.5"/><circle cx="300" cy="372" r="3"/></g>
<g fill="{p}"><circle cx="96" cy="230" r="2.5"/><circle cx="420" cy="330" r="3"/></g>
</svg>"""


def ai_card_svg(h=190):
    p, a, s = P["primary"], P["accent"], P["surface"]
    return f"""<svg viewBox="0 0 320 190" height="{h}" xmlns="http://www.w3.org/2000/svg">
<g transform="translate(40 34) rotate(-6)"><g class="pc-float2">
 <rect width="130" height="112" rx="14" fill="{P['bg2']}" stroke="rgba(255,255,255,.18)"/>
 <rect x="10" y="10" width="110" height="70" rx="8" fill="#1d4f6e"/>
 <circle cx="96" cy="30" r="10" fill="{a}"/>
 <path d="M10 72 l32 -30 l22 20 l16 -14 l40 32 v0 h-110z" fill="#2e8a63"/>
 <rect x="10" y="90" width="52" height="12" rx="6" fill="{P['good']}"/>
 <text x="36" y="99.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="{P['bg']}" font-family="Plus Jakarta Sans,sans-serif">REAL</text>
</g></g>
<g transform="translate(150 44) rotate(6)"><g class="pc-float">
 <rect width="130" height="112" rx="14" fill="{P['bg2']}" stroke="rgba(255,255,255,.18)"/>
 <rect x="10" y="10" width="110" height="70" rx="8" fill="#3a2a66"/>
 <g stroke="rgba(255,255,255,.12)"><path d="M10 33 h110 M10 56 h110 M46 10 v70 M83 10 v70"/></g>
 <path d="M40 24 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4z" fill="#fff"/>
 <path d="M88 44 l3 6 l6 3 l-6 3 l-3 6 l-3 -6 l-6 -3 l6 -3z" fill="{a}"/>
 <rect x="10" y="90" width="40" height="12" rx="6" fill="{P['bad']}"/>
 <text x="30" y="99.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">AI</text>
</g></g>
<g transform="translate(128 76)">
 <circle cx="30" cy="30" r="25" fill="{p}" fill-opacity=".18" stroke="{p}" stroke-width="6"/>
 <path d="M49 49 l20 20" stroke="{p}" stroke-width="10" stroke-linecap="round"/>
 <text x="30" y="37" text-anchor="middle" font-size="20" font-weight="800" fill="{a}" font-family="Plus Jakarta Sans,sans-serif">?</text>
</g>
</svg>"""


def note_card_svg(h=190):
    p, a = P["primary"], P["accent"]
    return f"""<svg viewBox="0 0 320 190" height="{h}" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="nc1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A6FC4"/><stop offset="1" stop-color="#1F4486"/></linearGradient>
 <linearGradient id="nc2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2F8F6B"/><stop offset="1" stop-color="#195C42"/></linearGradient>
</defs>
<g transform="translate(34 40) rotate(-7)"><g class="pc-float2"><rect width="168" height="86" rx="10" fill="url(#nc1)"/>
 <circle cx="128" cy="43" r="24" fill="none" stroke="rgba(255,255,255,.3)" stroke-width="4"/>
 <text x="14" y="32" font-size="22" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">1000</text></g></g>
<g transform="translate(62 70) rotate(3)"><g class="pc-float"><rect width="168" height="86" rx="10" fill="url(#nc2)" stroke="rgba(255,255,255,.25)"/>
 <circle cx="128" cy="43" r="24" fill="none" stroke="rgba(255,255,255,.3)" stroke-width="4"/>
 <text x="14" y="32" font-size="22" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">500</text>
 <rect x="14" y="46" width="60" height="7" rx="3.5" fill="rgba(255,255,255,.35)"/><rect x="14" y="60" width="40" height="7" rx="3.5" fill="rgba(255,255,255,.25)"/></g></g>
<g transform="translate(236 60)">
 <circle cx="30" cy="34" r="30" fill="{a}"/>
 <path d="M16 26 h7 l10 -9 v34 l-10 -9 h-7z" fill="{P['bg']}"/>
 <path d="M38 24 q6 10 0 20" stroke="{P['bg']}" stroke-width="3.5" fill="none" stroke-linecap="round"/>
 <g class="pc-wave" stroke="{a}" stroke-width="3.5" fill="none" stroke-linecap="round"><path d="M70 18 q10 16 0 32"/><path d="M80 10 q16 24 0 48"/></g>
</g>
</svg>"""


def ai_icon():
    return f"""<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{P['primary']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="14" rx="3"/><path d="M3 15l5-5 4 4 3-3 6 6"/><path d="M17 1.5l.8 1.7 1.7.8-1.7.8-.8 1.7-.8-1.7-1.7-.8 1.7-.8z" fill="{P['accent']}" stroke="none"/></svg>"""


def note_icon():
    return f"""<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{P['primary']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="6" width="20" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.6" stroke="{P['accent']}"/><path d="M6 9.5v5M18 9.5v5"/></svg>"""


def chart_icon():
    return f"""<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{P['primary']}" stroke-width="2" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/><circle cx="16" cy="9" r="1.6" fill="{P['accent']}" stroke="none"/></svg>"""


def empty_svg():
    return f"""<svg width="120" height="90" viewBox="0 0 120 90" xmlns="http://www.w3.org/2000/svg" class="pc-float">
<rect x="18" y="12" width="84" height="64" rx="12" fill="none" stroke="{P['primary']}" stroke-opacity=".6" stroke-width="2.5" stroke-dasharray="6 6"/>
<circle cx="46" cy="36" r="7" fill="{P['accent']}" fill-opacity=".8"/><path d="M26 68 l22 -20 l14 12 l12 -10 l20 18" stroke="{P['primary']}" stroke-width="3" fill="none" stroke-linejoin="round"/>
</svg>"""


# ====================================================================== brand art (Pehchan logo style)
import base64 as _b64
import math as _math
import random as _random
from pathlib import Path as _Path

_ASSETS = _Path(__file__).parent / "assets"


def img_b64(name):
    p = _ASSETS / name
    if not p.exists():
        return ""
    mime = "image/png" if name.endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + _b64.b64encode(p.read_bytes()).decode()


def _c(key, fallback):
    return P.get(key, P[fallback] if fallback in P else fallback)


def ridges(cx, cy, n=7, r0=14, step=11, width=5, seed=3, colors=None, draw=False, squash=1.0):
    """Fingerprint-like arcs, the same visual language as the logo."""
    colors = colors or [_c("cream", "text"), _c("orange", "accent"), _c("sage", "primary"), P["accent"]]
    rnd = _random.Random(seed)
    out = []
    for i in range(n):
        r = r0 + i * step
        segs = rnd.choice([1, 1, 2])
        start = rnd.uniform(-200, -150)
        for k in range(segs):
            span = rnd.uniform(70, 150) if segs == 2 else rnd.uniform(150, 250)
            a0 = _math.radians(start)
            a1 = _math.radians(start + span)
            x0, y0 = cx + r * _math.cos(a0), cy + r * squash * _math.sin(a0)
            x1, y1 = cx + r * _math.cos(a1), cy + r * squash * _math.sin(a1)
            large = 1 if span > 180 else 0
            col = colors[(i + k) % len(colors)]
            cls = ' class="pc-draw" style="animation-delay:%.2fs"' % (i * 0.08) if draw else ""
            out.append(f'<path d="M{x0:.1f} {y0:.1f} A{r} {r * squash:.1f} 0 {large} 1 {x1:.1f} {y1:.1f}" '
                       f'stroke="{col}" stroke-width="{width}" fill="none" stroke-linecap="round"{cls}/>')
            start += span + rnd.uniform(18, 40)
    return "".join(out)


def _ridge_bg_uri():
    col = P["primary"]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="520" viewBox="0 0 520 520">'
           f'<g opacity="0.10">{ridges(260, 260, n=14, r0=30, step=17, width=6, seed=11, colors=[col, P["accent"], col])}</g></svg>')
    return "data:image/svg+xml;base64," + _b64.b64encode(svg.encode()).decode()


def css_extra(lang):
    urdu = lang == "ur"
    head_font = "'Noto Nastaliq Urdu', serif" if urdu else "'Outfit', 'Plus Jakarta Sans', sans-serif"
    deep, cream = _c("deep", "bg2"), _c("cream", "text")
    return f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&display=swap');
.pc-hero-title, .pc-card-title, .pc-section h2, .pc-banner h1, .pc-step h4 {{ font-family: {head_font} !important; }}
.pc-brand .name, .pc-metric .v, .pc-stat .v {{ font-family: 'Outfit', sans-serif !important; letter-spacing: 0.01em; }}

/* fingerprint ridges in the page corners */
.stApp::after {{
  content:""; position:fixed; pointer-events:none; z-index:0; width:560px; height:560px; right:-170px; top:-150px;
  background: url("{_ridge_bg_uri()}") no-repeat center / contain;
}}
[data-testid="stMain"]::before {{
  content:""; position:fixed; pointer-events:none; z-index:0; width:460px; height:460px; left:-190px; bottom:-170px;
  background: url("{_ridge_bg_uri()}") no-repeat center / contain; transform: rotate(140deg);
}}

/* logo icon in the top bar */
.pc-mark {{ width:54px; height:54px; border-radius:16px; box-shadow: 0 6px 16px rgba(40,44,30,.25); transition: transform .4s; }}
.pc-mark:hover {{ transform: rotate(-6deg) scale(1.05); }}

/* hero poster with the logo */
.pc-poster-wrap {{ position:relative; max-width:470px; margin: 10px auto 0; padding: 26px; }}
.pc-poster {{ width:100%; border-radius:30px; display:block; transform: rotate(2.5deg);
  box-shadow: 0 2px 0 rgba(0,0,0,.08), 0 30px 60px rgba(40,44,30,.32); border: 6px solid {P['surface']}; }}
.pc-poster-back {{ position:absolute; inset: 40px 6px 10px 40px; border-radius:30px; background:{P['accent']}; transform: rotate(-5deg); opacity:.9; }}
.pc-chip-float {{ position:absolute; z-index:2; filter: drop-shadow(0 10px 16px rgba(40,44,30,.25)); }}

/* page banners */
.pc-banner {{ position:relative; overflow:hidden; border-radius:30px; background:{deep}; color:{cream};
  display:flex; align-items:center; justify-content:space-between; gap:20px; padding: 30px 36px; margin: 14px 0 22px; min-height: 190px; }}
.pc-banner .txt {{ position:relative; z-index:2; max-width: 560px; }}
.pc-banner h1 {{ color:{cream} !important; margin:0; font-size:{'2.1rem' if urdu else '2.6rem'}; font-weight:700; line-height:{'1.9' if urdu else '1.15'}; }}
.pc-banner p {{ color:{_c('sage', 'muted')}; margin:8px 0 0; font-size:1.02rem; }}
.pc-banner .kicker {{ display:inline-block; font-size:.75rem; letter-spacing:.16em; text-transform:uppercase; font-weight:700; color:{_c('orange', 'accent')}; margin-bottom:8px; font-family:'Plus Jakarta Sans',sans-serif; }}
.pc-banner .art {{ position:relative; z-index:2; flex-shrink:0; }}
.pc-banner .ridge {{ position:absolute; right:-60px; top:-80px; opacity:.22; z-index:1; }}

/* step illustrations */
.pc-step .art {{ height:110px; display:flex; align-items:center; justify-content:center; margin: -4px 0 8px; border-radius:16px;
  background: {P['bg2']}; }}

/* ridge divider */
.pc-divider {{ display:flex; justify-content:center; margin: 40px 0 0; opacity:.9; }}

/* line drawing animation */
.pc-draw {{ stroke-dasharray: 600; stroke-dashoffset: 600; animation: draw 2.2s cubic-bezier(.4,.1,.2,1) forwards; }}
@keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}

/* footer */
.pc-foot-art {{ display:flex; justify-content:center; align-items:center; gap:12px; margin-bottom:10px; }}
.pc-foot-art img {{ width:34px; height:34px; border-radius:10px; }}

/* sample tiles */
[class*="st-key-smp_"] button {{ padding:.35rem .4rem !important; font-size:.8rem !important; border-radius:10px !important; }}

@media (max-width: 760px) {{
  .pc-banner {{ flex-direction:column; align-items:flex-start; padding:24px; }}
  .pc-banner .art svg {{ width:100%; height:auto; }}
}}
</style>"""


# ---------------------------------------------------------------- hero (logo poster + floating chips)
def hero_html():
    rust, sage, cream, deep, orange = P["accent"], _c("sage", "primary"), _c("cream", "text"), _c("deep", "bg2"), _c("orange", "accent")
    real_chip = f"""<svg width="128" height="104" viewBox="0 0 128 104"><rect width="128" height="104" rx="16" fill="{P['surface']}"/>
      <rect x="10" y="10" width="108" height="62" rx="10" fill="#7FA3B5"/><circle cx="96" cy="28" r="9" fill="{orange}"/>
      <path d="M10 66 l30 -26 l20 18 l16 -12 l42 32 v-4 h-108z" fill="{P['primary']}"/>
      <rect x="10" y="80" width="54" height="15" rx="7.5" fill="{P['good']}"/><text x="37" y="91" text-anchor="middle" font-size="9" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">REAL ✓</text></svg>"""
    ai_chip = f"""<svg width="120" height="100" viewBox="0 0 120 100"><rect width="120" height="100" rx="16" fill="{P['surface']}"/>
      <rect x="10" y="10" width="100" height="58" rx="10" fill="{deep}"/>
      <path d="M38 22 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4z" fill="{cream}"/><path d="M76 40 l3 6 l6 3 l-6 3 l-3 6 l-3 -6 l-6 -3 l6 -3z" fill="{orange}"/>
      <rect x="10" y="76" width="44" height="15" rx="7.5" fill="{rust}"/><text x="32" y="87" text-anchor="middle" font-size="9" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">AI !</text></svg>"""
    note_chip = f"""<svg width="150" height="82" viewBox="0 0 150 82"><rect width="150" height="82" rx="12" fill="#2F8F6B"/>
      <circle cx="112" cy="41" r="22" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="4"/>
      <text x="14" y="34" font-size="24" font-weight="800" fill="#fff" font-family="Outfit,sans-serif">500</text>
      <rect x="14" y="46" width="52" height="7" rx="3.5" fill="rgba(255,255,255,.4)"/><rect x="14" y="59" width="34" height="7" rx="3.5" fill="rgba(255,255,255,.28)"/></svg>"""
    sound_chip = f"""<svg width="112" height="56" viewBox="0 0 112 56"><rect width="112" height="56" rx="28" fill="{orange}"/>
      <path d="M26 21 h7 l9 -8 v30 l-9 -8 h-7z" fill="{deep}"/><path d="M50 19 q7 9 0 18 M59 13 q12 15 0 30" stroke="{deep}" stroke-width="4" fill="none" stroke-linecap="round"/>
      <g class="pc-wave"><circle cx="86" cy="28" r="5" fill="{deep}"/></g></svg>"""
    return f"""<div class="pc-poster-wrap">
      <div class="pc-poster-back"></div>
      <img class="pc-poster" src="{img_b64('logo.jpg')}" alt="Pehchan logo"/>
      <div class="pc-chip-float pc-float2" style="left:-38px; top:40px; transform:rotate(-9deg)">{real_chip}</div>
      <div class="pc-chip-float pc-float" style="right:-34px; top:120px">{ai_chip}</div>
      <div class="pc-chip-float pc-float" style="left:-20px; bottom:46px">{note_chip}</div>
      <div class="pc-chip-float pc-float2" style="right:-6px; bottom:-4px">{sound_chip}</div>
    </div>"""


# ---------------------------------------------------------------- step illustrations
def step_art(i):
    rust, sage, cream, deep, orange, olive = P["accent"], _c("sage", "primary"), _c("cream", "text"), _c("deep", "bg2"), _c("orange", "accent"), P["primary"]
    if i == 1:  # upload / camera
        return f"""<svg width="150" height="96" viewBox="0 0 150 96">
          <rect x="18" y="14" width="72" height="62" rx="10" fill="{P['surface']}" stroke="{olive}" stroke-width="2.5" stroke-dasharray="6 5"/>
          <path d="M54 58 v-26 M44 42 l10 -10 l10 10" stroke="{olive}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
          <g class="pc-float2"><rect x="88" y="34" width="48" height="36" rx="9" fill="{deep}"/><rect x="100" y="28" width="16" height="8" rx="3" fill="{deep}"/>
          <circle cx="112" cy="52" r="10" fill="none" stroke="{orange}" stroke-width="4"/><circle cx="128" cy="41" r="2.5" fill="{cream}"/></g></svg>"""
    if i == 2:  # neural network
        nodes = [(30, [24, 48, 72]), (75, [16, 36, 56, 76]), (120, [34, 62])]
        lines, dots = "", ""
        for (x1, ys1), (x2, ys2) in zip(nodes, nodes[1:]):
            for y1 in ys1:
                for y2 in ys2:
                    lines += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{sage}" stroke-width="1.6" opacity=".7"/>'
        cols = [orange, olive, rust]
        for k, (x, ys) in enumerate(nodes):
            for y in ys:
                dots += f'<circle cx="{x}" cy="{y}" r="7" fill="{cols[k]}" stroke="{P["surface"]}" stroke-width="2.5"/>'
        return f'<svg width="150" height="96" viewBox="0 0 150 96"><g class="pc-wave">{lines}</g>{dots}</svg>'
    return f"""<svg width="150" height="96" viewBox="0 0 150 96">
      <rect x="14" y="20" width="84" height="56" rx="12" fill="{deep}"/>
      <path d="M30 48 l10 10 l20 -22" stroke="{sage}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="66" y="40" width="22" height="6" rx="3" fill="{orange}"/><rect x="66" y="52" width="14" height="6" rx="3" fill="{cream}" opacity=".6"/>
      <g class="pc-float"><circle cx="118" cy="48" r="20" fill="{orange}"/><path d="M108 43 h5 l7 -6 v22 l-7 -6 h-5z" fill="{deep}"/>
      <path d="M124 42 q4 6 0 12" stroke="{deep}" stroke-width="3" fill="none" stroke-linecap="round"/></g></svg>"""


def divider():
    return f'<div class="pc-divider"><svg width="260" height="44" viewBox="0 0 260 44">{ridges(130, 84, n=4, r0=40, step=10, width=4.5, seed=5, draw=True, colors=[P["primary"], _c("orange", "accent"), _c("sage", "primary"), P["accent"]])}</svg></div>'


# ---------------------------------------------------------------- page banners
def _banner(kicker, title, sub, art, seed):
    ridge = f'<svg class="ridge" width="420" height="420" viewBox="0 0 420 420">{ridges(210, 210, n=11, r0=30, step=16, width=7, seed=seed, draw=True)}</svg>'
    return f"""<div class="pc-banner">{ridge}
      <div class="txt pc-text"><span class="kicker">{kicker}</span><h1>{title}</h1><p>{sub}</p></div>
      <div class="art">{art}</div></div>"""


def banner_ai(kicker, title, sub):
    rust, sage, cream, orange, olive = P["accent"], _c("sage", "primary"), _c("cream", "text"), _c("orange", "accent"), P["primary"]
    art = f"""<svg width="330" height="160" viewBox="0 0 330 160">
      <g class="pc-float2"><g transform="translate(18 26) rotate(-6)"><rect width="132" height="108" rx="14" fill="{cream}"/>
        <rect x="9" y="9" width="114" height="66" rx="9" fill="#7FA3B5"/><circle cx="100" cy="28" r="10" fill="{orange}"/>
        <path d="M9 70 l32 -28 l22 20 l16 -13 l44 30 v-4 h-114z" fill="{olive}"/>
        <rect x="9" y="84" width="54" height="15" rx="7.5" fill="{P['good']}"/><text x="36" y="95" text-anchor="middle" font-size="9" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">REAL</text></g></g>
      <g class="pc-float"><g transform="translate(176 20) rotate(5)"><rect width="132" height="108" rx="14" fill="{cream}"/>
        <rect x="9" y="9" width="114" height="66" rx="9" fill="#3D4330"/>
        <g stroke="rgba(236,222,203,.15)"><path d="M9 31 h114 M9 53 h114 M47 9 v66 M85 9 v66"/></g>
        <path d="M44 22 l4 11 l11 4 l-11 4 l-4 11 l-4 -11 l-11 -4 l11 -4z" fill="{cream}"/><path d="M92 42 l3 7 l7 3 l-7 3 l-3 7 l-3 -7 l-7 -3 l7 -3z" fill="{orange}"/>
        <rect x="9" y="84" width="40" height="15" rx="7.5" fill="{rust}"/><text x="29" y="95" text-anchor="middle" font-size="9" font-weight="800" fill="#fff" font-family="Plus Jakarta Sans,sans-serif">AI</text></g></g>
      <g transform="translate(132 66)"><circle cx="30" cy="30" r="26" fill="rgba(236,222,203,.12)" stroke="{orange}" stroke-width="6"/>
        <path d="M49 49 l22 22" stroke="{orange}" stroke-width="10" stroke-linecap="round"/>
        <text x="30" y="38" text-anchor="middle" font-size="22" font-weight="800" fill="{cream}" font-family="Outfit,sans-serif">?</text></g>
    </svg>"""
    return _banner(kicker, title, sub, art, seed=21)


def banner_note(kicker, title, sub):
    cream, orange, deep = _c("cream", "text"), _c("orange", "accent"), _c("deep", "bg2")
    notes = [("#3A6FC4", "1000", -14, 10), ("#C9A13B", "5000", -4, 26), ("#2F8F6B", "500", 7, 42)]
    g = ""
    for col, val, rot, y in notes:
        g += f"""<g transform="translate(20 {y}) rotate({rot} 85 45)"><rect width="170" height="88" rx="10" fill="{col}" stroke="rgba(255,255,255,.25)"/>
          <circle cx="130" cy="44" r="24" fill="none" stroke="rgba(255,255,255,.3)" stroke-width="4"/>
          <text x="14" y="34" font-size="23" font-weight="800" fill="#fff" font-family="Outfit,sans-serif">{val}</text>
          <rect x="14" y="48" width="58" height="7" rx="3.5" fill="rgba(255,255,255,.35)"/></g>"""
    braille = "".join(f'<circle cx="{232 + (k // 3) * 12 + (k // 6) * 10}" cy="{128 + (k % 3) * 11}" r="3.6" fill="{cream}" opacity="{0.9 if k % 4 else 0.3}"/>' for k in range(12))
    art = f"""<svg width="340" height="170" viewBox="0 0 340 170"><g class="pc-float2">{g}</g>
      <g transform="translate(226 22)" class="pc-float"><circle cx="34" cy="38" r="32" fill="{orange}"/>
        <path d="M18 30 h8 l11 -10 v36 l-11 -10 h-8z" fill="{deep}"/><path d="M43 28 q7 10 0 20" stroke="{deep}" stroke-width="4" fill="none" stroke-linecap="round"/>
        <g class="pc-wave" stroke="{orange}" stroke-width="4" fill="none" stroke-linecap="round"><path d="M76 20 q12 18 0 36"/><path d="M88 10 q18 28 0 56"/></g></g>
      {braille}</svg>"""
    return _banner(kicker, title, sub, art, seed=33)


def banner_results(kicker, title, sub):
    cream, orange, sage, rust = _c("cream", "text"), _c("orange", "accent"), _c("sage", "primary"), P["accent"]
    bars = ""
    for k, (h, col) in enumerate([(52, sage), (78, orange), (64, sage), (104, rust), (92, orange)]):
        bars += f'<rect x="{24 + k * 30}" y="{140 - h}" width="20" height="{h}" rx="6" fill="{col}"/>'
    grid = ""
    for r in range(3):
        for c in range(3):
            op = 0.95 if r == c else 0.18
            grid += f'<rect x="{214 + c * 30}" y="{40 + r * 30}" width="26" height="26" rx="6" fill="{sage if r == c else cream}" opacity="{op}"/>'
    art = f"""<svg width="330" height="160" viewBox="0 0 330 160"><g class="pc-float2">{bars}
      <path d="M20 142 h160" stroke="{cream}" stroke-width="3" stroke-linecap="round" opacity=".6"/>
      <path d="M30 96 L64 70 L94 82 L126 40 L158 52" stroke="{cream}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="126" cy="40" r="6" fill="{cream}"/></g>
      <g class="pc-float">{grid}<circle cx="300" cy="36" r="18" fill="{orange}"/>
      <path d="M291 36 l6 6 l12 -12" stroke="#282C1E" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></svg>"""
    return _banner(kicker, title, sub, art, seed=45)


# ---------------------------------------------------------------- empty states
def empty_ai_svg():
    olive, orange, sage = P["primary"], _c("orange", "accent"), _c("sage", "primary")
    return f"""<svg width="170" height="120" viewBox="0 0 170 120" class="pc-float">
      <rect x="30" y="14" width="110" height="82" rx="14" fill="none" stroke="{olive}" stroke-width="3" stroke-dasharray="7 7"/>
      <circle cx="64" cy="42" r="9" fill="{orange}"/><path d="M40 88 l28 -24 l18 14 l14 -10 l30 22" stroke="{sage}" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="M128 10 l3 7 l7 3 l-7 3 l-3 7 l-3 -7 l-7 -3 l7 -3z" fill="{P['accent']}"/>
      <path d="M22 96 l2 5 l5 2 l-5 2 l-2 5 l-2 -5 l-5 -2 l5 -2z" fill="{olive}"/></svg>"""


def empty_note_svg():
    olive, orange, sage = P["primary"], _c("orange", "accent"), _c("sage", "primary")
    return f"""<svg width="190" height="120" viewBox="0 0 190 120" class="pc-float">
      <rect x="20" y="22" width="130" height="70" rx="10" fill="none" stroke="{olive}" stroke-width="3" stroke-dasharray="7 7"/>
      <circle cx="112" cy="57" r="18" fill="none" stroke="{sage}" stroke-width="3.5"/>
      <text x="36" y="58" font-size="20" font-weight="800" fill="{olive}" font-family="Outfit,sans-serif" opacity=".55">Rs ?</text>
      <g transform="translate(134 62)"><rect width="42" height="32" rx="8" fill="{P['accent']}"/><rect x="11" y="-6" width="14" height="7" rx="3" fill="{P['accent']}"/>
      <circle cx="21" cy="16" r="8.5" fill="none" stroke="#fff" stroke-width="3.5"/></g></svg>"""
