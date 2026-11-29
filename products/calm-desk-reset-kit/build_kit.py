"""
NeatNook Digital Product Builder #2:
Generates a 10-page print-ready US Letter PDF:
  "The Calm Desk & Weekly Focus Reset Kit + 48 Minimalist Cable & Drawer Labels"
Plus a 1280x720 Gumroad cover image and a 1000x1500 Pinterest Pin.
"""
import os
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path(__file__).resolve().parent / "dist"
OUT_DIR.mkdir(parents=True, exist_ok=True)

PW, PH = 1275, 1650  # US Letter 150 DPI
BG = "#FDFCF9"
TINT = "#F3EFE8"
INK = "#1A1917"
BODY = "#3A3631"
MUTED = "#6E685F"
RULE = "#DDD6CA"
ACCENT = "#2C4A3E"
WARM = "#A65336"


def font(style: str, size: int):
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


def new_page(kicker: str = "", page_num: int = 0):
    img = Image.new("RGB", (PW, PH), BG)
    d = ImageDraw.Draw(img)
    if kicker:
        d.text((88, 62), kicker.upper(), font=font("sans_b", 20), fill=WARM)
        d.text((PW - 260, 62), "NEATNOOK", font=font("serif_b", 22), fill=INK)
        d.line([(88, 102), (PW - 88, 102)], fill=RULE, width=2)
    if page_num > 0:
        d.line([(88, PH - 96), (PW - 88, PH - 96)], fill=RULE, width=2)
        d.text((88, PH - 78), "The Calm Desk & Weekly Focus Reset Kit  |  For personal use only", font=font("sans", 18), fill=MUTED)
        pt = f"Page {page_num}"
        tb = d.textbbox((0, 0), pt, font=font("sans", 18))
        d.text((PW - 88 - (tb[2] - tb[0]), PH - 78), pt, font=font("sans", 18), fill=MUTED)
    return img, d


def draw_checkbox(d, x, y, size=24):
    d.rounded_rectangle([x, y, x + size, y + size], radius=4, outline=ACCENT, width=2)


def make_cover():
    img = Image.new("RGB", (PW, PH), "#EFECE5")
    d = ImageDraw.Draw(img)
    d.rectangle([54, 54, PW - 54, PH - 54], fill=BG, outline=RULE, width=3)
    d.rectangle([54, 54, PW - 54, 74], fill=ACCENT)

    d.text((120, 148), "NEATNOOK  ·  WORKSPACE PRINTABLE EDITION", font=font("sans_b", 23), fill=WARM)
    d.line([(120, 194), (380, 194)], fill=WARM, width=4)

    f_h1 = font("serif_b", 92)
    y = 248
    for line in ["The Calm Desk", "& Weekly Focus", "Reset Kit"]:
        d.text((120, y), line, font=f_h1, fill=INK)
        y += 112

    f_sub = font("sans", 30)
    y += 26
    for line in textwrap.wrap(
        "A 10-page minimalist workspace reset system: 15-minute desk & cable audit, weekly top-3 focus planner, Friday shutdown ritual, and 48 printable cable & drawer labels.",
        width=48,
    ):
        d.text((120, y), line, font=f_sub, fill=MUTED)
        y += 46

    box_top = 860
    d.rounded_rectangle([120, box_top, PW - 120, box_top + 480], radius=16, fill=TINT)
    d.text((168, box_top + 42), "WHAT'S INSIDE THIS 10-PAGE WORKSPACE KIT", font=font("sans_b", 22), fill=ACCENT)
    d.line([(168, box_top + 82), (PW - 168, box_top + 82)], fill=RULE, width=2)

    inside = [
        ("01", "15-Minute Desk & Surface Declutter Checklist"),
        ("02", "Zero-Drill Cable Audit & Power Strip Map"),
        ("03", "Desk Measurement Card (Before Buying Organizers)"),
        ("04", "Weekly Top-3 Priorities & Deep Work Time-Block Sheet"),
        ("05", "Daily 2-Minute Shutdown & Friday Paper Reset Ritual"),
        ("06", "48 Printable Minimalist Cable Tags & Desk Drawer Labels"),
    ]
    iy = box_top + 114
    for num, desc in inside:
        d.text((168, iy), num, font=font("serif_i", 28), fill=WARM)
        d.text((228, iy + 2), desc, font=font("sans", 25), fill=INK)
        iy += 56

    d.text((120, PH - 160), "US LETTER (8.5 x 11 IN)  ·  PRINT ON PLAIN OR FULL-SHEET STICKER PAPER", font=font("sans_b", 20), fill=MUTED)
    return img


def make_checklist_page(kicker, title, subtitle, sections, page_num):
    img, d = new_page(kicker, page_num)
    d.text((88, 128), title, font=font("serif_b", 48), fill=INK)
    d.text((88, 194), subtitle, font=font("sans", 23), fill=MUTED)

    y = 264
    for sec_title, items in sections:
        d.rounded_rectangle([88, y, PW - 88, y + 48], radius=8, fill=TINT)
        d.text((112, y + 10), sec_title.upper(), font=font("sans_b", 21), fill=ACCENT)
        y += 68
        for item in items:
            draw_checkbox(d, 108, y + 4, 24)
            d.text((150, y + 1), item, font=font("sans", 24), fill=BODY)
            y += 46
        y += 22
    return img


def make_measurement_card(page_num):
    img, d = new_page("Desk Measuring Card", page_num)
    d.text((88, 128), "Measure Before You Buy", font=font("serif_b", 50), fill=INK)
    d.text((88, 194), "Record your exact desk & drawer specs once so every organizer fits on the first try.", font=font("sans", 23), fill=MUTED)

    fields = [
        ("Desktop Surface", ["Total Width (in):", "Total Depth (in):", "Edge Thickness (for C-clamps):", "Back Lip / Overhang Depth:"]),
        ("Under-Desk & Cable Zone", ["Clearance Under Desk (in):", "Distance to Nearest Wall Outlet:", "Number of Power Bricks to Hide:", "Cable Tray Max Width:"]),
        ("Desk Drawers (Interior Only)", ["Drawer 1 (W x D x H):", "Drawer 2 (W x D x H):", "Monitor Stand Footprint:", "Lamp / Light Bar Mount Type:"]),
    ]
    y = 268
    for sec, rows in fields:
        d.rounded_rectangle([88, y, PW - 88, y + 360], radius=14, fill=TINT, outline=RULE, width=2)
        d.text((120, y + 26), sec.upper(), font=font("sans_b", 22), fill=ACCENT)
        d.line([(120, y + 62), (PW - 120, y + 62)], fill=RULE, width=2)
        ry = y + 92
        for label in rows:
            d.text((120, ry), label, font=font("sans", 24), fill=INK)
            d.line([(560, ry + 30), (PW - 120, ry + 30)], fill=MUTED, width=2)
            ry += 64
        y += 392
    return img


def make_weekly_focus_planner(page_num):
    img, d = new_page("Weekly Focus Planner", page_num)
    d.text((88, 128), "Weekly Top-3 & Calm Desk Plan", font=font("serif_b", 48), fill=INK)
    d.text((88, 192), "Week of: __________________________   Theme: ________________________________", font=font("sans", 23), fill=MUTED)

    # Top 3 Priorities box
    d.rounded_rectangle([88, 250, PW - 88, 470], radius=14, fill=TINT, outline=RULE, width=2)
    d.text((118, 274), "THIS WEEK'S NON-NEGOTIABLE TOP 3", font=font("sans_b", 21), fill=WARM)
    for i in range(3):
        yy = 324 + i * 44
        draw_checkbox(d, 118, yy + 2, 24)
        d.text((156, yy), f"{i + 1}.", font=font("serif_b", 24), fill=ACCENT)
        d.line([(195, yy + 28), (PW - 120, yy + 28)], fill=RULE, width=2)

    # Mon-Fri grid
    days = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "WEEKEND RESET"]
    col_w = (PW - 176 - 24) // 2
    row_h = 310
    start_y = 504
    for idx, day in enumerate(days):
        col = idx % 2
        row = idx // 2
        x0 = 88 + col * (col_w + 24)
        y0 = start_y + row * (row_h + 22)
        d.rounded_rectangle([x0, y0, x0 + col_w, y0 + row_h], radius=12, fill=BG, outline=RULE, width=2)
        d.rectangle([x0, y0, x0 + col_w, y0 + 46], fill=TINT)
        d.text((x0 + 20, y0 + 11), day, font=font("sans_b", 20), fill=ACCENT)
        for j in range(5):
            ly = y0 + 70 + j * 44
            draw_checkbox(d, x0 + 20, ly + 2, 20)
            d.line([(x0 + 54, ly + 24), (x0 + col_w - 20, ly + 24)], fill=RULE, width=2)
    return img


def make_label_sheet(title, kicker, labels, page_num):
    img, d = new_page(kicker, page_num)
    d.text((88, 124), title, font=font("serif_b", 44), fill=INK)
    d.text((88, 184), "Print on full-sheet sticker paper or cardstock and trim along the thin outer border.", font=font("sans", 22), fill=MUTED)

    cols, rows = 3, 8
    margin_x, top_y = 88, 244
    gap_x, gap_y = 24, 20
    cw = (PW - margin_x * 2 - gap_x * (cols - 1)) // cols
    ch = (PH - top_y - 130 - gap_y * (rows - 1)) // rows

    f_lbl = font("serif_b", 24)
    f_sub = font("sans_b", 13)
    for idx, text in enumerate(labels[:24]):
        r, c = divmod(idx, cols)
        x0 = margin_x + c * (cw + gap_x)
        y0 = top_y + r * (ch + gap_y)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10, fill="#FFFFFF", outline=INK, width=2)
        d.rounded_rectangle([x0 + 8, y0 + 8, x0 + cw - 8, y0 + ch - 8], radius=6, outline=RULE, width=1)
        tb = d.textbbox((0, 0), text, font=f_lbl)
        tx = x0 + (cw - (tb[2] - tb[0])) // 2
        ty = y0 + (ch - (tb[3] - tb[1])) // 2 - 10
        d.text((tx, ty), text, font=f_lbl, fill=INK)
        sub = "NEATNOOK WORKSPACE"
        sb = d.textbbox((0, 0), sub, font=f_sub)
        d.text((x0 + (cw - (sb[2] - sb[0])) // 2, y0 + ch - 30), sub, font=f_sub, fill=WARM)
    return img


def make_gumroad_cover(pages):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), "#EFECE5")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=ACCENT)

    d.text((64, 72), "NEATNOOK DIGITAL PRINTABLE", font=font("sans_b", 20), fill=WARM)
    y = 118
    for line in ["The Calm Desk", "& Weekly Focus", "Reset Kit"]:
        d.text((64, y), line, font=font("serif_b", 62), fill=INK)
        y += 74

    d.text((64, 366), "10-Page US Letter PDF  ·  Instant Download", font=font("sans_b", 24), fill=ACCENT)
    bullets = [
        "15-Min Desk & Zero-Drill Cable Audit",
        "Weekly Top-3 Priorities & Shutdown Ritual",
        "Desk Measurement Card + Paper Reset Guide",
        "48 Minimalist Cable & Drawer Labels",
    ]
    by = 424
    for b in bullets:
        d.ellipse([68, by + 9, 80, by + 21], fill=WARM)
        d.text((94, by), b, font=font("sans", 23), fill=BODY)
        by += 44

    # 3 overlapping page previews on the right
    preview_idxs = [0, 4, 8]
    positions = [(660, 110, 290), (810, 68, 310), (960, 140, 280)]
    for pidx, (px, py, pw) in zip(preview_idxs, positions):
        p = pages[pidx]
        ph = int(pw * PH / PW)
        thumb = p.resize((pw, ph), Image.Resampling.LANCZOS)
        d.rounded_rectangle([px + 10, py + 12, px + pw + 10, py + ph + 12], radius=8, fill="#D5CFC3")
        img.paste(thumb, (px, py))
        d.rectangle([px, py, px + pw, py + ph], outline=RULE, width=2)

    img.save(OUT_DIR / "cover-calm-desk-reset-kit.png", "PNG", optimize=True)


def make_pin_image(pages):
    W, H = 1000, 1500
    img = Image.new("RGB", (W, H), "#F4EFE6")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 18], fill=ACCENT)

    d.rounded_rectangle([290, 64, 710, 118], radius=27, fill="#E8DED2")
    t = "PRINTABLE PDF  ·  $5"
    tb = d.textbbox((0, 0), t, font=font("sans_b", 24))
    d.text(((W - (tb[2] - tb[0])) // 2, 76), t, font=font("sans_b", 24), fill=WARM)

    y = 152
    for line in ["The Calm Desk", "& Weekly Focus", "Reset Kit"]:
        lb = d.textbbox((0, 0), line, font=font("serif_b", 72))
        d.text(((W - (lb[2] - lb[0])) // 2, y), line, font=font("serif_b", 72), fill=INK)
        y += 86

    sub = "10-Page Printable + 48 Minimalist Cable & Drawer Labels"
    sb = d.textbbox((0, 0), sub, font=font("sans", 27))
    d.text(((W - (sb[2] - sb[0])) // 2, y + 14), sub, font=font("sans", 27), fill=MUTED)

    # Show 2 crisp preview pages
    p1 = pages[0].resize((410, 530), Image.Resampling.LANCZOS)
    p2 = pages[8].resize((410, 530), Image.Resampling.LANCZOS)
    d.rounded_rectangle([88, 528, 498, 1058], radius=8, fill="#D6CFC2")
    img.paste(p1, (76, 516))
    d.rounded_rectangle([528, 608, 938, 1138], radius=8, fill="#D6CFC2")
    img.paste(p2, (516, 596))

    d.rounded_rectangle([140, 1230, 860, 1326], radius=48, fill=ACCENT)
    cta = "GET THE INSTANT PDF KIT  ->"
    cb = d.textbbox((0, 0), cta, font=font("sans_b", 32))
    d.text(((W - (cb[2] - cb[0])) // 2, 1258), cta, font=font("sans_b", 32), fill="#FFFFFF")

    br = "NEATNOOK"
    bb = d.textbbox((0, 0), br, font=font("sans_b", 24))
    d.text(((W - (bb[2] - bb[0])) // 2, 1384), br, font=font("sans_b", 24), fill=MUTED)

    img.save(OUT_DIR / "pin-calm-desk-reset-kit.png", "PNG", optimize=True)


def main():
    p1 = make_cover()
    p2 = make_checklist_page(
        "Step 1 · Surface Reset",
        "15-Minute Desk Declutter Checklist",
        "Clear every distraction from your line of sight so your workspace feels calm immediately.",
        [
            ("Minutes 1–5: Strip to Bare Wood", [
                "Remove every mug, wrapper, sticky note, and stray charger from the desktop",
                "Wipe surface, monitor stand, keyboard, and mouse with a microfiber cloth",
                "Keep only 4 daily essentials on top: screen, keyboard/mouse, water, notepad",
            ]),
            ("Minutes 6–10: Tame Drawers & Papers", [
                "Recycle expired receipts, junk mail, and dried-out pens immediately",
                "Place active weekly papers upright in a 3-slot vertical file (no flat piles)",
                "Group pens, sticky notes, and clips into small non-slip drawer trays",
            ]),
            ("Minutes 11–15: Visual Calm Upgrade", [
                "Move spare chargers, dongles, and adapters into one zippered tech pouch",
                "Mount headphones and work tote under the desk edge with a C-clamp hook",
                "Reset chair, lighting, and desk mat so the space invites focused work",
            ]),
        ],
        2,
    )
    p3 = make_checklist_page(
        "Step 2 · Zero-Drill Cable Audit",
        "Under-Desk Cable & Power Strip Map",
        "Hide every dangling wire in 10 minutes without drilling a single screw into rental desks.",
        [
            ("Consolidate Your Power Bricks", [
                "Unplug all stray cords and sort by: Always Plugged In vs. Daily Charger",
                "Mount one surge protector inside a clamp-on under-desk tray (zero floor wires)",
                "Replace 3–4 wall bricks with one 65W GaN multi-port USB-C charging hub",
            ]),
            ("Route & Label Every Cord", [
                "Bundle monitor + power cables inside one flexible neoprene zip sleeve",
                "Stick 4–6 magnetic cable clips along the back edge for daily phone/laptop tips",
                "Wrap excess slack with reusable silicone ties and tag both ends with labels",
            ]),
            ("Final Zero-Dangle Check", [
                "Step back 6 feet and confirm zero wires hang below the desk skirt",
                "Verify power strip switch is reachable for easy one-click shutoff",
            ]),
        ],
        3,
    )
    p4 = make_measurement_card(4)
    p5 = make_weekly_focus_planner(5)
    p6 = make_checklist_page(
        "Daily & Weekly Rituals",
        "2-Minute Shutdown & Friday Paper Reset",
        "The reason desks get messy is lack of a 2-minute closing habit. Pin this beside your monitor.",
        [
            ("Daily 2-Minute Workday Shutdown", [
                "Close extra browser tabs and write tomorrow's #1 task on a single index card",
                "Return pens, scissors, and headphones to their drawer or under-desk hook",
                "Remove coffee mugs and water glasses to the kitchen sink",
                "Stand laptop vertically or close lid — signal to your brain that work is done",
            ]),
            ("Friday 5-Minute Paper & Digital Reset", [
                "Empty your vertical Action paper slot: recycle done sheets, file keepers",
                "Clear computer Desktop folder and Downloads folder into Archive/Trash",
                "Wipe keyboard, trackpad, and monitor screen for a crisp Monday start",
                "Pre-fill next week's Top-3 Priorities on your Weekly Focus Planner",
            ]),
        ],
        6,
    )
    p7 = make_checklist_page(
        "Budget Desk Upgrade Guide",
        "Small-Desk Organizer Shopping Checklist",
        "Only buy what solves a real friction point — every item below fits tight 36-inch desks under $30.",
        [
            ("Tier 1: High-Impact Essentials (Start Here)", [
                "No-drill C-clamp under-desk cable tray (hides power strip & bricks)",
                "Magnetic desk-edge cable clips (6-pack, stops cords dropping behind desk)",
                "Compact felt desk mat (24 x 12 in, defines keyboard zone cleanly)",
                "360-degree clamp-on under-desk headphone & tote hook",
            ]),
            ("Tier 2: Surface Multipliers (Tiny Bedroom Desks)", [
                "Vertical aluminum laptop stand (reclaims 70% surface when docked)",
                "Clip-on LED monitor light bar (replaces bulky desk lamp cleanly)",
                "Clamp-on under-desk pull-out drawer (adds hidden storage with zero screws)",
                "3-slot vertical desktop mail & notebook sorter (eliminates flat piles)",
            ]),
        ],
        7,
    )
    p8 = make_checklist_page(
        "Digital & Cord Inventory",
        "Tech Pouch & Spare Cable Tracker",
        "Stop buying duplicate USB-C cables and HDMI adapters you already own.",
        [
            ("Everyday Tech Pouch Essentials", [
                "1x 65W GaN multi-port wall charger",
                "2x Braided USB-C to USB-C fast charging cables (3ft + 6ft)",
                "1x USB-C to HDMI / USB-A multiport travel dongle",
                "1x Portable power bank + short charging cord",
                "1x Earbuds case + microfiber screen cloth",
            ]),
            ("Closet Backup Bin (Keep Off Your Desk)", [
                "Extra Ethernet, HDMI, and DisplayPort monitor cables (labeled & tied)",
                "Original device manuals & warranty receipts (filed in accordion box)",
                "Spare AA/AAA batteries + mini precision screwdriver set",
                "Old cables to donate/recycle (purge anything unused for 12+ months)",
            ]),
        ],
        8,
    )
    cable_labels = [
        "MACBOOK", "LAPTOP", "MONITOR 1", "MONITOR 2", "USB-C FAST", "IPHONE",
        "IPAD / TAB", "LIGHT BAR", "DESK LAMP", "POWER STRIP", "ROUTER", "MODEM",
        "DOCKING HUB", "SPEAKERS", "HEADPHONES", "MIC / CAM", "PRINTER", "HDMI 1",
        "HDMI 2", "ETHERNET", "HARD DRIVE", "WATCH", "FAN / HEATER", "SPARE CORD",
    ]
    drawer_labels = [
        "PENS & PENCILS", "HIGHLIGHTERS", "STICKY NOTES", "NOTEBOOKS", "CLIPS & PINS", "TAPE & GLUE",
        "SCISSORS", "CABLE TIES", "USB DRIVES", "ADAPTERS", "BATTERIES", "STAMPS & MAIL",
        "RECEIPTS", "TAX & BILLS", "WARRANTIES", "TO FILE", "ACTION TODAY", "TECH POUCH",
        "HEADPHONES", "GLASSES", "CLEANING", "BUSINESS CARDS", "MANUALS", "MISCELLANEOUS",
    ]
    p9 = make_label_sheet("24 Minimalist Cable & Cord Tags", "Printable Labels · Sheet 1", cable_labels, 9)
    p10 = make_label_sheet("24 Minimalist Desk Drawer & File Labels", "Printable Labels · Sheet 2", drawer_labels, 10)

    pages = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10]
    pdf_path = OUT_DIR / "NeatNook-Calm-Desk-Weekly-Focus-Reset-Kit.pdf"
    pages[0].save(pdf_path, "PDF", resolution=150.0, save_all=True, append_images=pages[1:])
    make_gumroad_cover(pages)
    make_pin_image(pages)
    print(f"Built 10-page PDF ({pdf_path.stat().st_size // 1024} KB), Gumroad cover, and Pinterest Pin in {OUT_DIR}")


if __name__ == "__main__":
    main()
