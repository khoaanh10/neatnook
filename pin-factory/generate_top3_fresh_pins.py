import base64
import mimetypes
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BG_DIR = ROOT / "backgrounds"
OUT_DIR = ROOT / "output"

def img_uri(rel_path: str) -> str:
    p = BG_DIR / rel_path
    mime, _ = mimetypes.guess_type(str(p))
    if not mime:
        mime = "image/jpeg"
    data = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"

COMMON_CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,700;1,6..72,500&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 500px;
  height: 750px;
  overflow: hidden;
  font-family: 'DM Sans', -apple-system, sans-serif;
  background: #FAF7F2;
  color: #1A1917;
}
.serif { font-family: 'Newsreader', Georgia, serif; }
.badge {
  display: inline-block;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  padding: 5px 11px;
  border-radius: 999px;
}
.dotgrid {
  background-color: #FAF7F2;
  background-image: radial-gradient(#D5CCC0 1.2px, transparent 1.2px);
  background-size: 18px 18px;
}
"""

def render_pin_8_editorial(kicker, title, subtitle, pill_text, img_rel, accent="#2C4A3E", tag_bg="#A65336"):
    uri = img_uri(img_rel)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{COMMON_CSS}
.wrap {{ position: relative; width: 500px; height: 750px; }}
.bg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: center; }}
.shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,18,16,0.10) 0%, rgba(20,18,16,0.04) 40%, rgba(20,18,16,0.72) 100%); }}
.top-pill {{ position: absolute; top: 24px; left: 24px; background: {tag_bg}; color: #fff; font-size: 10px; font-weight: 700; letter-spacing: 0.13em; text-transform: uppercase; padding: 6px 13px; border-radius: 999px; box-shadow: 0 4px 14px rgba(0,0,0,0.22); }}
.card {{
  position: absolute; left: 22px; right: 22px; bottom: 26px;
  background: rgba(250,247,242,0.96);
  border-radius: 16px;
  padding: 20px 22px 18px;
  box-shadow: 0 18px 40px rgba(0,0,0,0.28);
  border-top: 4px solid {accent};
}}
.kicker {{ font-size: 10.5px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: {accent}; margin-bottom: 7px; }}
h1 {{ font-family: 'Newsreader', Georgia, serif; font-size: 29px; line-height: 1.09; font-weight: 700; color: #1A1917; margin-bottom: 8px; letter-spacing: -0.01em; }}
.sub {{ font-size: 12.5px; line-height: 1.42; color: #4C4640; margin-bottom: 12px; }}
.foot {{ display: flex; justify-content: space-between; align-items: center; border-top: 1px solid #E3DCD2; padding-top: 10px; }}
.pill {{ font-size: 11px; font-weight: 700; color: {accent}; }}
.brand {{ font-size: 10px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; color: #8A8177; }}
</style></head><body>
<div class="wrap">
  <img class="bg" src="{uri}">
  <div class="shade"></div>
  <div class="top-pill">{pill_text}</div>
  <div class="card">
    <div class="kicker">{kicker}</div>
    <h1>{title}</h1>
    <div class="sub">{subtitle}</div>
    <div class="foot">
      <span class="pill">Save for your setup &#8594;</span>
      <span class="brand">NeatNook Guide</span>
    </div>
  </div>
</div>
</body></html>"""

def render_pin_9_blueprint(kicker, title, subtitle, rows, footer_tip, accent="#2C4A3E", warm="#A65336"):
    rows_html = ""
    for num, label, spec, note in rows:
        rows_html += f"""
        <div class="row">
          <div class="num">{num}</div>
          <div class="txt">
            <div class="lbl">{label}</div>
            <div class="note">{note}</div>
          </div>
          <div class="spec">{spec}</div>
        </div>"""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{COMMON_CSS}
.wrap {{ width: 500px; height: 750px; padding: 26px 24px 22px; display: flex; flex-direction: column; justify-content: space-between; }}
.hdr {{ border-bottom: 2px solid {accent}; padding-bottom: 14px; }}
.badge {{ background: {accent}; color: #fff; margin-bottom: 10px; }}
h1 {{ font-family: 'Newsreader', Georgia, serif; font-size: 31px; line-height: 1.07; font-weight: 700; color: #1A1917; letter-spacing: -0.015em; margin-bottom: 7px; }}
.sub {{ font-size: 12.5px; color: #544D46; line-height: 1.4; }}
.rows {{ display: flex; flex-direction: column; gap: 11px; margin: 14px 0; }}
.row {{
  display: flex; align-items: center; gap: 12px;
  background: #FFFFFF;
  border: 1.5px solid #DDD4C7;
  border-radius: 12px;
  padding: 13px 14px;
  box-shadow: 0 4px 12px rgba(26,25,23,0.05);
}}
.num {{
  width: 28px; height: 28px; flex-shrink: 0;
  border-radius: 8px;
  background: #F0EAE0;
  color: {accent};
  font-weight: 700; font-size: 13px;
  display: flex; align-items: center; justify-content: center;
}}
.txt {{ flex: 1; min-width: 0; }}
.lbl {{ font-size: 13px; font-weight: 700; color: #1A1917; margin-bottom: 2px; }}
.note {{ font-size: 10.8px; color: #6B635B; line-height: 1.3; }}
.spec {{
  flex-shrink: 0;
  background: #EFE7DB;
  color: {warm};
  font-weight: 700;
  font-size: 11.5px;
  padding: 6px 10px;
  border-radius: 8px;
  border: 1px solid #E1D4C2;
  white-space: nowrap;
}}
.tip-box {{
  background: {accent};
  color: #FAF7F2;
  border-radius: 12px;
  padding: 13px 16px;
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
}}
.tip-txt {{ font-size: 11.5px; line-height: 1.38; }}
.tip-txt strong {{ color: #F2D7B6; }}
.save-pill {{
  flex-shrink: 0;
  background: #FAF7F2;
  color: {accent};
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  padding: 7px 10px;
  border-radius: 8px;
}}
</style></head><body class="dotgrid">
<div class="wrap">
  <div>
    <div class="hdr">
      <div class="badge">{kicker}</div>
      <h1>{title}</h1>
      <div class="sub">{subtitle}</div>
    </div>
    <div class="rows">{rows_html}</div>
  </div>
  <div class="tip-box">
    <div class="tip-txt"><strong>Renter Rule:</strong> {footer_tip}</div>
    <div class="save-pill">Save Chart</div>
  </div>
</div>
</body></html>"""

def render_pin_10_split(kicker, title, img_top, label_top, img_bot, label_bot, checklist, accent="#2C4A3E", warm="#A65336"):
    u1 = img_uri(img_top)
    u2 = img_uri(img_bot)
    checks_html = "".join(f'<div class="chk"><span>&#10003;</span> {c}</div>' for c in checklist)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{COMMON_CSS}
.wrap {{ width: 500px; height: 750px; background: #FAF7F2; padding: 20px 18px 18px; display: flex; flex-direction: column; gap: 12px; }}
.hdr {{ text-align: center; padding: 0 6px; }}
.badge {{ background: #EDE5D8; color: {warm}; margin-bottom: 6px; }}
h1 {{ font-family: 'Newsreader', Georgia, serif; font-size: 27px; line-height: 1.08; font-weight: 700; color: #1A1917; letter-spacing: -0.01em; }}
.grid {{ display: grid; grid-template-rows: 1fr 1fr; gap: 10px; flex: 1; min-height: 0; }}
.photo-box {{ position: relative; border-radius: 14px; overflow: hidden; border: 1.5px solid #DFD6C9; }}
.photo-box img {{ width: 100%; height: 100%; object-fit: cover; object-position: center; }}
.cap {{
  position: absolute; bottom: 10px; left: 10px;
  background: rgba(26,25,23,0.86); color: #FAF7F2;
  font-size: 11px; font-weight: 700; padding: 5px 11px; border-radius: 8px;
}}
.chk-bar {{
  background: #FFFFFF; border: 1.5px solid #DDD4C7; border-radius: 12px;
  padding: 11px 14px; display: flex; flex-direction: column; gap: 5px;
}}
.chk {{ font-size: 11.5px; color: #2D2A26; font-weight: 500; }}
.chk span {{ color: {accent}; font-weight: 700; margin-right: 6px; }}
</style></head><body>
<div class="wrap">
  <div class="hdr">
    <div class="badge">{kicker}</div>
    <h1>{title}</h1>
  </div>
  <div class="grid">
    <div class="photo-box">
      <img src="{u1}">
      <div class="cap">{label_top}</div>
    </div>
    <div class="photo-box">
      <img src="{u2}">
      <div class="cap">{label_bot}</div>
    </div>
  </div>
  <div class="chk-bar">{checks_html}</div>
</div>
</body></html>"""

PINS = [
    # --- WINNER 1: DESK CABLE (129 imp, +114 in 7d) ---
    (
        "how-to-hide-desk-cables-without-drilling", "pin-8.png",
        render_pin_8_editorial(
            kicker="January 2027 Desk Reset",
            title="Zero Hanging Cords Under Your Desk in 10 Minutes",
            subtitle="No screws, no drywall holes — just a C-clamp mesh tray, one drop sleeve, and magnetic cord clips under $30.",
            pill_text="Renter-Safe · No Drill",
            img_rel="standing-desk-cable-management-renter-guide.jpg",
            accent="#2C4A3E", tag_bg="#A65336",
        ),
    ),
    (
        "how-to-hide-desk-cables-without-drilling", "pin-9.png",
        render_pin_9_blueprint(
            kicker="Desk Cable Fit Chart",
            title="Under-Desk Cable Sizing Before You Buy",
            subtitle="Measure these 4 numbers once so your C-clamp tray & cords fit cleanly without drilling.",
            rows=[
                ("1", "Desk Edge Thickness", "0.5\"–2.0\"", "Check standard C-clamp jaw opening before ordering"),
                ("2", "Rear Lip Overhang", "1.5\" min", "Clear space behind any crossbar or drawer frame"),
                ("3", "Surge Protector Tray", "16\" × 4.5\"", "Fits 6–8 outlet strip + laptop power brick"),
                ("4", "Standing Desk Slack", "+6\" extra", "Loop slack at MAX standing height before zipping"),
            ],
            footer_tip="Always route power bricks off the floor — open steel mesh stops heat buildup & saves deposit.",
            accent="#2C4A3E", warm="#A65336",
        ),
    ),
    (
        "how-to-hide-desk-cables-without-drilling", "pin-10.png",
        render_pin_10_split(
            kicker="2 No-Drill Heroes",
            title="Pick the Right Under-Desk Mount for Your Desk",
            img_top="items/c-clamp-mesh-cable-tray.jpg",
            label_top="Heavy Power Strips → Clamp-On Mesh Tray",
            img_bot="items/j-channel-under-desk-raceway.jpg",
            label_bot="Thin / Blocked Edges → Adhesive J-Channel",
            checklist=[
                "Clean underside with rubbing alcohol before adhesive",
                "Run ONE main cord down the leg inside a zip sleeve",
                "Park daily USB-C tips with magnetic edge clips",
            ],
            accent="#2C4A3E", warm="#A65336",
        ),
    ),

    # --- WINNER 2: TINY ENTRYWAY (103 imp, 3 clicks, 1 outbound) ---
    (
        "tiny-apartment-entryway-storage-hacks", "pin-8.png",
        render_pin_8_editorial(
            kicker="Tiny Apartment Reset",
            title="No Foyer? Build a Calm Drop Zone in 24 Inches",
            subtitle="Hide 8–12 pairs of shoes behind an ultra-slim flip cabinet and keep keys off kitchen counters — deposit-safe.",
            pill_text="Fits Narrow Hallways",
            img_rel="narrow-hallway-shoe-storage-tiny-entryway.jpg",
            accent="#2C4A3E", tag_bg="#A65336",
        ),
    ),
    (
        "tiny-apartment-entryway-storage-hacks", "pin-9.png",
        render_pin_9_blueprint(
            kicker="Entryway Clearance Chart",
            title="Narrow Hallway Sizing Guide for Renters",
            subtitle="Don't buy bulky benches that block your front door. Use these exact US apartment dimensions.",
            rows=[
                ("1", "Clear Walking Path", "32\"–36\"", "Subtract cabinet depth from total hallway width"),
                ("2", "Slim Shoe Cabinet Depth", "6.7\"–9.5\"", "Flip-drawer cabinets fit tight halls easily"),
                ("3", "Over-Door Hook Gap", "0.08\" coin", "Slide a US nickel on top to test door clearance"),
                ("4", "Wall Key Ledge Depth", "4.0\" max", "Mount at 48\"–54\" eye level using Command strips"),
            ],
            footer_tip="Metal apartment front doors hold magnetic key racks in 2 seconds with zero adhesive or holes.",
            accent="#2C4A3E", warm="#A65336",
        ),
    ),
    (
        "tiny-apartment-entryway-storage-hacks", "pin-10.png",
        render_pin_10_split(
            kicker="No-Foyer Entryway Fix",
            title="Stop Shoe Piles & Lost Keys by the Door",
            img_top="narrow-hallway-shoe-storage-tiny-entryway-2.jpg",
            label_top="Vertical Flip Drawers Hide 8–12 Pairs",
            img_bot="items/command-entryway-key-ledge.jpg",
            label_bot="Damage-Free Ledge Holds Keys & Mail",
            checklist=[
                "Keep only daily-wear shoes right inside the door",
                "Use padded over-door hooks for coats & tote bags",
                "Add a drip-tray stand for wet umbrellas",
            ],
            accent="#2C4A3E", warm="#A65336",
        ),
    ),

    # --- WINNER 3: NO-DRILL WALL STORAGE UNDER $30 (98 imp, 2 saves, 1 outbound) ---
    (
        "renter-friendly-wall-storage-under-30", "pin-8.png",
        render_pin_8_editorial(
            kicker="Under $30 · Zero Holes",
            title="8 Damage-Free Wall Organizers Renters Actually Keep",
            subtitle="From clear acrylic ledges to industrial fridge magnets — add real vertical storage without touching a drill.",
            pill_text="Keep Your Deposit",
            img_rel="heavy-duty-no-drill-wall-organizers-under-25.jpg",
            accent="#2C4A3E", tag_bg="#A65336",
        ),
    ),
    (
        "renter-friendly-wall-storage-under-30", "pin-9.png",
        render_pin_9_blueprint(
            kicker="Surface & Weight Chart",
            title="Which No-Drill Mount Won't Fall Off Your Wall?",
            subtitle="Match the exact organizer adhesive to your apartment wall surface before hanging anything.",
            rows=[
                ("1", "Painted Drywall", "5–8 lb max", "Use stretch-release Command strips only"),
                ("2", "Smooth Tile / Glass", "15–22 lb", "Clear acrylic nano pads · skip grout lines"),
                ("3", "Steel Fridge Side", "12–15 lb", "Industrial magnetic rack · zero glue ever"),
                ("4", "Interior Door Back", "18–25 lb", "Padded over-door brackets for 1.5\" US doors"),
            ],
            footer_tip="Wait a full 24 hours before loading adhesive pads — hairdryer heat removes them cleanly at move-out.",
            accent="#2C4A3E", warm="#A65336",
        ),
    ),
    (
        "renter-friendly-wall-storage-under-30", "pin-10.png",
        render_pin_10_split(
            kicker="Deposit-Safe Under $30",
            title="2 Vertical Storage Upgrades That Need Zero Screws",
            img_top="items/acrylic-floating-wall-shelves.jpg",
            label_top="Clear Acrylic Ledges for Daily Essentials",
            img_bot="items/magnetic-fridge-spice-rack.jpg",
            label_bot="Magnetic Side Rack Frees Tiny Counters",
            checklist=[
                "Avoid putting heavy ceramic jars on painted drywall",
                "Wipe oil & dust off tile with rubbing alcohol first",
                "Store spices, towels & mail vertically off counters",
            ],
            accent="#2C4A3E", warm="#A65336",
        ),
    ),
]

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 500, "height": 750}, device_scale_factor=2)
        for slug, filename, html in PINS:
            out_path = OUT_DIR / slug / filename
            out_path.parent.mkdir(parents=True, exist_ok=True)
            page.set_content(html, wait_until="load")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(150)
            page.screenshot(path=str(out_path), type="png")
            print(f"OK {slug}/{filename} ({out_path.stat().st_size // 1024} KB)")
        browser.close()

if __name__ == "__main__":
    main()
