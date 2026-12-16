import csv
import json
import os
import re
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SITE_CONFIG = json.loads((ROOT / "site" / "site.config.json").read_text(encoding="utf-8"))
POSTS_DIR = ROOT / "site" / "content" / "posts"
BG_DIR = Path(__file__).resolve().parent / "backgrounds"
OUT_DIR = Path(__file__).resolve().parent / "output"

W, H = 1000, 1500

FONT_PATHS = {
    "bold": [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
    ],
    "regular": [
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
    ],
    "serif_bold": [
        r"C:\Windows\Fonts\georgiab.ttf",
        r"C:\Windows\Fonts\timesbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
    ],
    "serif_italic": [
        r"C:\Windows\Fonts\georgiai.ttf",
        r"C:\Windows\Fonts\timesi.ttf",
        r"C:\Windows\Fonts\georgia.ttf",
    ],
}


def load_font(style: str, size: int) -> ImageFont.FreeTypeFont:
    for p in FONT_PATHS[style]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def get_brand_footer() -> str:
    if SITE_CONFIG.get("showDomainOnPins"):
        return SITE_CONFIG["baseUrl"].replace("https://", "").replace("http://", "").rstrip("/")
    return SITE_CONFIG["siteName"].upper()


def extract_lead_number(post: dict, headline: str) -> str:
    m = re.search(r"\b(\d{1,2})\b", headline)
    if m:
        return m.group(1).zfill(2)
    return str(len(post.get("items", []))).zfill(2)


def draw_wrapped(draw, text, font, box_x, box_y, max_chars, fill, line_spacing=1.18, align="left", box_w=W):
    lines = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=max_chars))
    y = box_y
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        lw = bbox[2] - bbox[0]
        lh = bbox[3] - bbox[1]
        x = box_x if align == "left" else box_x + (box_w - lw) // 2
        draw.text((x, y), line, font=font, fill=fill)
        y += int(lh * line_spacing) + 8
    return y


def find_backgrounds(slug: str):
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


def load_fit(path: Path, w: int, h: int) -> Image.Image:
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (w, h), method=Image.Resampling.LANCZOS)


def render_collage_2photo(post: dict, headline: str, bgs: list[Path], out_path: Path):
    """Style 1: High-CTR 2-Photo Vertical Collage + Center Editorial Band + Big Number."""
    img = Image.new("RGB", (W, H), "#FAF7F2")
    gap = 18
    half_h = (H - gap * 3) // 2
    p1 = load_fit(bgs[0], W - gap * 2, half_h)
    p2 = load_fit(bgs[1 % len(bgs)], W - gap * 2, half_h)
    img.paste(p1, (gap, gap))
    img.paste(p2, (gap, gap * 2 + half_h))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    band_top, band_bot = 495, 1005
    od.rounded_rectangle([54, band_top, W - 54, band_bot], radius=24, fill=(253, 251, 247, 246))
    od.rounded_rectangle([54, band_top, W - 54, band_bot], radius=24, outline=(218, 208, 194, 255), width=3)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)

    cat = (post.get("categoryLabel") or "ORGANIZATION").upper()
    f_cat = load_font("bold", 24)
    cb = d.textbbox((0, 0), cat, font=f_cat)
    cw = (cb[2] - cb[0]) + 44
    d.rounded_rectangle([(W - cw) // 2, band_top + 34, (W + cw) // 2, band_top + 82], radius=24, fill="#EFE5DA")
    d.text(((W - (cb[2] - cb[0])) // 2, band_top + 44), cat, font=f_cat, fill="#A65336")

    f_title = load_font("serif_bold", 58)
    draw_wrapped(d, headline, f_title, 90, band_top + 110, max_chars=23, fill="#1A1917", line_spacing=1.18, align="center", box_w=W - 180)

    cta_y = band_bot - 122
    d.rounded_rectangle([250, cta_y, W - 250, cta_y + 66], radius=33, fill="#2C4A3E")
    f_cta = load_font("bold", 26)
    ct = "READ THE GUIDE  \u2192"
    ctb = d.textbbox((0, 0), ct, font=f_cta)
    d.text(((W - (ctb[2] - ctb[0])) // 2, cta_y + 17), ct, font=f_cta, fill="#FFFFFF")

    br = get_brand_footer()
    f_br = load_font("bold", 20)
    brb = d.textbbox((0, 0), br, font=f_br)
    d.text(((W - (brb[2] - brb[0])) // 2, band_bot - 40), br, font=f_br, fill="#7A7267")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def render_collage_3photo(post: dict, headline: str, bgs: list[Path], out_path: Path):
    """Style 2: High-CTR 3-Photo Magazine Grid (1 large top + 2 side-by-side bottom) + Dark Ribbon."""
    img = Image.new("RGB", (W, H), "#FAF7F2")
    gap = 16
    top_h = 840
    bot_h = H - top_h - gap * 3
    bot_w = (W - gap * 3) // 2

    img.paste(load_fit(bgs[1 % len(bgs)], W - gap * 2, top_h), (gap, gap))
    img.paste(load_fit(bgs[0], bot_w, bot_h), (gap, top_h + gap * 2))
    img.paste(load_fit(bgs[2 % len(bgs)], bot_w, bot_h), (gap * 2 + bot_w, top_h + gap * 2))

    # Crisp dark ribbon right over the horizontal seam
    ribbon_top, ribbon_bot = 665, 1025
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle([0, ribbon_top, W, ribbon_bot], fill=(24, 24, 22, 232))
    od.rectangle([0, ribbon_top, W, ribbon_top + 6], fill=(184, 93, 59, 255))
    od.rectangle([0, ribbon_bot - 6, W, ribbon_bot], fill=(184, 93, 59, 255))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)

    num = extract_lead_number(post, headline)
    f_num = load_font("serif_bold", 118)
    d.text((62, ribbon_top + 92), num, font=f_num, fill="#E08E63")

    d.line([(235, ribbon_top + 56), (235, ribbon_bot - 56)], fill="#555049", width=3)

    cat = (post.get("categoryLabel") or "ORGANIZATION").upper()
    d.text((268, ribbon_top + 48), cat, font=load_font("bold", 24), fill="#E08E63")

    f_title = load_font("bold", 48)
    draw_wrapped(d, headline, f_title, 268, ribbon_top + 92, max_chars=23, fill="#FFFFFF", line_spacing=1.18)

    d.text((268, ribbon_bot - 54), f"TAP FOR ALL PICKS  ·  {get_brand_footer()}", font=load_font("regular", 22), fill="#D0C9BF")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def render_bignum_hero(post: dict, headline: str, bgs: list[Path], out_path: Path):
    """Style 3: Full-bleed Photo 3 + Dark Editorial Gradient + Huge Number Callout + CTA Pill."""
    base = load_fit(bgs[2 % len(bgs)], W, H).convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for yy in range(560, H):
        alpha = int(238 * ((yy - 560) / (H - 560)) ** 1.1)
        od.line([(0, yy), (W, yy)], fill=(18, 20, 18, alpha))
    img = Image.alpha_composite(base, overlay).convert("RGB")
    d = ImageDraw.Draw(img)

    num = extract_lead_number(post, headline)
    f_big = load_font("serif_bold", 136)
    d.text((68, 720), num, font=f_big, fill="#E08E63")

    cat = (post.get("categoryLabel") or "ORGANIZATION").upper()
    f_cat = load_font("bold", 25)
    cb = d.textbbox((0, 0), cat, font=f_cat)
    d.rounded_rectangle([264, 782, 264 + (cb[2] - cb[0]) + 44, 834], radius=26, fill="#A65336")
    d.text((286, 794), cat, font=f_cat, fill="#FFFFFF")

    f_title = load_font("bold", 60)
    draw_wrapped(d, headline, f_title, 68, 895, max_chars=22, fill="#FFFFFF", line_spacing=1.16)

    d.rounded_rectangle([68, H - 156, 460, H - 86], radius=35, fill="#FFFFFF")
    d.text((104, H - 138), "SEE ALL PICKS  \u2192", font=load_font("bold", 26), fill="#1A1917")

    br = get_brand_footer()
    f_br = load_font("bold", 22)
    brb = d.textbbox((0, 0), br, font=f_br)
    d.text((W - 68 - (brb[2] - brb[0]), H - 134), br, font=f_br, fill="#DCD5CB")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def render_polaroid_editorial(post: dict, headline: str, bgs: list[Path], out_path: Path):
    """Style 4: Kinfolk / Framed Gallery Polaroid Layout (Warm cream frame + clean photo + serif below)."""
    img = Image.new("RGB", (W, H), "#F4EFE6")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill="#2C4A3E")

    # Top subtle brand + category
    cat = (post.get("categoryLabel") or "ORGANIZATION").upper()
    d.text((70, 48), cat, font=load_font("bold", 24), fill="#A65336")
    br = get_brand_footer()
    f_br = load_font("serif_bold", 26)
    brb = d.textbbox((0, 0), br, font=f_br)
    d.text((W - 70 - (brb[2] - brb[0]), 46), br, font=f_br, fill="#1A1917")

    # Framed gallery photo
    photo = load_fit(bgs[1 % len(bgs)], W - 140, 820)
    d.rectangle([66, 106, W - 66, 934], fill="#FFFFFF", outline="#DDD5C9", width=3)
    img.paste(photo, (70, 110))

    # Crisp editorial serif title below photo
    f_title = load_font("serif_bold", 58)
    draw_wrapped(d, headline, f_title, 70, 975, max_chars=24, fill="#1A1917", line_spacing=1.18, align="center", box_w=W - 140)

    d.rounded_rectangle([260, H - 132, W - 260, H - 62], radius=35, fill="#1A1917")
    f_cta = load_font("bold", 26)
    ct = "SAVE & READ GUIDE  ->"
    ctb = d.textbbox((0, 0), ct, font=f_cta)
    d.text(((W - (ctb[2] - ctb[0])) // 2, H - 114), ct, font=f_cta, fill="#FFFFFF")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def render_checklist_pin(post: dict, headline: str, out_path: Path):
    """Style 5: High-Save Editorial Checklist Card."""
    img = Image.new("RGB", (W, H), "#233A31")
    d = ImageDraw.Draw(img)
    pad = 64
    d.rounded_rectangle([pad, pad, W - pad, H - pad], radius=32, fill="#FAF8F4")
    d.rounded_rectangle([pad + 48, pad + 48, pad + 210, pad + 58], radius=5, fill="#A65336")

    cat = (post.get("categoryLabel") or "ORGANIZATION").upper()
    f_pill = load_font("bold", 25)
    tb = d.textbbox((0, 0), cat, font=f_pill)
    pw = (tb[2] - tb[0]) + 44
    d.rounded_rectangle([pad + 48, pad + 90, pad + 48 + pw, pad + 142], radius=26, fill="#EAE1D6")
    d.text((pad + 70, pad + 101), cat, font=f_pill, fill="#A65336")

    y = draw_wrapped(d, headline, load_font("serif_bold", 62), pad + 48, pad + 182, max_chars=21, fill="#1A1917", line_spacing=1.16)
    y += 22
    d.line([(pad + 48, y), (W - pad - 48, y)], fill="#E2DAD0", width=3)
    y += 38

    f_item = load_font("bold", 31)
    f_sub = load_font("regular", 23)
    for idx, item in enumerate(post.get("items", [])[:4], start=1):
        cx, cy = pad + 72, y + 22
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill="#2C4A3E")
        f_num = load_font("bold", 23)
        nb = d.textbbox((0, 0), str(idx), font=f_num)
        d.text((cx - (nb[2] - nb[0]) // 2, cy - (nb[3] - nb[1]) // 2 - 2), str(idx), font=f_num, fill="#FFFFFF")
        wrapped_name = textwrap.wrap(item["name"], width=34)[:2]
        ny = y
        for line in wrapped_name:
            d.text((pad + 112, ny), line, font=f_item, fill="#1A1917")
            ny += 38
        d.text((pad + 112, ny + 4), item.get("badge", "Space-Saving Pick"), font=f_sub, fill="#6E685F")
        y = ny + 56
        if y > H - pad - 220:
            break

    cta_y = H - pad - 165
    d.rounded_rectangle([pad + 48, cta_y, W - pad - 48, cta_y + 82], radius=41, fill="#A65336")
    ct = "TAP TO SEE ALL PICKS  \u2192"
    f_cta = load_font("bold", 30)
    cb = d.textbbox((0, 0), ct, font=f_cta)
    d.text(((W - (cb[2] - cb[0])) // 2, cta_y + 22), ct, font=f_cta, fill="#FFFFFF")

    br = get_brand_footer()
    f_br = load_font("bold", 22)
    bb = d.textbbox((0, 0), br, font=f_br)
    d.text(((W - (bb[2] - bb[0])) // 2, H - pad - 56), br, font=f_br, fill="#6E685F")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def build_curiosity_hook(post: dict, hook: str, style_name: str, pin_idx: int = 0) -> str:
    """Create high-CTR pain-point / curiosity-gap headline variations for upcoming drip Pins."""
    if pin_idx == 0 and post.get("slug") in {
        "l-shaped-under-sink-organizer-pipe-guide",
        "deep-kitchen-cabinet-pull-out-organizers-under-30",
        "standing-desk-cable-management-renter-guide",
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


def find_problem_fix_pair(post: dict, bgs: list[Path]) -> tuple[Path, Path, str, str]:
    """Select genuine cluttered 'Before' + organized 'After' photos for maximum Pinterest CTR."""
    slug = post.get("slug", "")
    cat = (post.get("category") or "").lower()
    before_kitchen = BG_DIR / "_before-kitchen.jpg"
    after_undersink = BG_DIR / "_after-under-sink.jpg"
    before_desk = BG_DIR / "_before-desk.jpg"

    if "under-sink" in slug and before_kitchen.exists() and after_undersink.exists():
        return before_kitchen, bgs[0] if bgs else after_undersink, "BEFORE: PIPE CHAOS", "AFTER: SLIDING FIX"
    if cat == "kitchen" and before_kitchen.exists():
        return before_kitchen, bgs[0], "BEFORE: CABINET MESS", "AFTER: 10-MIN FIX"
    if cat == "desk" and before_desk.exists():
        return before_desk, bgs[0], "BEFORE: CORD TANGLED", "AFTER: ZERO-DRILL FIX"
    return bgs[0], bgs[1 % len(bgs)], "IDEA 01 · VERTICAL SPACE", "IDEA 02 · HIDDEN STORAGE"


def render_problem_fix_split(post: dict, headline: str, bgs: list[Path], out_path: Path):
    """Style 4: High-CTR Before/After & Problem->Fix Split Pin with True Clutter Contrast."""
    img = Image.new("RGB", (W, H), "#FAF7F2")
    gap = 16
    half_h = (H - gap * 3) // 2
    before_img, after_img, b1_text, b2_text = find_problem_fix_pair(post, bgs)
    p1 = load_fit(before_img, W - gap * 2, half_h)
    p2 = load_fit(after_img, W - gap * 2, half_h)
    img.paste(p1, (gap, gap))
    img.paste(p2, (gap, gap * 2 + half_h))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    od.rectangle([gap, gap, W - gap, gap + half_h], fill=(28, 24, 20, 26))

    f_badge = load_font("bold", 25)
    b1 = od.textbbox((0, 0), b1_text, font=f_badge)
    b1_w = (b1[2] - b1[0]) + 46
    b1_color = (178, 58, 38, 244) if b1_text.startswith("BEFORE") else (44, 74, 62, 242)
    od.rounded_rectangle([38, 38, 38 + b1_w, 92], radius=27, fill=b1_color)
    od.text((61, 50), b1_text, font=f_badge, fill=(255, 255, 255, 255))

    b2 = od.textbbox((0, 0), b2_text, font=f_badge)
    b2_w = (b2[2] - b2[0]) + 46
    od.rounded_rectangle([38, H - 98, 38 + b2_w, H - 44], radius=27, fill=(34, 84, 61, 246))
    od.text((61, H - 86), b2_text, font=f_badge, fill=(255, 255, 255, 255))

    # Slimmer center band (~22% height) so 78% of Before/After photos remain unobstructed
    band_top, band_bot = 580, 920
    od.rounded_rectangle([52, band_top, W - 52, band_bot], radius=24, fill=(253, 251, 247, 248))
    od.rounded_rectangle([52, band_top, W - 52, band_bot], radius=24, outline=(166, 83, 54, 225), width=3)

    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)

    f_title = load_font("serif_bold", 48)
    draw_wrapped(d, headline, f_title, 86, band_top + 32, max_chars=26, fill="#1A1917", line_spacing=1.14, align="center", box_w=W - 172)

    cta_text = f"SEE EXACT SIZES & {len(post.get('items', []))} PICKS  \u2192"
    f_cta = load_font("bold", 24)
    cb = d.textbbox((0, 0), cta_text, font=f_cta)
    cw = (cb[2] - cb[0]) + 52
    cta_y = band_bot - 84
    d.rounded_rectangle([(W - cw) // 2, cta_y, (W + cw) // 2, cta_y + 54], radius=27, fill="#A65336")
    d.text(((W - (cb[2] - cb[0])) // 2, cta_y + 13), cta_text, font=f_cta, fill="#FFFFFF")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def render_size_diagram(post: dict, headline: str, out_path: Path):
    """Style 6: 0%-AI Pure Vector Measuring Cheat Sheet / Size Diagram (Engineered for Pinterest Saves)."""
    img = Image.new("RGB", (W, H), "#F6F2EA")
    d = ImageDraw.Draw(img)

    # Subtle architectural blueprint border
    d.rounded_rectangle([36, 36, W - 36, H - 36], radius=24, fill="#FDFBF7", outline="#D6CEC0", width=3)
    d.rectangle([36, 36, W - 36, 54], fill="#2C4A3E")

    kicker = "MEASURING CHEAT SHEET  ·  SAVE BEFORE BUYING"
    f_kick = load_font("bold", 22)
    kb = d.textbbox((0, 0), kicker, font=f_kick)
    kw = (kb[2] - kb[0]) + 44
    d.rounded_rectangle([(W - kw) // 2, 82, (W + kw) // 2, 128], radius=23, fill="#EAE1D5")
    d.text(((W - (kb[2] - kb[0])) // 2, 92), kicker, font=f_kick, fill="#A65336")

    f_title = load_font("serif_bold", 50)
    y_after_title = draw_wrapped(d, headline, f_title, 76, 148, max_chars=25, fill="#1A1917", line_spacing=1.14, align="center", box_w=W - 152)

    # Pure vector schematic clearance box
    diag_top = max(335, y_after_title + 16)
    diag_bot = diag_top + 370
    d.rounded_rectangle([76, diag_top, W - 76, diag_bot], radius=18, fill="#F3EFE6", outline="#C5BCB0", width=2)

    cat = (post.get("category") or "").lower()
    f_dim = load_font("bold", 21)
    f_lbl = load_font("regular", 20)

    if cat == "kitchen":
        # Draw cabinet frame + center P-trap pipe + L-rack clearance zones
        cab_l, cab_t, cab_r, cab_b = 140, diag_top + 48, W - 140, diag_bot - 46
        d.rectangle([cab_l, cab_t, cab_r, cab_b], fill="#FFFFFF", outline="#2C4A3E", width=3)
        # Center PVC P-trap
        px = W // 2
        d.rectangle([px - 22, cab_t, px + 22, cab_t + 140], fill="#E6E1D8", outline="#6E685F", width=2)
        d.rounded_rectangle([px - 42, cab_t + 120, px + 42, cab_t + 178], radius=18, fill="#E6E1D8", outline="#6E685F", width=2)
        d.text((px - 38, cab_t + 186), "P-TRAP", font=f_dim, fill="#6E685F")
        # Left L-shaped sliding rack
        d.rounded_rectangle([cab_l + 24, cab_t + 54, px - 64, cab_b - 14], radius=8, fill="#EFE6DC", outline="#A65336", width=3)
        d.text((cab_l + 42, cab_t + 96), "2-TIER L-RACK", font=f_dim, fill="#A65336")
        d.text((cab_l + 42, cab_t + 128), "10.5\"–12\" W", font=f_lbl, fill="#1A1917")
        d.text((cab_l + 42, cab_t + 156), "15.5\" MAX D", font=f_lbl, fill="#1A1917")
        # Right slim caddy
        d.rounded_rectangle([px + 64, cab_t + 116, cab_r - 24, cab_b - 14], radius=8, fill="#E3ECE8", outline="#2C4A3E", width=3)
        d.text((px + 84, cab_t + 148), "SLIM BIN", font=f_dim, fill="#2C4A3E")
        d.text((px + 84, cab_t + 178), "6\"–8\" W", font=f_lbl, fill="#1A1917")
        d.text((cab_l + 18, diag_top + 14), "MEASURE LEFT/RIGHT FLOOR CLEARANCE + DEPTH BEFORE VALVES", font=load_font("bold", 19), fill="#2C4A3E")
    elif cat == "desk":
        # Draw compact desk cross-section + C-clamp tray + vertical stand
        dl, dt, dr, db = 140, diag_top + 96, W - 140, diag_top + 126
        d.rectangle([dl, dt, dr, db], fill="#D8C7B2", outline="#1A1917", width=3)
        d.rectangle([dl + 24, db, dl + 48, diag_bot - 36], fill="#6E685F")
        d.rectangle([dr - 48, db, dr - 24, diag_bot - 36], fill="#6E685F")
        d.text((dl + 16, diag_top + 54), "COMPACT DESK: 36\"–42\" W  x  18\"–20\" DEEP", font=f_dim, fill="#1A1917")
        # Under-desk clamp tray
        d.rounded_rectangle([dl + 170, db + 14, dr - 150, db + 96], radius=10, fill="#EFE6DC", outline="#A65336", width=3)
        d.text((dl + 205, db + 36), "NO-DRILL C-CLAMP TRAY (EDGE 0.5\"–1.8\")", font=load_font("bold", 19), fill="#A65336")
        d.text((dl + 170, db + 124), "ZERO FLOOR CORDS  ·  65W GaN HUB + CLIPS", font=f_lbl, fill="#2C4A3E")
    else:
        # Small apartment / Under-$30 3-zone clearance boxes (slug-specific where relevant)
        slug_str = post.get("slug", "")
        if "entryway" in slug_str or "shoe" in slug_str:
            zones = [
                ("WALKWAY CLEARANCE", "32\"–36\" PATH", "Keep hallway safe & open"),
                ("SLIM FLIP CABINET", "6.7\"–9.5\" DEEP", "Check 0.6\" baseboard notch"),
                ("OVER-DOOR HOOK", "1.35\"–1.6\" DOOR", "Test top gap with a coin"),
            ]
        elif "no-drill-wall" in slug_str:
            zones = [
                ("SMOOTH TILE / GLASS", "15–22 LB MAX", "Acrylic pad · skip grout"),
                ("PAINTED DRYWALL", "5–8 LB STRIPS", "Use stretch-release tabs"),
                ("STEEL FRIDGE / DOOR", "12–15 LB MAG", "Zero glue · instant hold"),
            ]
        else:
            zones = [
                ("DOOR HOOK FIT", "1.35\"–1.6\" THICK", "Check top gap (coin test)"),
                ("UNDER-BED CLEARANCE", "6.0\"–7.5\" HIGH", "Measure floor to rail"),
                ("TIGHT GAP CART", "5.5\"–6.5\" WIDE", "Subtract 0.5\" for baseboard"),
            ]
        zx = 104
        zw = (W - 208 - 36) // 3
        for zt, zm, zn in zones:
            d.rounded_rectangle([zx, diag_top + 48, zx + zw, diag_bot - 42], radius=14, fill="#FFFFFF", outline="#2C4A3E", width=2)
            d.text((zx + 16, diag_top + 82), zt, font=load_font("bold", 19), fill="#A65336")
            d.text((zx + 16, diag_top + 132), zm, font=load_font("bold", 26), fill="#1A1917")
            draw_wrapped(d, zn, load_font("regular", 19), zx + 16, diag_top + 186, max_chars=18, fill="#6E685F")
            zx += zw + 18

    # Fit & Size Checklist rows from quickTable or items
    ry = diag_bot + 34
    d.text((84, ry), "QUICK FIT & BUYING SPECS:", font=load_font("bold", 23), fill="#2C4A3E")
    ry += 44
    rows = post.get("quickTable") or []
    if rows:
        for idx, r in enumerate(rows[:4], start=1):
            label = r.get("name") or r.get("pick") or "Top Pick"
            spec = r.get("watchOut") or " · ".join(filter(None, [r.get("fits"), r.get("priceTier"), r.get("bestFor")]))
            d.rounded_rectangle([84, ry, W - 84, ry + 96], radius=14, fill="#F5F0E7", outline="#E2DAD0", width=2)
            d.text((108, ry + 14), f"0{idx}. {textwrap.shorten(label, width=40, placeholder='...')}", font=load_font("bold", 26), fill="#1A1917")
            d.text((108, ry + 54), textwrap.shorten(spec, width=58, placeholder="..."), font=load_font("regular", 22), fill="#5F584F")
            ry += 110
            if ry > H - 210:
                break
    else:
        for idx, item in enumerate(post.get("items", [])[:4], start=1):
            d.rounded_rectangle([84, ry, W - 84, ry + 96], radius=14, fill="#F5F0E7", outline="#E2DAD0", width=2)
            d.text((108, ry + 14), f"0{idx}. {item['name'][:38]}", font=load_font("bold", 26), fill="#1A1917")
            d.text((108, ry + 54), item.get("badge", "Renter-Friendly Fit"), font=load_font("regular", 22), fill="#5F584F")
            ry += 110
            if ry > H - 210:
                break

    cta_y = H - 156
    d.rounded_rectangle([130, cta_y, W - 130, cta_y + 72], radius=36, fill="#2C4A3E")
    ct = "SAVE CHEAT SHEET & SEE ALL PICKS  \u2192"
    f_cta = load_font("bold", 26)
    cb = d.textbbox((0, 0), ct, font=f_cta)
    d.text(((W - (cb[2] - cb[0])) // 2, cta_y + 20), ct, font=f_cta, fill="#FFFFFF")

    br = get_brand_footer()
    f_br = load_font("bold", 20)
    bb = d.textbbox((0, 0), br, font=f_br)
    d.text(((W - (bb[2] - bb[0])) // 2, H - 68), br, font=f_br, fill="#6E685F")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def render_ugc_note(post: dict, headline: str, bgs: list[Path], out_path: Path):
    """Style 7: Native Pinterest UGC Look (~78% unobstructed real photo + compact floating note pill)."""
    base = load_fit(bgs[0], W, H).convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    # Compact floating note pill at top (~17% height -> leaves >78% of real photo clean!)
    card_l, card_t, card_r, card_b = 44, 46, W - 44, 304
    od.rounded_rectangle([card_l, card_t + 6, card_r, card_b + 6], radius=26, fill=(18, 16, 14, 48))
    od.rounded_rectangle([card_l, card_t, card_r, card_b], radius=26, fill=(253, 251, 247, 244))

    # Small bottom-right native pill CTA
    cta_text = f"See all {len(post.get('items', []))} picks  \u2192"
    f_cta = load_font("bold", 25)
    cb = od.textbbox((0, 0), cta_text, font=f_cta)
    cw = (cb[2] - cb[0]) + 56
    od.rounded_rectangle([W - 44 - cw, H - 114, W - 44, H - 48], radius=33, fill=(26, 25, 23, 236))

    img = Image.alpha_composite(base, overlay).convert("RGB")
    d = ImageDraw.Draw(img)

    kicker = f"{(post.get('categoryLabel') or 'RENTER TESTED').upper()}  ·  NO DRILL"
    d.text((78, card_t + 26), kicker, font=load_font("bold", 21), fill="#A65336")

    f_title = load_font("bold", 44)
    wrapped = textwrap.wrap(headline, width=28)[:3]
    ty = card_t + 66
    for line in wrapped:
        d.text((78, ty), line, font=f_title, fill="#1A1917")
        ty += 54

    d.text((W - 44 - cw + 28, H - 96), cta_text, font=f_cta, fill="#FFFFFF")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG", optimize=True)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue = []
    base_url = SITE_CONFIG["baseUrl"].rstrip("/")

    lead_split_slugs = {
        "l-shaped-under-sink-organizer-pipe-guide",
        "deep-kitchen-cabinet-pull-out-organizers-under-30",
        "standing-desk-cable-management-renter-guide",
    }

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
            hook = build_curiosity_hook(post, hooks[i % len(hooks)], style_name, i)
            if bgs and style_name == "collage_2photo":
                render_collage_2photo(post, hook, bgs, pin_path)
            elif bgs and style_name == "collage_3photo":
                render_collage_3photo(post, hook, bgs, pin_path)
            elif bgs and style_name == "bignum_hero":
                render_bignum_hero(post, hook, bgs, pin_path)
            elif bgs and style_name == "split_problem_fix":
                render_problem_fix_split(post, hook, bgs, pin_path)
            elif style_name == "size_diagram":
                render_size_diagram(post, hooks[min(1, len(hooks) - 1)], pin_path)
            elif bgs and style_name == "ugc_note":
                render_ugc_note(post, hooks[0], bgs, pin_path)
            else:
                render_checklist_pin(post, hook, pin_path)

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

    (OUT_DIR / "schedule_queue.json").write_text(json.dumps(queue, indent=2, ensure_ascii=False), encoding="utf-8")
    with (OUT_DIR / "schedule_queue.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(queue[0].keys()) if queue else [])
        if queue:
            writer.writeheader()
            writer.writerows(queue)

    print(f"Generated {len(queue)} high-CTR collage & editorial Pinterest Pins into {OUT_DIR}")


if __name__ == "__main__":
    main()
