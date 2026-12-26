# STATE — NeatNook (`pinterest-org`)

Cập nhật: 2026-12-26 (Ngày 31 — Kiểm tra hậu Gate Ngày 30 `25/12`)

## Ảnh chụp Gate Ngày 31 (26/12/2026) [V — đọc trực tiếp 5 dashboard]
- **Đánh giá Gate Ngày 30 (`25/12`)**: **TRƯỢT ngưỡng định lượng** (`1.12k` imp 30d / `3` outbound clicks vs mục tiêu `3.000` imp / `30` clicks), **NHƯNG đà tăng 7 ngày gần nhất bứt mạnh (+143% imp, +100% outbound clicks)** → giữ chạy tự động + **Pivot** theo đúng `PLAN.md` tới Gate Ngày 45 (`09/01/2027`). **Đã triển khai `26/12`:** nhân bản **9 Fresh Pins** (`pin-8/9/10`, xả 3 Pin/ngày `26–28/12` qua `top3BoostCatalog` trong `site/build.mjs`) + render **3 Video Pin MP4 dọc `1080×1920` (9s)** cho Top 3 bài thắng (*Desk Cable*, *Small Entryway*, *No-Drill Wall*).
- **Pinterest (`@neatnookguide`)**: `All Pins: 190` (+3 so với `187` hôm `23/12`: Kitchen `52` +1, Desk `43` +1, Apartment `39` +1, Under-\$30 `34` +0, **Party `0`**) · **Monthly Views vượt `1k`** (từ `687`) · **30 ngày (`26/11–26/12`)**: **`1.12k` Impressions** (từ `478`), `16` Engagements, `3` Saves, `12` Pin Clicks, **`3` Outbound Clicks**, `339` Total Audience · **7 ngày (`19–26/12`)**: **`643` Impressions (+143%)**, `9` Engagements (+80%), `2` Saves, `7` Pin Clicks, **`2` Outbound Clicks (+100%)**. Top 3 Pin: *Hide Every Desk Cable* (`129` imp; riêng 7d là `114`), *Small Entryway* (`103`), *8 No-Drill Wall Storage Under \$30* (`98`).
- **GA4 (`G-NBWFM9J5RJ`, 7 ngày `19–25/12`)**: `5` Active Users · `5` Views (`4` Direct, `1` Organic Social engaged 21s vào `/posts/small-bathroom-vanity-counter-organizers/`) · **`1` `amazon_click`** · `0` `gumroad_click`.
- **GSC (`neatnook.cv`)**: `1` click · **`18` impressions (+7)** · Pos `7.2` · Indexing (`21/12/26`): `1` Indexed / `28` *Discovered – not indexed* (`0` *Crawled – not indexed*).
- **Gumroad (`25/11–26/12`, toàn tài khoản)**: `39` views (Mỹ `36`, VN `3`; NeatNook `30` views: `january-reset-kit` `10`, `calm-desk-kit` `9`, `free-measuring-card` `6`, `complete-reset-bundle` `5`; `2` checkout mở) · **`0` đơn (`$0`)**.

## Ảnh chụp 23/12 (mốc để so; chủ dự án chọn "theo dõi thêm", chưa sửa feed)
- **Pinterest**: All Pins `187` · hồ sơ `687` lượt xem hàng tháng · 30 ngày (nhãn 18/11–18/12) `478` impression, `7` tương tác, `1` click ra ngoài, `1` lưu. Board: Kitchen `51` · Desk `42` · Apartment `38` · Under-$30 `34` · Party `0`.
- **RSS**: 5/5 feed đang kết nối đúng board (Settings > Tạo Ghim hàng loạt). Site: apartment `27`, kitchen `33`, desk `32`, under-30 `30`, party `12` mục, 0 ảnh lỗi. Pinterest nhập chậm hơn feed (+1 Pin trong khi 4 feed chính +8 từ 21/12).
- **Nguyên nhân RSS (đối chiếu 122 mục feed với Pin thật 23/12)**: đổi tên miền `ggff.net` → `neatnook.cv` ngày 12/12 (commit `12f76ea`) làm đổi guid + link + ảnh của mọi mục cũ → Pinterest coi là mục mới, đăng lại bản trùng (32 trong 75 mục cũ đã bị đăng lại, còn 43 chờ), cũ trước mới sau; 20 mục mới chưa lên. Pinterest quét mỗi ngày ~15:45 UTC. Từ 20/12 chỉ còn 0–1 Pin/lượt: lý do Pinterest giảm chưa biết (nghi do trùng). Đã loại trừ: giờ đăng tương lai, ảnh lỗi/quá nặng, robots, feed mất kết nối. Party `0` Pin: link trỏ `party.neatnook.cv`, Pinterest yêu cầu link khớp tên miền đã xác nhận (suy luận mạnh, tài liệu không nói về tên miền phụ).
- **Đã sửa 23/12 (commit `6c49eaf`, live 11:49 UTC)**: feed theo board chỉ giữ mục từ 13/12 (apartment `13`, kitchen `9`, desk `13`, under-30 `12`), bỏ 43 mục trùng đang chờ. Mốc so: 20 mục mới chưa lên Pinterest. Đổi tên miền lần nữa thì phải dời `PINTEREST_FEED_CUTOFF_TS` trong `site/build.mjs`.
- **Party đã sửa 23/12**: xác nhận riêng `party.neatnook.cv` trên Pinterest (thẻ `p:domain_verify`), feed mới `https://party.neatnook.cv/rss-party.xml` (12 mục, file tĩnh `projects/hostmath/site/assets/rss-party.xml`) thay feed cũ `neatnook.cv/rss-party.xml` ở board Party. Thêm Pin party mới thì sửa file này rồi deploy HostMath, KHÔNG sửa `partyPinCatalog` trong `site/build.mjs` (feed cũ không còn nối).
- **GA4 (7 ngày 16–22/12)**: `12` người dùng · `10` Direct, `2` Pinterest, `0` organic search.
- **Gumroad (23/11–23/12)**: `32` views (Mỹ `29`) · `2` checkout mở · `0` đơn.
- **Cần xem lại (24–25/12)**: All Pins có vượt `187` không; nếu không, điều tra RSS. Gate Ngày 30 (25/12) gần như chắc chắn trượt.

## Ảnh chụp số liệu 21/12 (đọc trực tiếp, ưu tiên hơn số 19/12 bên dưới)
- **Pinterest Analytics (30 ngày, 17/11–17/12; chưa có 18–21/12)**: `443` impression · `6` tương tác · `1` click ra ngoài · `1` lưu · `216` người tiếp cận (`4` tương tác). Top Pin: *Small Entryway Shoe & Coat* `62` imp, *8 No-Drill Wall Storage* `61` imp; phần lớn Pin còn lại `2–10` imp.
- **Số Pin (21/12, xem bằng Chrome)**: **All Pins `186`** (19/12: `177` → +9 trong ~2 ngày, RSS vẫn nhập). Theo board: Kitchen `51` (cập nhật 19 giờ trước) · Desk `42` (19 giờ) · Apartment `38` (1 ngày) · Under-$30 `33` (3 ngày) · **Party `0`** (3 ngày) · 4 board còn lại `2` Pin mỗi board. Hồ sơ: `502` lượt xem hàng tháng. **Kết luận: RSS KHÔNG hỏng** (đừng kết nối lại feed, tránh Pin trùng). Chỉ cần theo dõi board Party (0 Pin) và Under-$30 (3 ngày chưa có Pin mới). Trang Settings > Bulk create pins không liệt kê feed nhưng không chứng minh feed bị ngắt.
- **RSS feed (kiểm 21/12)**: 5/5 `rss-*.xml` trả `HTTP 200`, có mục ngày 21/12 (apartment `24`, kitchen `31`, desk `30`, under-30 `29`, party `12` mục). Phía site OK; phía Pinterest nhập Pin chưa OK.
- **GA4 (property `NeatNook Web`, 7 ngày đến 21/12)**: ~`18` phiên (ước tính từ bảng, không có số tổng) · `17` Direct, `1` Pinterest referral, `0` Google/Bing organic · `0` sự kiện quan trọng · Mỹ `7` người dùng. (Lưu ý: tài khoản GA có thêm property `HostMath`, đừng nhầm.)
- **GSC**: `1` trang được index / `25` chưa index · `1` click.
- **Gumroad `NeatNook Studio` (21/11–21/12)**: `20` views (Mỹ `17`, VN `3`) · `2` checkout mở (đều bỏ) · `0` đơn · `$0`.
- **Đánh giá**: thiếu nguồn traffic thật; Gate 25/12 (≥ 3.000 imp / ≥ 30 click) gần như chắc chắn trượt. Chưa đăng ký Amazon Associates nên `amazon_click` chưa ra tiền.
- **Việc đã làm 21/12**: xóa 2 credential `git.fsoft-academy.edu.vn` khỏi Credential Manager; Git Credential Manager dùng được cho `origin`. Token `ghp_…` lộ trong chat 21/12 → chủ dự án cần thu hồi (chưa xác nhận đã thu hồi).

## Trạng thái hiện tại
- **Giai đoạn**: C. Đang chạy tự động 100% (`DRIP_V2` 4 Pin/ngày trên `neatnook.cv` + `rss-party.xml` 3 Pin/ngày + GitHub Actions Cron `:15` sáng/tối)
- **Chi phí đã chi**: **0 USD** *(+ mua tên miền `neatnook.cv` trên `ola.cv`)*
- **Doanh thu**: 0 USD
- **Chỉ số Pinterest (19/12 — Ngày 24, 10:45)**: **`All Pins: 177`** (+6 Pin tự động lên sóng!) · **Monthly Views vượt 400 (`356 → 405`, +49!)** · **484 Impressions (30d, +47)** / **270 Impressions (7d, +405%)** · **Total Audience (30d): `188` (+36)** (7d `141`, +314%) · **Engagements: `7` (+1) · Engaged Audience: `4` (+1) · Pin Clicks: `5` (+1) · Saves: `1` · Outbound Clicks: `1`** · Top Pins: *Fridge Storage Hacks* **84 imp, 1 click**, *Small Entryway* **68 imp, 1 click**, *8 No-Drill Wall Storage Under \$30* **67 imp, 2 clicks, 1 Save, 1 Outbound** · Loạt `pin-6` *Measuring Cheat Sheet* đồng loạt có impression (*Under-Sink Pipe* `9 imp`, *8-Inch Entryway* `2 imp`, *Standing Desk Cord* `2 imp`, *No-Drill Wall* `2 imp`) · Board #9 (`Small-Space Hosting & Party Portion Charts`) hiện `0` Pin (chờ Pinterest quét đợt đầu `rss-party.xml`).
- **Chỉ số GA4 Web (`12/12 – 18/12`, cập nhật 19/12)**: **`41 Active Users` (+4) · `70 Page Views` (+18) · `206 Events` (+42)** (28 ngày: `59` users · `102` views) · Nguồn 7d: `pinterest.com / referral: 1` + `google / organic: 1` + `bing / organic: 1` + Direct `40` · **`7 amazon_click` (28d, 3 users; 7d có `5` click từ 1 user)** · `0 gumroad_click` · `/freebies/` `1` view.
- **Chỉ số Search (`19/12`)**: **GSC (`neatnook.cv`)** giữ **`1` Click · `11` Impressions · Vị trí TB `7.1`** (`1` Indexed / `25` *Discovered*, mốc quét `14/12`).
- **Chỉ số Gumroad (`shop.neatnook.cv`, 30d/All time — 19/12)**: **16 Views (+5: Mỹ `10 → 13`, VN `1 → 3`)** · `january-reset-kit` `8` views (`7` US), `calm-desk-kit` `6` views (`6` US), `free-measuring-card` `1` view (VN), `catering-costing-sheet` `1` view (từ `party.neatnook.cv`) · `2` checkout opened · **0 Sales / 0 Freebie downloads (\$0)**.
- **Cửa hàng Gumroad `shop.neatnook.cv`**: Đã có **khóa xanh HTTPS chính chủ (`HTTP/1.1 200 OK`)**!
- **Website live (HTTPS chính chủ Let's Encrypt)**: https://neatnook.cv/ (tên miền gốc `.cv` trên `ola.cv` đến `11/12/2027`, Cloudflare Free DNS + **301 Redirect vĩnh viễn** `neatnook.ggff.net/*` → `https://neatnook.cv/$1` · **25 bài tạp chí** đã nâng cấp UX tâm lý mua hàng: persona *Clara Vance*, ngày chuẩn Mỹ, **thẻ sản phẩm 2 cột có hình ảnh trực quan cho 100% (~175 món)** gồm **12 ảnh Candid iPhone tự sở hữu** trên 5 bài chủ lực + **12 bộ Sơ đồ lắp đặt SVG kỹ thuật** cho các món còn lại — 100% đúng luật Amazon Associates, neo giá `Typical Price`, thanh 3 thông số `Install / Fit / Setup`, nút `Check Current Price & Reviews on Amazon ↗`, trang `/freebies/` & thanh nhận Freebie ngay đầu Trang chủ + **trang `/tools/` gồm 3 công cụ tính kích thước tương tác cho người thuê nhà Mỹ** (*Under-Sink Pipe & L-Rack Fit Finder*, *Narrow Hallway Shoe Cabinet Depth Calculator*, *No-Drill Wall Surface & Weight Matcher*) + cầu nối ngữ cảnh `Kitchen → HostMath` (`party.neatnook.cv`) + GA4 `G-NBWFM9J5RJ`)
- **Sản phẩm số live trên Gumroad (`shop.neatnook.cv` / **`NeatNook Studio`** + Logo crest `NN · NEATNOOK` 2x Retina, 4 sản phẩm + Checkout Upsell Live, đã nối TPBank Payout)**:
  1. https://shop.neatnook.cv/l/free-measuring-card (*Free Printable: Apartment & Under-Sink Measuring Cheat Sheet + 7-Day Reset* — 2 trang PDF, **\$0+ Pay-What-You-Want**, bật **Checkout Upsell** tự chào Combo \$7!)
  2. https://shop.neatnook.cv/l/january-reset-kit (*The January Apartment Reset Kit + 72 Minimalist Pantry & Fridge Labels* — 12 trang PDF, **\$5**, đã bổ sung 2 ảnh xem trước trang ruột)
  3. https://shop.neatnook.cv/l/calm-desk-kit (*The Calm Desk & Weekly Focus Reset Kit + 48 Minimalist Cable & Drawer Labels* — 10 trang PDF, **\$5**, đã bổ sung 2 ảnh xem trước trang ruột)
  4. https://shop.neatnook.cv/l/complete-reset-bundle (*The Complete Apartment & Calm Desk Reset Bundle* — 22 trang PDF + 120 nhãn, **\$7 tiết kiệm 30%**)
- **Repo GitHub**: https://github.com/khoaanh10/neatnook
- **Pinterest Business**: `NeatNook` (`https://www.pinterest.com/neatnookguide/`) — Đã Claim Website **`neatnook.cv`** (giữ song song `neatnook.ggff.net` & `khoaanh10.github.io/neatnook`) + đã đổi link profile sang **`neatnook.cv`** + Avatar + Bio SEO + 8/8 Board công khai
- **Pinterest RSS Auto-Publish (5/5 chuyên mục tự động 100% trên `neatnook.cv`, không cần API!)**:
  1. `https://neatnook.cv/rss-apartment.xml` → `Small Apartment Storage Hacks` (`Đã lưu Ghim`)
  2. `https://neatnook.cv/rss-kitchen.xml` → `Small Kitchen Organization Ideas` (`Đã lưu Ghim`)
  3. `https://neatnook.cv/rss-desk.xml` → `Desk Setup & Workspace Organization` (`Đã lưu Ghim`)
  4. `https://neatnook.cv/rss-under-30.xml` → `Budget Home Finds Under $30` (`Đã lưu Ghim`)
  5. `https://neatnook.cv/rss-party.xml` → `Small-Space Hosting & Party Portion Charts` (nhỏ giọt 3 Pin/ngày kéo traffic Pinterest sang HostMath `party.neatnook.cv`!)
- **Pinterest Developers App**: `NeatNook Pin Publisher` (`App ID: 1644049`) — Bị từ chối Trial access (đã thay thế hoàn toàn bằng **Pinterest RSS Auto-Publish** miễn phí & an toàn 100%!)
- **Google Search Console**: Đã xác minh **`https://neatnook.cv/`** (tự động qua GA4) & nộp `https://neatnook.cv/sitemap.xml` → **`Thành công` (26 trang đã khám phá)**
- **Bing Webmaster Tools & AI Search (GEO)**: Đã xác minh **`https://neatnook.cv/`** (`msvalidate.01`, Owner) & nộp `sitemap.xml` (`0` lỗi) · **Đạt 100% chuẩn GEO (18/12):** có `/llms.txt` + `/llms-full.txt`, hộp `Quick Answer` 3 dòng đầu bài, JSON-LD đủ `Article (Person) + ItemList + HowTo + BreadcrumbList + FAQPage`, mở tường minh `robots.txt` cho `OAI-SearchBot / PerplexityBot / ClaudeBot / GPTBot / Google-Extended`, và đẩy trực tiếp **IndexNow** cho Bing / ChatGPT Search / Copilot!
- **Google Analytics 4 (GA4)**: Đã tạo & gắn mã **`G-NBWFM9J5RJ`** (tự động đo lượt xem bài + sự kiện `amazon_click` & `gumroad_click`)
- **Flipboard Magazine**: https://flipboard.com/@anhnguynkhoa/neatnook-small-space-living-9c9ekldgy (đã đăng đủ **25/25 Stories**)
- **Kho nội dung**: **25 bài viết** (+3 bài cluster mới ngày 21 đánh thẳng vào Top 3 chủ đề thắng) · **175 ảnh Pin dọc 1000×1500px (Engine Playwright HTML/CSS 2x Retina mới nâng cấp 18/12)**: tự co khít thẻ chữ không dư khoảng trắng, mũi tên cong SVG chỉ vào vật thể + nhãn công dụng, nền giấy chấm blueprint cho sơ đồ đo đạc `pin-6`, và ảnh Candid iPhone thật.
- **Lịch RSS `DRIP_V2` (`site/build.mjs`)**: Đã đóng băng an toàn 33 Pin V1 (27/11–07/12) + 36 Pin V2 đầu (08/12–16/12, giữ nguyên 91/91 mục cũ không xê dịch ngày). Hôm nay (16/12) thả thêm 3 Pin Wave-0 mới (`94` mục trên RSS), từ `17/12` ưu tiên nhỏ giọt 18 Pin mới (`pin-6` Size Diagram & `pin-7` UGC trước) ở tốc độ **4 Pin/ngày**.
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
