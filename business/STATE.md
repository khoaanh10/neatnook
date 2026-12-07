# STATE — NeatNook (`pinterest-org`)

Cập nhật: 2026-12-07 (Ngày 12)

## Trạng thái hiện tại
- **Giai đoạn**: C. Đang chạy tự động 100% (RSS Auto-Publish + GitHub Actions Cron Node 24)
- **Chi phí đã chi**: **0 USD**
- **Doanh thu**: 0 USD
- **Chỉ số Pinterest (07/12 — Ngày 12)**: **71 Pin trên các Board** (`All Pins: 85`) · **Total Audience vọt lên `19`** (`2 → 8 → 11 → 19`, gần gấp đôi sau 1 ngày!) · **Monthly Views vọt lên `163`** (hôm qua `91`) · **131 Impressions (7d `30/11–07/12`)** / **163 Impressions (30d)** · **0 Outbound clicks / 0 Saves** · Top Pin 7d: *8 Smart Under-Sink Organizers* (**14 imp**), *Hide Every Desk Cable* (**11 imp**), *7 No-Drill Bathroom* (**9 imp**); **6/6 Pin Before → After mới** của cụm Under-Sink & Pull-Out Cabinet đều đã có hiển thị đầu tiên (`1` imp/Pin).
- **Chỉ số GA4 Web (`30/11 – 06/12`)**: **7 Active Users · 7 Page Views** · **`1 amazon_click`** (`0 gumroad_click`).
- **Website live (HTTPS miễn phí)**: https://neatnook.ggff.net/ (Custom Domain trên GitHub Pages qua Cloudflare DNS; **22 bài tạp chí** có đủ **JSON-LD Schema (`Article` + `FAQPage` + `BreadcrumbList`)**, internal link theo cluster cùng chuyên mục, GA4 `G-NBWFM9J5RJ`, và 2 khung bán PDF \$5 theo chuyên mục)
- **Sản phẩm số live trên Gumroad (2 bộ \$5, đã nối TPBank Payout)**:
  1. https://khoaanh4.gumroad.com/l/aqhxc (*The January Apartment Reset Kit + 72 Minimalist Pantry & Fridge Labels* — 12 trang PDF)
  2. https://khoaanh4.gumroad.com/l/xglee (*The Calm Desk & Weekly Focus Reset Kit + 48 Minimalist Cable & Drawer Labels* — 10 trang PDF, gắn tự động vào mọi bài Desk)
- **Repo GitHub**: https://github.com/khoaanh10/neatnook
- **Pinterest Business**: `NeatNook` (`https://www.pinterest.com/neatnookguide/`) — Đã Claim Website `neatnook.ggff.net` (và giữ nguyên `khoaanh10.github.io/neatnook`) + đã đổi link profile sang `neatnook.ggff.net` + Avatar + Bio SEO + 8/8 Board công khai
- **Pinterest RSS Auto-Publish (4/4 chuyên mục tự động 100% trên `neatnook.ggff.net`, không cần API!)**:
  1. `https://neatnook.ggff.net/rss-apartment.xml` → `Small Apartment Storage Hacks` (`Đã lưu Ghim`)
  2. `https://neatnook.ggff.net/rss-kitchen.xml` → `Small Kitchen Organization Ideas` (`Đã lưu Ghim`)
  3. `https://neatnook.ggff.net/rss-desk.xml` → `Desk Setup & Workspace Organization` (`Đã lưu Ghim`)
  4. `https://neatnook.ggff.net/rss-under-30.xml` → `Budget Home Finds Under $30` (`Đã lưu Ghim`)
- **Pinterest Developers App**: `NeatNook Pin Publisher` (`App ID: 1644049`) — Bị từ chối Trial access (đã thay thế hoàn toàn bằng **Pinterest RSS Auto-Publish** miễn phí & an toàn 100%!)
- **Google Search Console**: Đã xác minh **`https://neatnook.ggff.net/`** (tự động qua GA4) & nộp `https://neatnook.ggff.net/sitemap.xml` → **`Thành công` (19 trang đã khám phá)** (giữ nguyên bản cũ `khoaanh10.github.io/neatnook/`)
- **Google Analytics 4 (GA4)**: Đã tạo & gắn mã **`G-NBWFM9J5RJ`** (tự động đo lượt xem bài + sự kiện `amazon_click` & `gumroad_click`)
- **Flipboard Magazine**: https://flipboard.com/@anhnguynkhoa/neatnook-small-space-living-9c9ekldgy (đã đăng đủ **22/22 Stories**)
- **Kho nội dung**: **22 bài viết** (đã đưa CTA Amazon lên `quickTable` đầu bài + đưa hộp bán Gumroad \$5 lên ngay sau Pick #2 + vá sạch lỗi caption) · **154 ảnh Pin dọc 1000×1500px** (7 mẫu/bài, đã thêm **`pin-6` Size Diagram / Measuring Cheat Sheet 0% AI** + **`pin-7` Native UGC >78% ảnh thật** + thay 2 ảnh lệch sản phẩm bằng ảnh Candid iPhone thật)
- **Lịch RSS `DRIP_V2` (`site/build.mjs`)**: Đã đóng băng an toàn 33 Pin V1 (27/11–07/12) và mở **`DRIP_V2_START = '2026-12-08'`** tốc độ **4 Pin/ngày**, ưu tiên đẩy `Size Diagram 0% AI` (`pin-6`) + `Native UGC` (`pin-7`) + `Before → After` (`pin-4`) của nhóm bài thắng (*Under-Sink*, *Cabinet*, *Desk Cable*, *Bathroom*, *Drawer*) lên trước kèm mô tả giàu từ khóa SEO.
- **Pin đã đăng & hẹn lịch (9 Pin phủ đều 8 Board)**:
  - **25/11 (Đã đăng live — 3 Pin)**: Kitchen Under-Sink · Minimalist Desk Cables · No-Drill Bathroom
  - **26/11 (Đã hẹn lịch — 3 Pin)**: 09:00 Fridge & Pantry · 14:00 Kitchen Countertop · 20:00 Tiny Entryway
  - **27/11 (Đã hẹn lịch — 3 Pin)**: 09:00 Bathroom Vanity · 14:00 Home Finds Under $30 · 20:00 Calm Desk Reset
- **VPS `107.175.51.106`**: Đã dọn sạch cron `/etc/cron.d/neatnook-analytics`, Nginx backup cổng `8090`, `/opt/neatnook`, `/var/www/neatnook` (và tắt `3d-studio-license.service` theo yêu cầu 06/12). Toàn bộ NeatNook chạy 100% miễn phí trên Cloudflare + GitHub Pages + GitHub Actions Node 24.

## Việc kế tiếp (Gate Ngày 15 — 10/12 & Chiến lược Pin "Thật / Không mùi AI")
- [x] **05–06/12:** Đã vá GitHub Actions lên Node 24 (chạy xanh), Flipboard đủ **22/22 Stories**, dọn sạch VPS, và **phá băng `1 amazon_click` đầu tiên trên GA4!**
- [ ] **Gate Ngày 15 (10/12):** Check Pinterest Analytics + GA4 (`G-NBWFM9J5RJ`) + Gumroad + `trends.pinterest.com` (US). Mục tiêu: kiểm tra sức bật của loạt Pin *Before → After* mới (ngưỡng Reality Checker: ≥ 500 imp/tuần & ≥ 5 outbound clicks).
- [ ] **Chiến lược nâng cấp Pin bớt mùi AI (triển khai sau Gate 10/12 cho các bài thắng):**
  1. **Tự gen ảnh độc bản kiểu "Candid iPhone / Lived-in US Apartment"** (ánh sáng tự nhiên, đúng sản phẩm thực tế như kệ chữ L né ống nước, khay giấu dây C-clamp, ngăn kéo dán nano — tuyệt đối né 3D bóng loáng) để tạo Fresh Image 100% không trùng Unsplash.
  2. **Thêm mẫu Pin "Measuring Cheat Sheet / Sơ đồ kích thước"** (0% mùi AI, tối ưu Save Rate).
  3. **Thêm mẫu Pin chữ kiểu UGC tự nhiên** (chừa 75–80% cho ảnh thật, ghi chú ngắn kiểu review thật).
  4. **Thêm Freebie \$0 gom Email** (1-Page Measuring/Reset Card) + upsell Combo 2 bộ PDF \$9.
- [ ] **Ngưỡng Kill / Pivot:** Ngày 30 (25/12) < 3.000 imp hoặc < 30 clicks → Pivot Video Pin/thu hẹp ngách; Ngày 45 (09/01) < 10 clicks/ngày & 0 đơn → Kill.
- [ ] Khi đạt ≥ 20–30 click/ngày → mua `.com` (~\$10/năm) + tạo Payoneer Individual + mở Amazon Associates US + AdSense.
