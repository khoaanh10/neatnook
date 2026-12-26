import base64
import mimetypes
import shutil
import subprocess
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BG_DIR = ROOT / "backgrounds"
VIDEO_OUT_DIR = ROOT / "output" / "videos"
FFMPEG = shutil.which("ffmpeg") or "ffmpeg"

def img_uri(rel_path: str) -> str:
    p = BG_DIR / rel_path
    mime, _ = mimetypes.guess_type(str(p))
    if not mime:
        mime = "image/jpeg"
    data = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Newsreader:ital,opsz,wght@0,6..72,600;0,6..72,700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  font-family: 'DM Sans', -apple-system, sans-serif;
  background: #FAF7F2;
  color: #1A1917;
}
.bg-img {
  position: absolute; inset: 0;
  width: 100%; height: 100%;
  object-fit: cover; object-position: center;
}
"""

def slide_photo(img_rel, step_badge, title, subtitle, pill_color="#A65336", card_accent="#2C4A3E", top_pos=False):
    uri = img_uri(img_rel)
    card_pos = "top: 150px;" if top_pos else "bottom: 185px;"
    grad = (
        "linear-gradient(180deg, rgba(20,18,16,0.58) 0%, rgba(20,18,16,0.08) 55%, rgba(20,18,16,0.35) 100%)"
        if top_pos
        else "linear-gradient(180deg, rgba(20,18,16,0.18) 0%, rgba(20,18,16,0.06) 42%, rgba(20,18,16,0.72) 100%)"
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.wrap {{ position: relative; width: 1080px; height: 1920px; }}
.shade {{ position: absolute; inset: 0; background: {grad}; }}
.badge {{
  position: absolute; top: 90px; left: 72px;
  background: {pill_color}; color: #fff;
  font-size: 28px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase;
  padding: 16px 32px; border-radius: 999px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.28);
}}
.card {{
  position: absolute; left: 60px; right: 60px; {card_pos}
  background: rgba(250,247,242,0.96);
  border-radius: 34px;
  padding: 46px 52px;
  border-top: 10px solid {card_accent};
  box-shadow: 0 28px 65px rgba(0,0,0,0.32);
}}
h1 {{
  font-family: 'Newsreader', Georgia, serif;
  font-size: 74px; line-height: 1.07; font-weight: 700;
  color: #1A1917; margin-bottom: 20px; letter-spacing: -0.015em;
}}
p {{ font-size: 36px; line-height: 1.38; color: #4A443E; font-weight: 500; }}
.brand {{
  position: absolute; bottom: 82px; left: 0; right: 0; text-align: center;
  font-size: 24px; font-weight: 700; letter-spacing: 0.18em; text-transform: uppercase;
  color: rgba(250,247,242,0.88);
}}
</style></head><body>
<div class="wrap">
  <img class="bg-img" src="{uri}">
  <div class="shade"></div>
  <div class="badge">{step_badge}</div>
  <div class="card">
    <h1>{title}</h1>
    <p>{subtitle}</p>
  </div>
  <div class="brand">NEATNOOK.CV</div>
</div>
</body></html>"""

def slide_specs_cta(kicker, title, specs, cta_text, accent="#2C4A3E", warm="#A65336"):
    rows = ""
    for k, v in specs:
        rows += f'<div class="row"><span class="k">{k}</span><span class="v">{v}</span></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}
.wrap {{
  width: 1080px; height: 1920px;
  background-color: #FAF7F2;
  background-image: radial-gradient(#D5CCC0 2.4px, transparent 2.4px);
  background-size: 38px 38px;
  padding: 150px 72px 140px;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.badge {{
  display: inline-block; background: {accent}; color: #fff;
  font-size: 28px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase;
  padding: 16px 32px; border-radius: 999px; margin-bottom: 34px;
}}
h1 {{
  font-family: 'Newsreader', Georgia, serif;
  font-size: 80px; line-height: 1.06; font-weight: 700;
  color: #1A1917; margin-bottom: 48px;
}}
.rows {{ display: flex; flex-direction: column; gap: 26px; }}
.row {{
  background: #FFFFFF; border: 3px solid #DDD4C7; border-radius: 26px;
  padding: 36px 40px; display: flex; justify-content: space-between; align-items: center;
  box-shadow: 0 12px 28px rgba(26,25,23,0.06);
}}
.k {{ font-size: 36px; font-weight: 700; color: #1A1917; }}
.v {{
  font-size: 34px; font-weight: 700; color: {warm};
  background: #EFE7DB; padding: 14px 26px; border-radius: 16px;
}}
.cta {{
  background: {accent}; color: #FAF7F2; border-radius: 30px;
  padding: 46px 52px; text-align: center;
  box-shadow: 0 22px 50px rgba(44,74,62,0.28);
}}
.cta-main {{ font-size: 46px; font-weight: 700; margin-bottom: 12px; }}
.cta-sub {{ font-size: 30px; color: #E5ECE8; letter-spacing: 0.04em; }}
</style></head><body>
<div class="wrap">
  <div>
    <div class="badge">{kicker}</div>
    <h1>{title}</h1>
    <div class="rows">{rows}</div>
  </div>
  <div class="cta">
    <div class="cta-main">{cta_text}</div>
    <div class="cta-sub">Save this Pin &amp; read the full guide on neatnook.cv</div>
  </div>
</div>
</body></html>"""

VIDEOS = [
    (
        "desk-cable-no-drill-video-pin.mp4",
        [
            slide_photo("_before-desk.jpg", "Before · Desk Clutter", "Tired of Tangled Desk Cords?", "Here is the 10-minute, zero-drill fix renters swear by.", pill_color="#A65336"),
            slide_photo("items/c-clamp-mesh-cable-tray.jpg", "Step 1 · Lift It", "Clamp a Steel Mesh Tray", "Holds your heavy surge protector off the floor — zero screws.", pill_color="#2C4A3E"),
            slide_photo("standing-desk-cable-management-renter-guide.jpg", "After · Clean Setup", "One Sleeve. Zero Visible Wires.", "Route every cord into a single clean drop sleeve down the leg.", pill_color="#2C4A3E"),
            slide_specs_cta(
                "Quick Fit Check",
                "Measure Before Buying",
                [("Desk Edge", "0.5\"–2.0\""), ("Rear Lip", "1.5\" min"), ("Standing Slack", "+6\" extra"), ("Tools Needed", "ZERO")],
                "Tap Link for Full Under-$30 Picks →"
            ),
        ],
    ),
    (
        "small-entryway-slim-storage-video-pin.mp4",
        [
            slide_photo("tiny-apartment-entryway-storage-hacks.jpg", "Tiny Apartment Hack", "No Foyer? No Problem.", "Build a calm shoe & key drop zone in under 24 inches.", pill_color="#A65336"),
            slide_photo("narrow-hallway-shoe-storage-tiny-entryway.jpg", "Step 1 · Go Slim", "Ultra-Slim Flip Cabinet", "Only 6.7\"–9.5\" deep so narrow hallways stay wide open.", pill_color="#2C4A3E"),
            slide_photo("items/command-entryway-key-ledge.jpg", "Step 2 · Eye Level", "Damage-Free Key & Mail Ledge", "Hangs in 3 minutes with Command strips or steel-door magnets.", pill_color="#2C4A3E"),
            slide_specs_cta(
                "Entryway Fit Rules",
                "Keep Your Hallway Open",
                [("Walking Path", "32\"–36\""), ("Cabinet Depth", "6.7\"–9.5\""), ("Door Top Gap", "0.08\" coin"), ("Drill Holes", "ZERO")],
                "Tap Link for 7 Entryway Fixes →"
            ),
        ],
    ),
    (
        "no-drill-wall-storage-under-30-video-pin.mp4",
        [
            slide_photo("renter-friendly-wall-storage-under-30.jpg", "Under $30 · Renters", "Need Wall Storage Without Drilling?", "Use these deposit-safe mounts that hold real weight.", pill_color="#A65336"),
            slide_photo("items/acrylic-floating-wall-shelves.jpg", "Idea #1 · Walls", "Clear Acrylic Floating Ledges", "Keeps small rooms airy using removable heavy-duty strips.", pill_color="#2C4A3E"),
            slide_photo("items/magnetic-fridge-spice-rack.jpg", "Idea #2 · Kitchen", "Industrial Magnetic Side Rack", "Holds up to 15 lb on steel fridges — zero glue ever.", pill_color="#2C4A3E"),
            slide_specs_cta(
                "Surface Weight Chart",
                "Match Mount to Wall",
                [("Painted Drywall", "5–8 lb max"), ("Tile / Glass", "15–22 lb"), ("Steel Fridge", "12–15 lb"), ("Cure Time", "24 Hours")],
                "Tap Link for All 8 Under-$30 Finds →"
            ),
        ],
    ),
]

def build_mp4(frame_paths, out_mp4: Path):
    # 4 slides * 2.5s each with 0.35s crossfade => ~8.95s smooth vertical 1080x1920 H.264 MP4
    dur = 2.5
    xf = 0.35
    cmd = [FFMPEG, "-y"]
    for fp in frame_paths:
        cmd += ["-loop", "1", "-t", str(dur), "-i", str(fp)]

    # Subtle zoom/scale normalize then chain xfade
    filters = []
    for i in range(len(frame_paths)):
        filters.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p[v{i}]")

    offset1 = dur - xf
    offset2 = offset1 + dur - xf
    offset3 = offset2 + dur - xf
    filters.append(f"[v0][v1]xfade=transition=fade:duration={xf}:offset={offset1:.2f}[x1]")
    filters.append(f"[x1][v2]xfade=transition=fade:duration={xf}:offset={offset2:.2f}[x2]")
    filters.append(f"[x2][v3]xfade=transition=fade:duration={xf}:offset={offset3:.2f}[outv]")

    cmd += [
        "-filter_complex", ";".join(filters),
        "-map", "[outv]",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",
        "-movflags", "+faststart",
        "-pix_fmt", "yuv420p",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def main():
    VIDEO_OUT_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            for out_name, slides in VIDEOS:
                frame_paths = []
                for idx, html in enumerate(slides):
                    fp = tmp_dir / f"{out_name}_{idx}.png"
                    page.set_content(html, wait_until="load")
                    page.evaluate("() => document.fonts.ready")
                    page.wait_for_timeout(150)
                    page.screenshot(path=str(fp), type="png")
                    frame_paths.append(fp)
                out_mp4 = VIDEO_OUT_DIR / out_name
                build_mp4(frame_paths, out_mp4)
                print(f"OK {out_name} ({out_mp4.stat().st_size // 1024} KB)")
            browser.close()

if __name__ == "__main__":
    main()
