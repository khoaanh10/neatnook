"""
NeatNook Gumroad Funnel Upgrade Builder:
1. Generates 2 inside-page gallery previews (1280x720) for January Apartment Reset Kit ($5)
2. Generates 2 inside-page gallery previews (1280x720) for Calm Desk & Weekly Focus Reset Kit ($5)
3. Builds Product #3 (Free $0+ Lead Magnet):
   - NeatNook-Free-Measuring-Cheat-Sheet.pdf (2-page US Letter PDF)
   - cover-free-measuring-card.png (1280x720)
4. Builds Product #4 (Complete $7 Bundle — Save $3):
   - NeatNook-Complete-Home-Desk-Reset-Bundle.pdf (22-page combined US Letter PDF)
   - cover-complete-reset-bundle.png (1280x720)
   - preview-bundle-inside.png (1280x720)
"""
import importlib.util
import os
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
JAN_DIR = ROOT / "january-reset-kit"
DESK_DIR = ROOT / "calm-desk-reset-kit"
FREE_DIR = ROOT / "free-measuring-cheat-sheet" / "dist"
BUNDLE_DIR = ROOT / "complete-reset-bundle" / "dist"

FREE_DIR.mkdir(parents=True, exist_ok=True)
BUNDLE_DIR.mkdir(parents=True, exist_ok=True)

PW, PH = 1275, 1650
BG = "#FDFCF9"
TINT = "#F4EFE6"
CARD = "#FFFFFF"
INK = "#1A1917"
BODY = "#3A3631"
MUTED = "#6E685F"
RULE = "#DDD6CA"
ACCENT = "#2C4A3E"
WARM = "#A65336"


def load_font(style: str, size: int):
    paths = {
        "serif_b": [r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\timesbd.ttf"],
        "serif_i": [r"C:\Windows\Fonts\georgiai.ttf", r"C:\Windows\Fonts\timesi.ttf"],
        "serif": [r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\times.ttf"],
        "sans_b": [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"],
        "sans": [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"],
    }
    for p in paths[style]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def capture_kit_pages(script_path: Path) -> list[Image.Image]:
    """Run an existing build_kit.py and capture its rendered PIL Image pages cleanly."""
    captured: list[Image.Image] = []
    orig_save = Image.Image.save

    def hooked_save(self, fp, format=None, **params):
        if format == "PDF" or str(fp).lower().endswith(".pdf"):
            captured.append(self.copy())
            for im in params.get("append_images", []):
                captured.append(im.copy())
        return orig_save(self, fp, format=format, **params)

    spec = importlib.util.spec_from_file_location(script_path.parent.name.replace("-", "_"), script_path)
    mod = importlib.util.module_from_spec(spec)
    Image.Image.save = hooked_save
    try:
        spec.loader.exec_module(mod)
        mod.main()
    finally:
        Image.Image.save = orig_save
    return captured


def draw_shadow_page(canvas: Image.Image, page: Image.Image, x: int, y: int, target_w: int, border_color=RULE):
    th = int(target_w * (page.height / page.width))
    thumb = page.resize((target_w, th), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([x + 8, y + 10, x + target_w + 8, y + th + 10], radius=6, fill="#CFC7BA")
    canvas.paste(thumb, (x, y))
    d.rectangle([x, y, x + target_w, y + th], outline=border_color, width=2)
    return th


def make_inside_preview(kicker: str, title: str, bullets: list[str], left_page: Image.Image, right_page: Image.Image, out_path: Path):
    CW, CH = 1280, 720
    img = Image.new("RGB", (CW, CH), "#EDE7DC")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, CW, 12], fill=ACCENT)

    # Top header strip
    d.text((54, 34), kicker.upper(), font=load_font("sans_b", 18), fill=WARM)
    d.text((54, 60), title, font=load_font("serif_b", 38), fill=INK)

    # Left callout column
    y = 148
    for b in bullets:
        d.rounded_rectangle([54, y, 420, y + 84], radius=10, fill="#FAF7F2", outline=RULE, width=2)
        d.ellipse([72, y + 32, 84, y + 44], fill=ACCENT)
        ty = y + 16
        for line in textwrap.wrap(b, width=28)[:2]:
            d.text((98, ty), line, font=load_font("sans", 21), fill=BODY)
            ty += 28
        y += 102

    d.rounded_rectangle([54, CH - 84, 420, CH - 32], radius=26, fill=ACCENT)
    ft = "INSTANT PRINTABLE PDF  ·  US LETTER"
    fb = d.textbbox((0, 0), ft, font=load_font("sans_b", 17))
    d.text((54 + (366 - (fb[2] - fb[0])) // 2, CH - 69), ft, font=load_font("sans_b", 17), fill="#FFFFFF")

    # Right 2 crisp inside pages side-by-side
    draw_shadow_page(img, left_page, 466, 128, 376)
    draw_shadow_page(img, right_page, 868, 128, 376)

    img.save(out_path, "PNG", optimize=True)


def build_freebie_pages() -> list[Image.Image]:
    # Page 1: The Renter's Measure-Before-You-Buy Cheat Sheet (4 Zones)
    p1 = Image.new("RGB", (PW, PH), BG)
    d = ImageDraw.Draw(p1)
    d.rectangle([0, 0, PW, 22], fill=ACCENT)
    d.text((76, 56), "NEATNOOK FREE PRINTABLE  ·  SAVE BEFORE SHOPPING", font=load_font("sans_b", 21), fill=WARM)
    d.text((PW - 245, 56), "NEATNOOK", font=load_font("serif_b", 24), fill=INK)
    d.line([(76, 94), (PW - 76, 94)], fill=RULE, width=2)

    d.text((76, 118), "Measure-Before-You-Buy Cheat Sheet", font=load_font("serif_b", 52), fill=INK)
    d.text((76, 186), "Measure your tightest apartment zones once so every no-drill organizer fits on the first try.", font=load_font("sans", 24), fill=MUTED)

    zones = [
        (
            "01 · UNDER-SINK CABINET & P-TRAP",
            "Standard Fit: L-Rack 10.5\"–12\" W × 15.5\" max D",
            [
                "Left of drain pipe width:  _________ in",
                "Right of drain / disposal: _________ in",
                "Floor to lowest pipe/basin: ________ in",
                "Front lip to back valves:  _________ in",
            ],
            "Tip: Subtract 0.5\" from width so pull-out drawers clear cabinet hinges.",
        ),
        (
            "02 · STANDING & COMPACT DESK",
            "Standard Fit: C-Clamp 0.5\"–2.0\" thick · >=1.5\" rear lip",
            [
                "Desktop width × depth:  _____ × _____ in",
                "Desktop edge thickness:  ___________ in",
                "Rear overhang (no frame): __________ in",
                "Max standing height (+6\" slack): ___ in",
            ],
            "Tip: Mount 1 surge strip inside a clamp tray so only 1 cord drops to wall.",
        ),
        (
            "03 · NARROW ENTRYWAY & DOORS",
            "Standard Fit: Keep 32\"–36\" walkway · 6.7\"–9.5\" flip cabinet",
            [
                "Total hallway width:  ______________ in",
                "Max cabinet depth (width - 32\"): ___ in",
                "Baseboard thickness:  ______________ in",
                "Door thickness (1.35\"–1.6\"): _______ in",
            ],
            "Tip: Slide a US nickel (0.08\") above closed door before buying over-door hooks.",
        ),
        (
            "04 · NO-DRILL WALL SURFACE LIMITS",
            "Match mount to wall type so shelves never fall at 2 AM",
            [
                "Glossy Tile / Glass: 15–22 lb (clear acrylic pad)",
                "Painted Drywall: 5–8 lb (Command stretch strips)",
                "Steel Fridge / Door: 12–15 lb (industrial magnet)",
                "Matte / Textured Tile: Use floor-to-ceiling tension",
            ],
            "Tip: Degrease with 70% alcohol, avoid grout lines, cure 24h unweighted.",
        ),
    ]

    col_w = (PW - 152 - 28) // 2
    box_h = 560
    start_y = 248
    for idx, (ztitle, zspec, rows, ztip) in enumerate(zones):
        r, c = divmod(idx, 2)
        x0 = 76 + c * (col_w + 28)
        y0 = start_y + r * (box_h + 28)
        d.rounded_rectangle([x0, y0, x0 + col_w, y0 + box_h], radius=14, fill=CARD, outline=RULE, width=2)
        d.rounded_rectangle([x0, y0, x0 + col_w, y0 + 54], radius=14, fill=TINT)
        d.rectangle([x0, y0 + 38, x0 + col_w, y0 + 54], fill=TINT)
        d.text((x0 + 22, y0 + 14), ztitle, font=load_font("sans_b", 20), fill=ACCENT)

        d.text((x0 + 22, y0 + 70), zspec, font=load_font("sans_b", 19), fill=WARM)
        d.line([(x0 + 22, y0 + 104), (x0 + col_w - 22, y0 + 104)], fill=RULE, width=2)

        ry = y0 + 124
        for row in rows:
            d.text((x0 + 22, ry), row, font=load_font("sans", 22), fill=INK)
            ry += 78

        d.rounded_rectangle([x0 + 18, y0 + box_h - 102, x0 + col_w - 18, y0 + box_h - 18], radius=10, fill="#F3F7F5", outline="#C9DBD3", width=1)
        ty = y0 + box_h - 88
        for line in textwrap.wrap(ztip, width=44)[:2]:
            d.text((x0 + 30, ty), line, font=load_font("sans", 19), fill=ACCENT)
            ty += 28

    d.line([(76, PH - 90), (PW - 76, PH - 90)], fill=RULE, width=2)
    d.text((76, PH - 70), "NeatNook Small-Space Living  |  neatnook.cv  ·  Free Personal Use Printable", font=load_font("sans", 18), fill=MUTED)
    d.text((PW - 150, PH - 70), "Page 1 of 2", font=load_font("sans", 18), fill=MUTED)

    # Page 2: 7-Day 15-Minute Quick Reset + 8 Sample Minimalist Labels + Bundle Invite
    p2 = Image.new("RGB", (PW, PH), BG)
    d2 = ImageDraw.Draw(p2)
    d2.rectangle([0, 0, PW, 22], fill=ACCENT)
    d2.text((76, 56), "7-DAY QUICK RESET + SAMPLE LABELS", font=load_font("sans_b", 21), fill=WARM)
    d2.text((PW - 245, 56), "NEATNOOK", font=load_font("serif_b", 24), fill=INK)
    d2.line([(76, 94), (PW - 76, 94)], fill=RULE, width=2)

    d2.text((76, 118), "7-Day 15-Minute Apartment Reset", font=load_font("serif_b", 48), fill=INK)
    d2.text((76, 180), "High-impact daily wins to reclaim calm without buying expensive furniture.", font=load_font("sans", 23), fill=MUTED)

    days = [
        ("DAY 01 · KITCHEN COUNTERS", "Clear everything off counters; put back only daily coffee, soap, and cutting board."),
        ("DAY 02 · UNDER-SINK AUDIT", "Empty cabinet, wipe floor, toss dried sponges, measure left/right P-trap width."),
        ("DAY 03 · FRIDGE TOP-TO-BOTTOM", "Toss expired condiments; group grab-and-go snacks and produce into clear zones."),
        ("DAY 04 · DESK & LOOSE CORDS", "Clear desk to bare wood; clip daily charging cables and lift power strip off floor."),
        ("DAY 05 · ENTRYWAY DROP ZONE", "Limit door shoes to 2 pairs/person; add a key catchall dish or magnetic door ledge."),
        ("DAY 06 · BATHROOM VANITY", "Purge empty skincare bottles; move backups into a slim bin under the sink."),
        ("DAY 07 · 15-MIN CALM WALK", "Put away stray mugs, fold throw blankets, and print your sample labels below."),
    ]
    y = 240
    for day_lbl, desc in days:
        d2.rounded_rectangle([76, y, PW - 76, y + 66], radius=10, fill=CARD, outline=RULE, width=2)
        d2.rounded_rectangle([96, y + 20, 122, y + 46], radius=4, outline=ACCENT, width=2)
        d2.text((140, y + 10), day_lbl, font=load_font("sans_b", 18), fill=WARM)
        d2.text((140, y + 34), desc, font=load_font("sans", 20), fill=BODY)
        y += 76

    # 8 Sample Printable Labels
    y += 18
    d2.text((76, y), "8 Sample Minimalist Labels (Trim & Tape or Print on Sticker Paper)", font=load_font("serif_b", 32), fill=INK)
    y += 48
    samples = [
        ("Fresh Produce", "FRIDGE"), ("Condiments", "FRIDGE"), ("Coffee Beans", "PANTRY"), ("Dishwasher Pods", "UNDER SINK"),
        ("Laptop Charger", "DESK"), ("Monitor Power", "DESK"), ("Spare Cables", "TECH BIN"), ("Daily Keys", "ENTRYWAY"),
    ]
    lw = (PW - 152 - 3 * 18) // 4
    lh = 136
    for idx, (m_txt, s_txt) in enumerate(samples):
        r, c = divmod(idx, 4)
        lx = 76 + c * (lw + 18)
        ly = y + r * (lh + 18)
        d2.rectangle([lx, ly, lx + lw, ly + lh], fill="#FFFFFF", outline="#C5BEB2", width=2)
        d2.rectangle([lx + 10, ly + 10, lx + lw - 10, ly + lh - 10], outline=INK, width=2)
        d2.line([(lx + lw // 2 - 28, ly + 82), (lx + lw // 2 + 28, ly + 82)], fill=WARM, width=2)
        fm = load_font("serif_b", 24 if len(m_txt) <= 13 else 20)
        mb = d2.textbbox((0, 0), m_txt, font=fm)
        d2.text((lx + (lw - (mb[2] - mb[0])) // 2, ly + 36), m_txt, font=fm, fill=INK)
        fs = load_font("sans_b", 14)
        sb = d2.textbbox((0, 0), s_txt, font=fs)
        d2.text((lx + (lw - (sb[2] - sb[0])) // 2, ly + 94), s_txt, font=fs, fill=MUTED)

    # Bottom Upgrade Box -> Complete $7 Bundle
    by = PH - 270
    d2.rounded_rectangle([76, by, PW - 76, by + 156], radius=14, fill="#233A31")
    d2.text((110, by + 22), "WANT THE FULL 30-DAY PLAN + ALL 120 MINIMALIST LABELS?", font=load_font("sans_b", 20), fill="#E49A74")
    d2.text((110, by + 56), "Grab The Complete Home & Desk Reset Bundle — $7 (Save 30%)", font=load_font("serif_b", 32), fill="#FFFFFF")
    d2.text((110, by + 104), "Includes both full printable kits (22 US Letter pages): shop.neatnook.cv/l/complete-reset-bundle", font=load_font("sans", 22), fill="#DCE4DF")

    d2.line([(76, PH - 90), (PW - 76, PH - 90)], fill=RULE, width=2)
    d2.text((76, PH - 70), "NeatNook Small-Space Living  |  shop.neatnook.cv  ·  Free Personal Use Printable", font=load_font("sans", 18), fill=MUTED)
    d2.text((PW - 150, PH - 70), "Page 2 of 2", font=load_font("sans", 18), fill=MUTED)

    return [p1, p2]


def make_freebie_cover(free_pages: list[Image.Image], out_path: Path):
    CW, CH = 1280, 720
    img = Image.new("RGB", (CW, CH), "#EDE7DC")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, CW, 14], fill=ACCENT)

    d.rounded_rectangle([62, 62, 438, 108], radius=23, fill="#E3ECE8")
    d.text((88, 73), "FREE PRINTABLE PDF  ·  $0+", font=load_font("sans_b", 21), fill=ACCENT)

    y = 132
    for line in ["Apartment &", "Under-Sink", "Measuring Card"]:
        d.text((62, y), line, font=load_font("serif_b", 60), fill=INK)
        y += 72

    y += 18
    bullets = [
        "4 Exact Renter Clearance Cheat Sheets",
        "7-Day 15-Minute Quick Reset Starter",
        "8 Sample Minimalist Pantry & Cable Labels",
        "Instant US Letter PDF Download (2 Pages)",
    ]
    for b in bullets:
        d.ellipse([66, y + 9, 78, y + 21], fill=WARM)
        d.text((92, y), b, font=load_font("sans", 23), fill=BODY)
        y += 42

    d.rounded_rectangle([62, CH - 102, 420, CH - 46], radius=28, fill=INK)
    d.text((104, CH - 87), "NEATNOOK FREE STARTER", font=load_font("sans_b", 20), fill="#FFFFFF")

    draw_shadow_page(img, free_pages[1], 858, 128, 355)
    draw_shadow_page(img, free_pages[0], 598, 72, 380)

    img.save(out_path, "PNG", optimize=True)


def make_bundle_cover(jan_pages: list[Image.Image], desk_pages: list[Image.Image], out_path: Path):
    CW, CH = 1280, 720
    img = Image.new("RGB", (CW, CH), "#233A31")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, CW, 14], fill=WARM)

    d.rounded_rectangle([60, 56, 515, 102], radius=23, fill="#A65336")
    d.text((84, 67), "COMPLETE 2-IN-1 BUNDLE  ·  SAVE 30%", font=load_font("sans_b", 20), fill="#FFFFFF")

    y = 126
    for line in ["Complete Home", "& Calm Desk", "Reset Bundle"]:
        d.text((60, y), line, font=load_font("serif_b", 60), fill="#FAF7F2")
        y += 72

    d.text((60, 356), "22 Print-Ready Pages  ·  120 Minimalist Labels", font=load_font("sans_b", 24), fill="#E49A74")
    bullets = [
        "Full January Apartment Reset Kit (12 Pages)",
        "Full Calm Desk & Focus Reset Kit (10 Pages)",
        "72 Pantry/Fridge + 48 Cable/Drawer Labels",
        "Both $5 Kits Together for $7 (Save $3)",
    ]
    by = 410
    for b in bullets:
        d.ellipse([64, by + 10, 76, by + 22], fill="#E49A74")
        d.text((92, by), b, font=load_font("sans", 23), fill="#EFECE6")
        by += 44

    d.rounded_rectangle([60, CH - 98, 390, CH - 44], radius=27, fill="#FAF7F2")
    d.text((94, CH - 83), "NEATNOOK EDITION  ·  $7", font=load_font("sans_b", 20), fill=INK)

    # Right fanned previews from both kits
    draw_shadow_page(img, desk_pages[8], 930, 140, 290, border_color="#536B61")
    draw_shadow_page(img, desk_pages[0], 770, 96, 315, border_color="#536B61")
    draw_shadow_page(img, jan_pages[0], 598, 62, 335, border_color="#E49A74")

    img.save(out_path, "PNG", optimize=True)


def make_bundle_preview(jan_pages: list[Image.Image], desk_pages: list[Image.Image], out_path: Path):
    CW, CH = 1280, 720
    img = Image.new("RGB", (CW, CH), "#EDE7DC")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, CW, 12], fill=ACCENT)
    d.text((54, 30), "WHAT'S INSIDE THE 22-PAGE BUNDLE  ·  BOTH FULL KITS INCLUDED", font=load_font("sans_b", 19), fill=WARM)
    d.text((54, 58), "30-Day Calendar, Measuring Cards, Weekly Planner & 120 Labels", font=load_font("serif_b", 34), fill=INK)

    # 4 inside pages across
    pages4 = [jan_pages[1], jan_pages[6], desk_pages[3], desk_pages[8]]
    labels4 = ["30-Day Home Calendar", "72 Pantry & Fridge Labels", "Desk Measuring Card", "48 Cable & Drawer Labels"]
    pw = 274
    gap = 24
    sx = (CW - (pw * 4 + gap * 3)) // 2
    for i, (pg, lbl) in enumerate(zip(pages4, labels4)):
        px = sx + i * (pw + gap)
        th = draw_shadow_page(img, pg, px, 134, pw)
        tb = d.textbbox((0, 0), lbl, font=load_font("sans_b", 19))
        d.text((px + (pw - (tb[2] - tb[0])) // 2, 134 + th + 20), lbl, font=load_font("sans_b", 19), fill=ACCENT)

    d.rounded_rectangle([390, CH - 72, CW - 390, CH - 24], radius=24, fill=ACCENT)
    ft = "22 US LETTER PAGES  ·  INSTANT PDF DOWNLOAD"
    fb = d.textbbox((0, 0), ft, font=load_font("sans_b", 18))
    d.text(((CW - (fb[2] - fb[0])) // 2, CH - 59), ft, font=load_font("sans_b", 18), fill="#FFFFFF")

    img.save(out_path, "PNG", optimize=True)


def main():
    jan_pages = capture_kit_pages(JAN_DIR / "build_kit.py")
    desk_pages = capture_kit_pages(DESK_DIR / "build_kit.py")
    assert len(jan_pages) == 12, f"Expected 12 January pages, got {len(jan_pages)}"
    assert len(desk_pages) == 10, f"Expected 10 Desk pages, got {len(desk_pages)}"

    # 1. Inside-page previews for January Apartment Reset Kit ($5)
    make_inside_preview(
        "Inside Preview 1 of 2  ·  January Apartment Reset Kit",
        "30-Day Plan + Room Checklists",
        [
            "30-day 15-minute daily declutter calendar",
            "Under-sink & kitchen cabinet measuring card",
            "Bathroom, closet & entryway checklists",
            "Weekly maintenance & pantry restock tracker",
        ],
        jan_pages[1],
        jan_pages[2],
        JAN_DIR / "dist" / "preview-january-1.png",
    )
    make_inside_preview(
        "Inside Preview 2 of 2  ·  72 Printable Minimalist Labels",
        "Pantry, Fridge, Spices & Under-Sink",
        [
            "72 clean editorial labels across 6 sheets",
            "Covers dry goods, spices, snacks & fridge",
            "Light outer trim guides for clean scissors cuts",
            "Prints on plain or matte US Letter sticker paper",
        ],
        jan_pages[6],
        jan_pages[10],
        JAN_DIR / "dist" / "preview-january-2.png",
    )

    # 2. Inside-page previews for Calm Desk & Weekly Focus Kit ($5)
    make_inside_preview(
        "Inside Preview 1 of 2  ·  Calm Desk & Focus Kit",
        "Desk Measuring Card + Cable Audit",
        [
            "15-minute desk & zero-drill cable audit",
            "Exact desk, C-clamp & drawer measuring card",
            "Under-desk organizer shopping checklist",
            "Tech pouch & spare cord inventory tracker",
        ],
        desk_pages[1],
        desk_pages[3],
        DESK_DIR / "dist" / "preview-desk-1.png",
    )
    make_inside_preview(
        "Inside Preview 2 of 2  ·  Weekly Planner + 48 Labels",
        "Focus Planner + 48 Cable & Drawer Tags",
        [
            "Weekly Top-3 priorities & deep work sheet",
            "Daily 2-minute shutdown & Friday reset ritual",
            "24 minimalist cable & cord tags (Sheet 1)",
            "24 minimalist desk drawer & file labels (Sheet 2)",
        ],
        desk_pages[4],
        desk_pages[8],
        DESK_DIR / "dist" / "preview-desk-2.png",
    )

    # 3. Freebie $0+ Lead Magnet PDF + Cover
    free_pages = build_freebie_pages()
    free_pdf = FREE_DIR / "NeatNook-Free-Measuring-Cheat-Sheet.pdf"
    free_pages[0].save(free_pdf, "PDF", resolution=150.0, save_all=True, append_images=free_pages[1:])
    make_freebie_cover(free_pages, FREE_DIR / "cover-free-measuring-card.png")

    # 4. Complete $7 Bundle PDF (22 pages) + Cover + Preview
    bundle_pages = jan_pages + desk_pages
    bundle_pdf = BUNDLE_DIR / "NeatNook-Complete-Home-Desk-Reset-Bundle.pdf"
    bundle_pages[0].save(bundle_pdf, "PDF", resolution=150.0, save_all=True, append_images=bundle_pages[1:])
    make_bundle_cover(jan_pages, desk_pages, BUNDLE_DIR / "cover-complete-reset-bundle.png")
    make_bundle_preview(jan_pages, desk_pages, BUNDLE_DIR / "preview-bundle-inside.png")

    print(f"Built Freebie PDF ({len(free_pages)}p, {free_pdf.stat().st_size // 1024} KB)")
    print(f"Built Bundle PDF ({len(bundle_pages)}p, {bundle_pdf.stat().st_size // 1024} KB)")
    print("Built all 7 Gumroad cover & inside-page preview PNGs successfully.")


if __name__ == "__main__":
    main()
