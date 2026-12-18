"""
NeatNook Pinterest Pin Engine v3 — HTML/CSS + Playwright Headless Chrome (2x Retina 1000x1500).
Replaces rigid Pillow pixel templates with human-crafted editorial Flexbox layouts,
auto-hugging cards (zero awkward white gaps), architectural dot-grid measuring schematics,
and curved SVG pointer arrows + callout pills.
"""
import base64
import csv
import html
import json
import mimetypes
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SITE_CONFIG = json.loads((ROOT / "site" / "site.config.json").read_text(encoding="utf-8"))
POSTS_DIR = ROOT / "site" / "content" / "posts"
BG_DIR = Path(__file__).resolve().parent / "backgrounds"
OUT_DIR = Path(__file__).resolve().parent / "output"

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_browser_exe() -> str | None:
    for p in CHROME_CANDIDATES:
        if Path(p).exists():
            return p
    return None


def esc(text: str) -> str:
    return html.escape(str(text or ""), quote=True)


def get_brand_footer() -> str:
    if SITE_CONFIG.get("showDomainOnPins"):
        return SITE_CONFIG["baseUrl"].replace("https://", "").replace("http://", "").rstrip("/")
    return SITE_CONFIG["siteName"].upper()


def extract_lead_number(post: dict, headline: str) -> str:
    m = re.search(r"\b(\d{1,2})\b", headline)
    if m:
        return m.group(1).zfill(2)
    return str(len(post.get("items", []))).zfill(2)


def find_backgrounds(slug: str) -> list[Path]:
    if not BG_DIR.exists():
        return []
    found = []
    for suffix in ("", "-2", "-3", "-4"):
        for ext in (".png", ".jpg", ".jpeg", ".webp"):
            cand = BG_DIR / f"{slug}{suffix}{ext}"
            if cand.exists():
                found.append(cand)
                break
    return found


_DATA_URI_CACHE: dict[Path, str] = {}


def file_uri(p: Path) -> str:
    resolved = p.resolve()
    if resolved not in _DATA_URI_CACHE:
        mime, _ = mimetypes.guess_type(str(resolved))
        mime = mime or "image/jpeg"
        b64 = base64.b64encode(resolved.read_bytes()).decode("ascii")
        _DATA_URI_CACHE[resolved] = f"data:{mime};base64,{b64}"
    return _DATA_URI_CACHE[resolved]


def build_curiosity_hook(post: dict, hook: str, style_name: str, pin_idx: int = 0) -> str:
    if pin_idx == 0 and post.get("slug") in {
        "l-shaped-under-sink-organizer-pipe-guide",
        "deep-kitchen-cabinet-pull-out-organizers-under-30",
        "standing-desk-cable-management-renter-guide",
        "how-to-hide-desk-cables-without-drilling",
    }:
        return hook
    num = str(len(post.get("items", [])))
    cat = (post.get("category") or "").lower()
    if style_name == "split_problem_fix":
        if cat == "kitchen":
            return f"Tiny Kitchen? Try These {num} Smart Fixes Under $30"
        if cat == "desk":
            return f"Messy Desk? {num} Calm Workspace Fixes (No Drill)"
        if cat == "under-30":
            return f"Stop Overpaying: {num} Space-Saving Fixes Under $30"
        return f"Small Apartment? {num} Renter-Friendly Storage Fixes"
    if style_name == "checklist":
        if len(hook) <= 44 and "$" not in hook and "no-drill" not in hook.lower():
            return f"{hook} (Renter-Friendly)"
    return hook


def find_problem_fix_pair(post: dict, bgs: list[Path]) -> tuple[Path, Path, str, str, str]:
    slug = post.get("slug", "")
    cat = (post.get("category") or "").lower()
    before_kitchen = BG_DIR / "_before-kitchen.jpg"
    after_undersink = BG_DIR / "_after-under-sink.jpg"
    before_desk = BG_DIR / "_before-desk.jpg"

    if "under-sink" in slug and before_kitchen.exists() and after_undersink.exists():
        return before_kitchen, bgs[0] if bgs else after_undersink, "BEFORE: PIPE CHAOS", "AFTER: SLIDING FIX", "Fits around center P-trap · no screws"
    if cat == "kitchen" and before_kitchen.exists():
        return before_kitchen, bgs[0], "BEFORE: CABINET MESS", "AFTER: 10-MIN FIX", "Zero drilling · renter-safe fit"
    if cat == "desk" and before_desk.exists():
        return before_desk, bgs[0], "BEFORE: CORD TANGLED", "AFTER: ZERO-DRILL FIX", "No-drill C-clamp · zero floor wires"
    return bgs[0], bgs[1 % len(bgs)], "IDEA 01 · VERTICAL SPACE", "IDEA 02 · HIDDEN STORAGE", "Deposit-safe · under 10 mins"


BASE_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 500px;
  height: 750px;
  overflow: hidden;
  font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
  background: #FAF7F2;
  color: #1A1917;
  -webkit-font-smoothing: antialiased;
}
.serif { font-family: Georgia, "Times New Roman", serif; }
.cover-img { width: 100%; height: 100%; object-fit: cover; display: block; }
"""


def wrap_doc(body_html: str, extra_css: str = "") -> str:
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>{BASE_CSS}\n{extra_css}</style></head>
<body>{body_html}</body></html>"""


def html_collage_2photo(post: dict, headline: str, bgs: list[Path]) -> str:
    cat = esc((post.get("categoryLabel") or "ORGANIZATION").upper())
    br = esc(get_brand_footer())
    p1 = file_uri(bgs[0])
    p2 = file_uri(bgs[1 % len(bgs)])
    css = """
    .frame { position: relative; width: 500px; height: 750px; padding: 9px; display: flex; flex-direction: column; gap: 9px; background: #FAF7F2; }
    .slot { flex: 1; overflow: hidden; border-radius: 6px; position: relative; }
    .center-card {
      position: absolute; left: 26px; right: 26px; top: 50%; transform: translateY(-50%);
      background: rgba(253, 251, 247, 0.96);
      border: 1.5px solid #D9CFC0;
      border-radius: 14px;
      padding: 20px 22px 16px;
      text-align: center;
      box-shadow: 0 14px 32px rgba(24, 20, 16, 0.18);
      display: flex; flex-direction: column; align-items: center; gap: 11px;
    }
    .pill { background: #EFE5DA; color: #A65336; font-size: 11px; font-weight: 700; letter-spacing: 0.12em; padding: 6px 14px; border-radius: 999px; }
    .title { font-size: 27px; line-height: 1.18; font-weight: 700; color: #1A1917; letter-spacing: -0.015em; }
    .cta { background: #2C4A3E; color: #fff; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; padding: 10px 22px; border-radius: 999px; margin-top: 2px; }
    .brand { font-size: 10px; font-weight: 700; letter-spacing: 0.14em; color: #7A7267; }
    """
    body = f"""
    <div class="frame">
      <div class="slot"><img class="cover-img" src="{p1}"></div>
      <div class="slot"><img class="cover-img" src="{p2}"></div>
      <div class="center-card">
        <div class="pill">{cat}</div>
        <div class="title serif">{esc(headline)}</div>
        <div class="cta">READ THE GUIDE &rarr;</div>
        <div class="brand">{br}</div>
      </div>
    </div>"""
    return wrap_doc(body, css)


def html_collage_3photo(post: dict, headline: str, bgs: list[Path]) -> str:
    cat = esc((post.get("categoryLabel") or "ORGANIZATION").upper())
    br = esc(get_brand_footer())
    num = esc(extract_lead_number(post, headline))
    p_top = file_uri(bgs[1 % len(bgs)])
    p_bl = file_uri(bgs[0])
    p_br = file_uri(bgs[2 % len(bgs)])
    css = """
    .frame { position: relative; width: 500px; height: 750px; padding: 8px; display: flex; flex-direction: column; gap: 8px; background: #FAF7F2; }
    .top { height: 420px; overflow: hidden; border-radius: 6px; }
    .bot { flex: 1; display: flex; gap: 8px; }
    .bot-item { flex: 1; overflow: hidden; border-radius: 6px; }
    .ribbon {
      position: absolute; left: 0; right: 0; top: 344px;
      background: rgba(24, 24, 22, 0.94);
      border-top: 3px solid #B85D3B; border-bottom: 3px solid #B85D3B;
      padding: 18px 24px;
      display: flex; align-items: center; gap: 18px;
      box-shadow: 0 12px 28px rgba(0,0,0,0.28);
    }
    .num { font-size: 58px; line-height: 1; font-weight: 700; color: #E49A74; min-width: 72px; text-align: center; }
    .sep { width: 1.5px; align-self: stretch; background: #4E4942; }
    .meta { display: flex; flex-direction: column; gap: 6px; flex: 1; }
    .cat { font-size: 11px; font-weight: 700; letter-spacing: 0.13em; color: #E49A74; }
    .title { font-size: 22px; line-height: 1.18; font-weight: 700; color: #FFFFFF; }
    .sub { font-size: 10.5px; letter-spacing: 0.08em; color: #CFC8BE; margin-top: 2px; }
    """
    body = f"""
    <div class="frame">
      <div class="top"><img class="cover-img" src="{p_top}"></div>
      <div class="bot">
        <div class="bot-item"><img class="cover-img" src="{p_bl}"></div>
        <div class="bot-item"><img class="cover-img" src="{p_br}"></div>
      </div>
      <div class="ribbon">
        <div class="num serif">{num}</div>
        <div class="sep"></div>
        <div class="meta">
          <div class="cat">{cat}</div>
          <div class="title">{esc(headline)}</div>
          <div class="sub">TAP FOR EXACT SIZES &amp; PICKS &nbsp;&middot;&nbsp; {br}</div>
        </div>
      </div>
    </div>"""
    return wrap_doc(body, css)


def html_bignum_hero(post: dict, headline: str, bgs: list[Path]) -> str:
    cat = esc((post.get("categoryLabel") or "ORGANIZATION").upper())
    br = esc(get_brand_footer())
    num = esc(extract_lead_number(post, headline))
    p = file_uri(bgs[2 % len(bgs)])
    css = """
    .hero { position: relative; width: 500px; height: 750px; overflow: hidden; }
    .grad {
      position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(18,20,18,0.04) 0%, rgba(18,20,18,0.12) 40%, rgba(18,20,18,0.86) 74%, rgba(18,20,18,0.96) 100%);
    }
    .content {
      position: absolute; left: 30px; right: 30px; bottom: 32px;
      display: flex; flex-direction: column; gap: 14px;
    }
    .top-row { display: flex; align-items: baseline; gap: 14px; }
    .num { font-size: 72px; line-height: 0.9; font-weight: 700; color: #E49A74; }
    .pill { background: #A65336; color: #fff; font-size: 11.5px; font-weight: 700; letter-spacing: 0.12em; padding: 6px 14px; border-radius: 999px; align-self: center; }
    .title { font-size: 29px; line-height: 1.15; font-weight: 700; color: #FFFFFF; letter-spacing: -0.015em; }
    .foot { display: flex; align-items: center; justify-content: space-between; margin-top: 4px; }
    .cta { background: #FFFFFF; color: #1A1917; font-size: 12.5px; font-weight: 700; letter-spacing: 0.06em; padding: 11px 22px; border-radius: 999px; }
    .brand { font-size: 11px; font-weight: 700; letter-spacing: 0.14em; color: #DCD5CB; }
    """
    body = f"""
    <div class="hero">
      <img class="cover-img" src="{p}">
      <div class="grad"></div>
      <div class="content">
        <div class="top-row">
          <div class="num serif">{num}</div>
          <div class="pill">{cat}</div>
        </div>
        <div class="title">{esc(headline)}</div>
        <div class="foot">
          <div class="cta">SEE ALL PICKS &rarr;</div>
          <div class="brand">{br}</div>
        </div>
      </div>
    </div>"""
    return wrap_doc(body, css)


def html_problem_fix_split(post: dict, headline: str, bgs: list[Path]) -> str:
    before_img, after_img, b1_text, b2_text, callout_note = find_problem_fix_pair(post, bgs)
    is_before = b1_text.startswith("BEFORE")
    b1_bg = "rgba(178, 56, 36, 0.95)" if is_before else "rgba(44, 74, 62, 0.94)"
    num_items = len(post.get("items", []))
    css = f"""
    .frame {{ position: relative; width: 500px; height: 750px; padding: 8px; display: flex; flex-direction: column; gap: 8px; background: #FAF7F2; }}
    .half {{ flex: 1; position: relative; overflow: hidden; border-radius: 8px; }}
    .dim {{ position: absolute; inset: 0; background: rgba(24, 20, 16, 0.08); }}
    .badge-top {{
      position: absolute; top: 14px; left: 14px;
      background: {b1_bg}; color: #fff; font-size: 11.5px; font-weight: 700; letter-spacing: 0.08em;
      padding: 7px 14px; border-radius: 999px; box-shadow: 0 4px 12px rgba(0,0,0,0.22);
    }}
    .badge-bot {{
      position: absolute; bottom: 14px; left: 14px;
      background: rgba(34, 84, 61, 0.96); color: #fff; font-size: 11.5px; font-weight: 700; letter-spacing: 0.08em;
      padding: 7px 14px; border-radius: 999px; box-shadow: 0 4px 12px rgba(0,0,0,0.22);
    }}
    .arrow-callout {{
      position: absolute; bottom: 16px; right: 14px;
      display: flex; align-items: center; gap: 6px;
      background: rgba(253, 251, 247, 0.94); border: 1.5px solid #2C4A3E;
      color: #1A1917; font-size: 11px; font-weight: 700; padding: 6px 12px; border-radius: 10px;
      box-shadow: 0 6px 16px rgba(0,0,0,0.18);
    }}
    .center-card {{
      position: absolute; left: 24px; right: 24px; top: 50%; transform: translateY(-50%);
      background: rgba(253, 251, 247, 0.97);
      border: 2px solid rgba(166, 83, 54, 0.88);
      border-radius: 14px;
      padding: 16px 20px 16px;
      text-align: center;
      box-shadow: 0 14px 32px rgba(20, 16, 12, 0.24);
      display: flex; flex-direction: column; align-items: center; gap: 11px;
    }}
    .title {{ font-size: 24px; line-height: 1.16; font-weight: 700; color: #1A1917; }}
    .cta {{ background: #A65336; color: #fff; font-size: 11.5px; font-weight: 700; letter-spacing: 0.07em; padding: 9px 18px; border-radius: 999px; }}
    """
    arrow_svg = """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#A65336" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M17 18c-4-1-7-4-8-10"/><path d="M5 12l4-4 4 4"/></svg>"""
    body = f"""
    <div class="frame">
      <div class="half">
        <img class="cover-img" src="{file_uri(before_img)}">
        <div class="dim"></div>
        <div class="badge-top">{esc(b1_text)}</div>
      </div>
      <div class="half">
        <img class="cover-img" src="{file_uri(after_img)}">
        <div class="badge-bot">{esc(b2_text)}</div>
        <div class="arrow-callout">{arrow_svg}<span>{esc(callout_note)}</span></div>
      </div>
      <div class="center-card">
        <div class="title serif">{esc(headline)}</div>
        <div class="cta">SEE EXACT SIZES &amp; {num_items} PICKS &rarr;</div>
      </div>
    </div>"""
    return wrap_doc(body, css)


def html_checklist_pin(post: dict, headline: str) -> str:
    cat = esc((post.get("categoryLabel") or "ORGANIZATION").upper())
    br = esc(get_brand_footer())
    items_html = []
    for idx, item in enumerate(post.get("items", [])[:4], start=1):
        badge = esc(item.get("badge") or "Renter-Friendly Pick")
        items_html.append(f"""
        <div class="row">
          <div class="circle">{idx}</div>
          <div class="row-txt">
            <div class="row-name">{esc(item['name'])}</div>
            <div class="row-sub">{badge}</div>
          </div>
        </div>""")
    css = """
    .outer { width: 500px; height: 750px; background: #233A31; padding: 26px; display: flex; }
    .card {
      flex: 1; background: #FAF8F4; border-radius: 18px; padding: 24px 24px 20px;
      display: flex; flex-direction: column; justify-content: space-between;
      box-shadow: 0 12px 30px rgba(0,0,0,0.22);
    }
    .bar { width: 72px; height: 5px; border-radius: 3px; background: #A65336; margin-bottom: 12px; }
    .pill { display: inline-block; background: #EAE1D6; color: #A65336; font-size: 11px; font-weight: 700; letter-spacing: 0.12em; padding: 6px 14px; border-radius: 999px; margin-bottom: 12px; }
    .title { font-size: 28px; line-height: 1.15; font-weight: 700; color: #1A1917; padding-bottom: 14px; border-bottom: 1.5px solid #E2DAD0; }
    .list { display: flex; flex-direction: column; gap: 13px; margin: 14px 0; flex: 1; justify-content: center; }
    .row { display: flex; align-items: flex-start; gap: 12px; }
    .circle { width: 28px; height: 28px; border-radius: 999px; background: #2C4A3E; color: #fff; font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 2px; }
    .row-name { font-size: 14.5px; line-height: 1.28; font-weight: 700; color: #1A1917; }
    .row-sub { font-size: 11.5px; color: #6E685F; margin-top: 2px; }
    .cta { background: #A65336; color: #fff; font-size: 13px; font-weight: 700; letter-spacing: 0.08em; text-align: center; padding: 13px; border-radius: 999px; }
    .brand { text-align: center; font-size: 10.5px; font-weight: 700; letter-spacing: 0.14em; color: #6E685F; margin-top: 10px; }
    """
    body = f"""
    <div class="outer">
      <div class="card">
        <div>
          <div class="bar"></div>
          <div class="pill">{cat}</div>
          <div class="title serif">{esc(headline)}</div>
        </div>
        <div class="list">{''.join(items_html)}</div>
        <div>
          <div class="cta">TAP TO SEE ALL PICKS &rarr;</div>
          <div class="brand">{br}</div>
        </div>
      </div>
    </div>"""
    return wrap_doc(body, css)


def html_size_diagram(post: dict, headline: str) -> str:
    br = esc(get_brand_footer())
    cat = (post.get("category") or "").lower()
    slug = post.get("slug", "")

    if cat == "kitchen":
        schematic = """
        <div class="diag-cap">MEASURE LEFT / RIGHT CLEARANCE + DEPTH BEFORE VALVES</div>
        <svg viewBox="0 0 400 130" width="100%" height="122">
          <rect x="8" y="6" width="384" height="118" rx="6" fill="#FFFFFF" stroke="#2C4A3E" stroke-width="2"/>
          <rect x="188" y="6" width="24" height="58" fill="#E6E1D8" stroke="#6E685F" stroke-width="1.5"/>
          <rect x="176" y="54" width="48" height="26" rx="10" fill="#E6E1D8" stroke="#6E685F" stroke-width="1.5"/>
          <text x="200" y="96" text-anchor="middle" font-size="10" font-weight="700" fill="#6E685F">P-TRAP</text>
          <rect x="20" y="28" width="142" height="86" rx="6" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
          <text x="91" y="56" text-anchor="middle" font-size="11" font-weight="700" fill="#A65336">2-TIER L-RACK</text>
          <text x="91" y="76" text-anchor="middle" font-size="10.5" fill="#1A1917">10.5&quot;–12&quot; W</text>
          <text x="91" y="94" text-anchor="middle" font-size="10" fill="#6E685F">15.5&quot; MAX DEPTH</text>
          <rect x="238" y="48" width="142" height="66" rx="6" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="2"/>
          <text x="309" y="75" text-anchor="middle" font-size="11" font-weight="700" fill="#2C4A3E">SLIM PULL-OUT</text>
          <text x="309" y="94" text-anchor="middle" font-size="10.5" fill="#1A1917">6&quot;–8&quot; WIDE</text>
        </svg>"""
    elif cat == "desk":
        schematic = """
        <div class="diag-cap">COMPACT &amp; STANDING DESK NO-DRILL CLAMP CLEARANCE</div>
        <svg viewBox="0 0 400 130" width="100%" height="122">
          <rect x="24" y="24" width="352" height="16" rx="3" fill="#D8C7B2" stroke="#1A1917" stroke-width="2"/>
          <rect x="38" y="40" width="14" height="78" fill="#6E685F"/>
          <rect x="348" y="40" width="14" height="78" fill="#6E685F"/>
          <text x="200" y="16" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1A1917">EDGE THICKNESS: 0.5&quot;–2.0&quot; · REAR LIP &gt;= 1.5&quot;</text>
          <rect x="108" y="46" width="184" height="44" rx="6" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
          <text x="200" y="66" text-anchor="middle" font-size="10.5" font-weight="700" fill="#A65336">C-CLAMP STEEL MESH TRAY</text>
          <text x="200" y="81" text-anchor="middle" font-size="9.5" fill="#3A3631">Holds surge strip + 2 bricks</text>
          <text x="200" y="112" text-anchor="middle" font-size="10" font-weight="700" fill="#2C4A3E">ADD +6&quot; CORD SLACK AT MAX STANDING HEIGHT</text>
        </svg>"""
    else:
        if "entryway" in slug or "shoe" in slug:
            zones = [
                ("WALKWAY RULE", '32"–36" PATH', "Keep hallway open & safe"),
                ("FLIP CABINET", '6.7"–9.5" D', 'Check 0.6" baseboard cut'),
                ("DOOR HOOK", '1.35"–1.6"', "Test top gap with nickel"),
            ]
        elif "no-drill-wall" in slug:
            zones = [
                ("GLOSSY TILE", "15–22 LB", "Acrylic pad · skip grout"),
                ("DRYWALL", "5–8 LB", "Stretch-release strips"),
                ("STEEL FRIDGE", "12–15 LB", "Magnet · zero glue"),
            ]
        else:
            zones = [
                ("DOOR HOOK", '1.35"–1.6"', "Test gap with a coin"),
                ("UNDER-BED", '6.0"–7.5" H', "Measure floor to rail"),
                ("SLIM CART", '5.5"–6.5" W', 'Minus 0.5" baseboard'),
            ]
        cards = "".join(
            f'<div class="zcard"><div class="zt">{esc(t)}</div><div class="zm">{esc(m)}</div><div class="zn">{esc(n)}</div></div>'
            for t, m, n in zones
        )
        schematic = f'<div class="zgrid">{cards}</div>'

    rows_html = []
    qrows = post.get("quickTable") or []
    if qrows:
        for idx, r in enumerate(qrows[:4], start=1):
            label = r.get("name") or r.get("pick") or "Top Pick"
            spec = r.get("watchOut") or " · ".join(filter(None, [r.get("fits"), r.get("priceTier"), r.get("bestFor")]))
            rows_html.append(f'<div class="srow"><div class="snum">0{idx}</div><div class="stxt"><div class="sname">{esc(label)}</div><div class="sspec">{esc(spec)}</div></div></div>')
    else:
        for idx, item in enumerate(post.get("items", [])[:4], start=1):
            rows_html.append(f'<div class="srow"><div class="snum">0{idx}</div><div class="stxt"><div class="sname">{esc(item["name"])}</div><div class="sspec">{esc(item.get("badge", "Renter-Friendly Fit"))}</div></div></div>')

    css = """
    .page {
      width: 500px; height: 750px; padding: 16px;
      background-color: #F6F2EA;
      background-image: radial-gradient(#D5CCC0 1px, transparent 1px);
      background-size: 14px 14px;
      display: flex;
    }
    .sheet {
      flex: 1; background: rgba(253, 251, 247, 0.96);
      border: 1.5px solid #D4CBBB; border-top: 8px solid #2C4A3E; border-radius: 14px;
      padding: 18px 20px 14px;
      display: flex; flex-direction: column; justify-content: space-between;
      box-shadow: 0 10px 26px rgba(30,24,18,0.1);
    }
    .kicker { align-self: center; background: #EAE1D5; color: #A65336; font-size: 10px; font-weight: 700; letter-spacing: 0.12em; padding: 5px 14px; border-radius: 999px; }
    .title { text-align: center; font-size: 22px; line-height: 1.18; font-weight: 700; color: #1A1917; margin: 8px 0 10px; }
    .diag-box { background: #F3EFE6; border: 1.5px solid #C8BFB2; border-radius: 10px; padding: 10px 12px; }
    .diag-cap { text-align: center; font-size: 9.5px; font-weight: 700; letter-spacing: 0.08em; color: #2C4A3E; margin-bottom: 6px; }
    .zgrid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
    .zcard { background: #fff; border: 1.5px solid #2C4A3E; border-radius: 8px; padding: 10px 8px; text-align: center; }
    .zt { font-size: 9px; font-weight: 700; letter-spacing: 0.08em; color: #A65336; margin-bottom: 5px; }
    .zm { font-size: 13.5px; font-weight: 800; color: #1A1917; margin-bottom: 5px; }
    .zn { font-size: 9.5px; line-height: 1.25; color: #5F584F; }
    .sec-h { font-size: 10.5px; font-weight: 700; letter-spacing: 0.1em; color: #2C4A3E; margin: 12px 0 7px; }
    .slist { display: flex; flex-direction: column; gap: 7px; flex: 1; }
    .srow { background: #F5F0E7; border: 1px solid #E2DAD0; border-radius: 8px; padding: 8px 11px; display: flex; align-items: center; gap: 10px; }
    .snum { font-family: Georgia, serif; font-style: italic; font-weight: 700; font-size: 14px; color: #A65336; min-width: 22px; }
    .sname { font-size: 12.5px; font-weight: 700; color: #1A1917; line-height: 1.2; }
    .sspec { font-size: 10.5px; color: #5F584F; margin-top: 2px; line-height: 1.2; }
    .cta { background: #2C4A3E; color: #fff; font-size: 11.5px; font-weight: 700; letter-spacing: 0.07em; text-align: center; padding: 11px; border-radius: 999px; margin-top: 10px; }
    .brand { text-align: center; font-size: 9.5px; font-weight: 700; letter-spacing: 0.14em; color: #7A7267; margin-top: 6px; }
    """
    body = f"""
    <div class="page">
      <div class="sheet">
        <div class="kicker">MEASURING CHEAT SHEET &nbsp;&middot;&nbsp; SAVE BEFORE BUYING</div>
        <div class="title serif">{esc(headline)}</div>
        <div class="diag-box">{schematic}</div>
        <div class="sec-h">QUICK FIT &amp; BUYING SPECS:</div>
        <div class="slist">{''.join(rows_html)}</div>
        <div class="cta">SAVE CHEAT SHEET &amp; SEE ALL PICKS &rarr;</div>
        <div class="brand">{br}</div>
      </div>
    </div>"""
    return wrap_doc(body, css)


def html_ugc_note(post: dict, headline: str, bgs: list[Path]) -> str:
    cat = esc((post.get("categoryLabel") or "RENTER TESTED").upper())
    num_items = len(post.get("items", []))
    p = file_uri(bgs[0])
    css = """
    .ugc { position: relative; width: 500px; height: 750px; overflow: hidden; }
    .note {
      position: absolute; top: 20px; left: 20px; right: 20px;
      background: rgba(253, 251, 247, 0.94);
      border: 1px solid rgba(220, 212, 198, 0.95);
      border-radius: 14px;
      padding: 14px 18px 15px;
      box-shadow: 0 10px 26px rgba(18, 16, 14, 0.2);
    }
    .kick { font-size: 10px; font-weight: 700; letter-spacing: 0.12em; color: #A65336; margin-bottom: 5px; }
    .title { font-size: 21px; line-height: 1.2; font-weight: 700; color: #1A1917; }
    .ptr {
      position: absolute; left: 22px; bottom: 26px;
      display: flex; align-items: center; gap: 6px;
      background: rgba(253, 251, 247, 0.92); color: #1A1917;
      font-size: 11px; font-weight: 700; padding: 7px 12px; border-radius: 999px;
      box-shadow: 0 6px 16px rgba(0,0,0,0.2);
    }
    .cta {
      position: absolute; right: 20px; bottom: 24px;
      background: rgba(26, 25, 23, 0.93); color: #fff;
      font-size: 12px; font-weight: 700; padding: 10px 18px; border-radius: 999px;
      box-shadow: 0 6px 18px rgba(0,0,0,0.28);
    }
    """
    ptr_svg = """<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#2C4A3E" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7"/><path d="M8 7h9v9"/></svg>"""
    body = f"""
    <div class="ugc">
      <img class="cover-img" src="{p}">
      <div class="note">
        <div class="kick">{cat} &nbsp;&middot;&nbsp; NO DRILL</div>
        <div class="title">{esc(headline)}</div>
      </div>
      <div class="ptr">{ptr_svg}<span>Renter-safe fit</span></div>
      <div class="cta">See all {num_items} picks &rarr;</div>
    </div>"""
    return wrap_doc(body, css)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue = []
    base_url = SITE_CONFIG["baseUrl"].rstrip("/")

    lead_split_slugs = {
        "l-shaped-under-sink-organizer-pipe-guide",
        "deep-kitchen-cabinet-pull-out-organizers-under-30",
        "standing-desk-cable-management-renter-guide",
        "how-to-hide-desk-cables-without-drilling",
    }

    exe = find_browser_exe()
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if exe:
            launch_kwargs["executable_path"] = exe
        browser = p.chromium.launch(**launch_kwargs)
        context = browser.new_context(viewport={"width": 500, "height": 750}, device_scale_factor=2)
        page = context.new_page()

        for post_file in sorted(POSTS_DIR.glob("*.json")):
            post = json.loads(post_file.read_text(encoding="utf-8"))
            slug = post["slug"]
            hooks = post.get("pinHooks") or [post["title"]]
            bgs = find_backgrounds(slug)

            if slug in lead_split_slugs:
                styles = ["split_problem_fix", "collage_2photo", "bignum_hero", "collage_3photo", "checklist", "size_diagram", "ugc_note"]
            else:
                styles = ["collage_2photo", "collage_3photo", "bignum_hero", "split_problem_fix", "checklist", "size_diagram", "ugc_note"]

            for i, style_name in enumerate(styles):
                pin_path = OUT_DIR / slug / f"pin-{i + 1}.png"
                pin_path.parent.mkdir(parents=True, exist_ok=True)
                hook = build_curiosity_hook(post, hooks[i % len(hooks)], style_name, i)

                if bgs and style_name == "collage_2photo":
                    doc = html_collage_2photo(post, hook, bgs)
                elif bgs and style_name == "collage_3photo":
                    doc = html_collage_3photo(post, hook, bgs)
                elif bgs and style_name == "bignum_hero":
                    doc = html_bignum_hero(post, hook, bgs)
                elif bgs and style_name == "split_problem_fix":
                    doc = html_problem_fix_split(post, hook, bgs)
                elif style_name == "size_diagram":
                    doc = html_size_diagram(post, hooks[min(1, len(hooks) - 1)])
                elif bgs and style_name == "ugc_note":
                    doc = html_ugc_note(post, hooks[0], bgs)
                else:
                    doc = html_checklist_pin(post, hook)

                page.set_content(doc, wait_until="load")
                page.screenshot(path=str(pin_path), type="png")

                queue.append(
                    {
                        "slug": slug,
                        "pin_index": i + 1,
                        "pin_style": style_name,
                        "image_path": str(pin_path),
                        "board": post.get("pinterestBoard", "Small Kitchen Organization Ideas"),
                        "pin_title": hook[:100],
                        "pin_description": f"{post['metaDescription']} Tap to see all {len(post['items'])} renter-friendly picks on {SITE_CONFIG['siteName']}."[:500],
                        "alt_text": f"{hook} — visual guide of practical small-space organization picks",
                        "destination_url": f"{base_url}/posts/{slug}/",
                        "status": "ready",
                    }
                )

        browser.close()

    (OUT_DIR / "schedule_queue.json").write_text(json.dumps(queue, indent=2, ensure_ascii=False), encoding="utf-8")
    with (OUT_DIR / "schedule_queue.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(queue[0].keys()) if queue else [])
        if queue:
            writer.writeheader()
            writer.writerows(queue)

    print(f"Generated {len(queue)} 2x-Retina HTML/CSS Pinterest Pins via Playwright into {OUT_DIR}")


if __name__ == "__main__":
    main()
