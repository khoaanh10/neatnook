import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { renderToolsPage } from './tools-page.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const config = JSON.parse(fs.readFileSync(path.join(__dirname, 'site.config.json'), 'utf8'));
const postsDir = path.join(__dirname, 'content', 'posts');
const bgDir = path.join(__dirname, '..', 'pin-factory', 'backgrounds');
const pinOutDir = path.join(__dirname, '..', 'pin-factory', 'output');
const distDir = path.join(__dirname, 'dist');
const distImgDir = path.join(distDir, 'images');
const distPinDir = path.join(distDir, 'pins');

const esc = (str = '') =>
  String(str)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;');

const ensureDir = (dir) => fs.mkdirSync(dir, { recursive: true });
const cssContent = fs.readFileSync(path.join(__dirname, 'styles.css'), 'utf8');
const cssVersion = cssContent.length;

const buildAmazonUrl = (item) => {
  const tag = encodeURIComponent(config.amazonTag || '');
  if (item.asin) {
    return `https://www.amazon.com/dp/${encodeURIComponent(item.asin)}?tag=${tag}`;
  }
  const q = encodeURIComponent(item.amazonSearchQuery || item.name);
  return `https://www.amazon.com/s?k=${q}&tag=${tag}`;
};

const basePath = (config.basePath || '').replace(/\/$/, '');
const withBase = (p) => `${basePath}${p.startsWith('/') ? p : '/' + p}`;

const formatUsDate = (iso = '') => {
  const m = String(iso).match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!m) return iso || 'Dec 2026';
  const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  return `${months[Number(m[2]) - 1] || 'Dec'} ${Number(m[3])}, ${m[1]}`;
};

const inferItemSpecs = (item, post, idx) => {
  const txt = `${item.name || ''} ${item.whyItWorks || ''} ${(item.highlights || []).join(' ')}`.toLowerCase();
  const skip = (item.skipIf || '').toLowerCase();
  const qrows = post.quickTable || [];
  const keyWords = (item.name || '').toLowerCase().split(/\s+/).slice(0, 3).join(' ');
  const qMatch =
    qrows.find((r) => {
      const lbl = (r.name || r.pick || '').toLowerCase();
      return lbl && (txt.includes(lbl.split(' ').slice(0, 2).join(' ')) || lbl.includes(keyWords.split(' ')[0]));
    }) || qrows[idx];

  let price = qMatch?.priceTier || '';
  if (!price) {
    if (txt.includes('flip-drawer') || txt.includes('shoe cabinet')) price = '~$55–$75';
    else if (post.slug.includes('under-20')) price = 'Under $20';
    else if (post.slug.includes('under-25')) price = 'Under $25';
    else if (post.slug.includes('under-30') || post.category === 'under-30') price = 'Under $30';
    else if (txt.includes('gan') || txt.includes('spine') || txt.includes('console')) price = '~$24–$35';
    else price = '~$16–$28';
  }

  let mount = 'Freestanding · Zero Screws';
  if (txt.includes('c-clamp') || txt.includes('clamp-on') || txt.includes('clamp')) mount = 'No-Drill C-Clamp';
  else if (txt.includes('magnetic') || txt.includes('magnet')) mount = 'Magnetic Hold (Zero Glue)';
  else if (txt.includes('command') || txt.includes('stretch')) mount = 'Stretch-Release Strips';
  else if (txt.includes('over-the-door') || txt.includes('over-cabinet') || txt.includes('over-door')) mount = 'Padded Over-Door Hook';
  else if (txt.includes('tension')) mount = 'Spring Tension Fit';
  else if (txt.includes('suction')) mount = 'Twist-Lock Suction';
  else if (txt.includes('adhesive') || txt.includes('peel') || txt.includes('nano')) mount = 'Heavy-Duty Adhesive Pad';
  else if (txt.includes('pull-out') || txt.includes('sliding') || txt.includes('l-shaped')) mount = 'Slide-Out · No Screws';

  const renterSafe =
    skip.includes('drywall') || skip.includes('painted')
      ? 'Smooth Tile / Glass Only'
      : 'Deposit-Safe · Zero Drilling';

  return { price, mount, renterSafe, setup: '5–10 Mins · No Tools' };
};

const buildContraptionSvg = (item, post, specs) => {
  const txt = `${item.name || ''} ${item.whyItWorks || ''} ${post.slug || ''}`.toLowerCase();
  const s = (inner) => `<svg viewBox="0 0 220 150" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${inner}</svg>`;

  // 1. L-shaped under-sink / pipe rack
  if (txt.includes('l-shaped') || txt.includes('around-pipe') || (txt.includes('under-sink') && txt.includes('rack'))) {
    return s(`
      <rect x="14" y="14" width="192" height="118" rx="6" fill="#fff" stroke="#2C4A3E" stroke-width="2"/>
      <rect x="98" y="14" width="24" height="54" fill="#E6E1D8" stroke="#6E685F" stroke-width="1.5"/>
      <rect x="88" y="56" width="44" height="22" rx="9" fill="#E6E1D8" stroke="#6E685F" stroke-width="1.5"/>
      <rect x="24" y="34" width="60" height="88" rx="5" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
      <line x1="24" y1="74" x2="84" y2="74" stroke="#A65336" stroke-width="1.5" stroke-dasharray="3 2"/>
      <rect x="136" y="72" width="60" height="50" rx="5" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="2"/>
      <text x="54" y="59" text-anchor="middle" font-size="9" font-weight="700" fill="#A65336">L-RACK</text>
      <text x="110" y="95" text-anchor="middle" font-size="8" font-weight="700" fill="#6E685F">P-TRAP</text>
      <text x="166" y="101" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">SLIDE</text>
    `);
  }
  // 2. Under-desk C-clamp tray / hook / drawer
  if (txt.includes('c-clamp') || txt.includes('clamp-on') || (txt.includes('clamp') && txt.includes('desk'))) {
    return s(`
      <rect x="16" y="26" width="188" height="16" rx="3" fill="#D8C7B2" stroke="#1A1917" stroke-width="2"/>
      <path d="M56 26 V54 H66 V42" fill="none" stroke="#A65336" stroke-width="3"/>
      <path d="M164 26 V54 H154 V42" fill="none" stroke="#A65336" stroke-width="3"/>
      <rect x="52" y="54" width="116" height="44" rx="5" fill="#EFE6DC" stroke="#2C4A3E" stroke-width="2"/>
      <line x1="62" y1="68" x2="158" y2="68" stroke="#C8BEB0" stroke-width="1.5"/>
      <line x1="62" y1="82" x2="158" y2="82" stroke="#C8BEB0" stroke-width="1.5"/>
      <text x="110" y="18" text-anchor="middle" font-size="8.5" font-weight="700" fill="#1A1917">0.5&quot;–2.0&quot; DESK EDGE</text>
      <text x="110" y="118" text-anchor="middle" font-size="9" font-weight="700" fill="#2C4A3E">NO-DRILL C-CLAMP</text>
    `);
  }
  // 3. Standing desk cable spine / zip sleeve
  if (txt.includes('spine') || txt.includes('vertebrae') || txt.includes('sleeve')) {
    return s(`
      <rect x="20" y="18" width="180" height="12" rx="3" fill="#D8C7B2" stroke="#1A1917" stroke-width="2"/>
      <g fill="#2C4A3E">
        <rect x="102" y="34" width="16" height="9" rx="2"/><rect x="102" y="46" width="16" height="9" rx="2"/>
        <rect x="102" y="58" width="16" height="9" rx="2"/><rect x="100" y="70" width="16" height="9" rx="2"/>
        <rect x="96" y="82" width="16" height="9" rx="2"/><rect x="88" y="94" width="16" height="9" rx="2"/>
      </g>
      <rect x="72" y="106" width="44" height="10" rx="3" fill="#A65336"/>
      <line x1="16" y1="116" x2="204" y2="116" stroke="#6E685F" stroke-width="1.5"/>
      <text x="110" y="136" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">FLEXES 28&quot;–50&quot; SIT-STAND</text>
    `);
  }
  // 4. Slim flip-drawer shoe cabinet / bench
  if (txt.includes('flip-drawer') || txt.includes('shoe cabinet') || txt.includes('shoe bench') || txt.includes('shoe tower')) {
    return s(`
      <line x1="36" y1="14" x2="36" y2="124" stroke="#6E685F" stroke-width="2"/>
      <rect x="44" y="24" width="54" height="100" rx="4" fill="#fff" stroke="#2C4A3E" stroke-width="2"/>
      <polygon points="98,32 132,48 122,78 98,74" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
      <rect x="52" y="84" width="38" height="32" rx="3" fill="#F5F0E7" stroke="#2C4A3E" stroke-width="1.5"/>
      <line x1="44" y1="136" x2="98" y2="136" stroke="#A65336" stroke-width="2"/>
      <text x="71" y="146" text-anchor="middle" font-size="8.5" font-weight="700" fill="#A65336">6.7&quot;–9.5&quot; SLIM</text>
      <text x="166" y="66" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">TILT DRAWER</text>
    `);
  }
  // 5. Over-the-door / over-cabinet rack
  if (txt.includes('over-the-door') || txt.includes('over-cabinet') || txt.includes('over-the-pantry') || txt.includes('over-door')) {
    return s(`
      <rect x="46" y="24" width="22" height="104" rx="2" fill="#E6E1D8" stroke="#6E685F" stroke-width="2"/>
      <path d="M44 40 V20 H74 V116" fill="none" stroke="#2C4A3E" stroke-width="3"/>
      <rect x="74" y="38" width="96" height="22" rx="4" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
      <rect x="74" y="68" width="96" height="22" rx="4" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="2"/>
      <rect x="74" y="98" width="96" height="22" rx="4" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
      <text x="110" y="142" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">PADDED OVER-DOOR FIT</text>
    `);
  }
  // 6. Magnetic fridge / steel door rack
  if (txt.includes('magnetic') || txt.includes('magnet')) {
    return s(`
      <rect x="24" y="16" width="50" height="108" rx="4" fill="#E6E1D8" stroke="#6E685F" stroke-width="2"/>
      <rect x="74" y="28" width="8" height="84" rx="2" fill="#A65336"/>
      <rect x="82" y="32" width="104" height="30" rx="5" fill="#fff" stroke="#2C4A3E" stroke-width="2"/>
      <rect x="92" y="20" width="16" height="20" rx="2" fill="#EFE6DC" stroke="#A65336" stroke-width="1.5"/>
      <rect x="114" y="20" width="16" height="20" rx="2" fill="#EFE6DC" stroke="#A65336" stroke-width="1.5"/>
      <rect x="82" y="74" width="92" height="28" rx="14" fill="#FAF7F2" stroke="#2C4A3E" stroke-width="2"/>
      <text x="110" y="140" text-anchor="middle" font-size="8.5" font-weight="700" fill="#A65336">INDUSTRIAL MAGNET · 0 GLUE</text>
    `);
  }
  // 7. Tension pole / rod
  if (txt.includes('tension')) {
    return s(`
      <line x1="20" y1="16" x2="200" y2="16" stroke="#6E685F" stroke-width="2"/>
      <line x1="20" y1="124" x2="200" y2="124" stroke="#6E685F" stroke-width="2"/>
      <line x1="110" y1="16" x2="110" y2="124" stroke="#2C4A3E" stroke-width="4"/>
      <rect x="70" y="38" width="80" height="18" rx="4" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
      <rect x="70" y="70" width="80" height="18" rx="4" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="2"/>
      <text x="110" y="142" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">SPRING TENSION · 0 SCREWS</text>
    `);
  }
  // 8. Adhesive wall caddy / floating shelf / pegboard / broom gripper
  if (txt.includes('shower caddy') || txt.includes('floating') || txt.includes('ledge') || txt.includes('pegboard') || txt.includes('broom') || txt.includes('suction') || txt.includes('paper towel')) {
    return s(`
      <rect x="22" y="16" width="176" height="106" rx="6" fill="#fff" stroke="#D8CFC2" stroke-width="1.5"/>
      <line x1="22" y1="52" x2="198" y2="52" stroke="#EEE8DE" stroke-width="1.5"/>
      <line x1="22" y1="88" x2="198" y2="88" stroke="#EEE8DE" stroke-width="1.5"/>
      <rect x="44" y="36" width="132" height="24" rx="4" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="1.5" stroke-dasharray="4 2"/>
      <rect x="38" y="64" width="144" height="36" rx="6" fill="#EFE6DC" stroke="#A65336" stroke-width="2"/>
      <text x="110" y="52" text-anchor="middle" font-size="8" font-weight="700" fill="#2C4A3E">NO-DRILL MOUNT PAD</text>
      <text x="110" y="140" text-anchor="middle" font-size="8.5" font-weight="700" fill="#A65336">CURE 24H · DAMAGE-FREE</text>
    `);
  }
  // 9. Kitchen / desk drawer dividers & trays
  if (txt.includes('cutlery') || txt.includes('silverware') || txt.includes('drawer') || txt.includes('interlocking') || txt.includes('ziplock') || txt.includes('liner')) {
    return s(`
      <rect x="20" y="18" width="180" height="102" rx="6" fill="#fff" stroke="#2C4A3E" stroke-width="2"/>
      <rect x="28" y="26" width="44" height="86" rx="4" fill="#EFE6DC" stroke="#A65336" stroke-width="1.5"/>
      <rect x="78" y="26" width="38" height="86" rx="4" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="1.5"/>
      <rect x="122" y="26" width="38" height="50" rx="4" fill="#EFE6DC" stroke="#A65336" stroke-width="1.5"/>
      <rect x="122" y="82" width="70" height="30" rx="4" fill="#F5F0E7" stroke="#2C4A3E" stroke-width="1.5"/>
      <rect x="166" y="26" width="26" height="50" rx="4" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="1.5"/>
      <text x="110" y="138" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">CUSTOM DRAWER GRID FIT</text>
    `);
  }
  // 10. Lazy Susan turntable / 3-tier spice riser / can dispenser
  if (txt.includes('lazy susan') || txt.includes('turntable') || txt.includes('riser') || txt.includes('3-tier') || txt.includes('can dispenser')) {
    return s(`
      <ellipse cx="110" cy="84" rx="74" ry="34" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="2"/>
      <ellipse cx="110" cy="76" rx="56" ry="22" fill="#fff" stroke="#A65336" stroke-width="2"/>
      <rect x="80" y="34" width="16" height="38" rx="3" fill="#EFE6DC" stroke="#2C4A3E" stroke-width="1.5"/>
      <rect x="104" y="26" width="16" height="46" rx="3" fill="#EFE6DC" stroke="#A65336" stroke-width="1.5"/>
      <rect x="128" y="40" width="16" height="32" rx="3" fill="#EFE6DC" stroke="#2C4A3E" stroke-width="1.5"/>
      <text x="110" y="138" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">360° / TIERED VISIBILITY</text>
    `);
  }
  // 11. Power strip / GaN / J-channel / cable clips / flat-plug cord
  if (txt.includes('power strip') || txt.includes('gan') || txt.includes('raceway') || txt.includes('j-channel') || txt.includes('cable') || txt.includes('cord')) {
    return s(`
      <rect x="26" y="38" width="168" height="44" rx="8" fill="#fff" stroke="#2C4A3E" stroke-width="2"/>
      <rect x="42" y="50" width="24" height="20" rx="3" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="1.5"/>
      <rect x="76" y="50" width="24" height="20" rx="3" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="1.5"/>
      <rect x="114" y="52" width="18" height="16" rx="4" fill="#EFE6DC" stroke="#A65336" stroke-width="1.5"/>
      <rect x="142" y="52" width="36" height="16" rx="8" fill="#A65336"/>
      <path d="M54 82 C54 106, 160 106, 160 82" fill="none" stroke="#2C4A3E" stroke-width="2.5" stroke-dasharray="5 3"/>
      <text x="110" y="134" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">ZERO TANGLED CORDS</text>
    `);
  }
  // 12. Default: Crystal-clear stackable pull-out bin / basket / canister
  return s(`
    <rect x="34" y="24" width="152" height="42" rx="6" fill="#fff" stroke="#2C4A3E" stroke-width="2"/>
    <rect x="90" y="38" width="40" height="10" rx="5" fill="#A65336"/>
    <rect x="34" y="72" width="152" height="46" rx="6" fill="#E3ECE8" stroke="#2C4A3E" stroke-width="2"/>
    <rect x="90" y="88" width="40" height="10" rx="5" fill="#2C4A3E"/>
    <text x="110" y="138" text-anchor="middle" font-size="8.5" font-weight="700" fill="#2C4A3E">STACKABLE PULL-OUT ZONE</text>
  `);
};

const buildDynamicCaption = (post, slot) => {
  const firstItem = post.items?.[0]?.name || 'compact no-drill organizers';
  const thirdItem = post.items?.[2]?.name || firstItem;
  if (slot === 'hero') {
    return `Renter-friendly setup featuring ${firstItem.toLowerCase()} — built to reclaim tight apartment space without drilling holes.`;
  }
  if (slot === 'inline1') {
    if (post.steps?.[0]?.title) {
      return `Quick fit note: ${post.steps[0].title} before ordering ${thirdItem.toLowerCase()} so everything slides smoothly.`;
    }
    return `Pairing vertical tiers with ${thirdItem.toLowerCase()} keeps everyday apartment essentials within easy reach.`;
  }
  const byCat = {
    kitchen: 'Keeping daily cooking tools separate from backup stock prevents small kitchen cabinets from overflowing again.',
    desk: 'Lifting power strips and spare chargers off the desktop makes a 2-minute end-of-day reset effortless.',
    apartment: 'Limiting doorway and hallway storage to daily-use pieces leaves tight apartment walkways open and calm.',
    'under-30': 'Matching each no-drill mount to the right surface (tile, steel, or painted drywall) prevents adhesive failures.'
  };
  return byCat[post.category] || 'Measure twice and stick to modular renter-safe bins so small rooms stay easy to tidy.';
};

const findPostImages = (slug) => {
  if (!fs.existsSync(bgDir)) return [];
  const list = [];
  for (const suffix of ['', '-2', '-3']) {
    for (const ext of ['.jpg', '.jpeg', '.png', '.webp']) {
      const p = path.join(bgDir, `${slug}${suffix}${ext}`);
      if (fs.existsSync(p)) {
        list.push({ src: p, filename: `${slug}${suffix}${ext}` });
        break;
      }
    }
  }
  return list;
};

const layout = ({ title, description, canonicalPath = '/', body, ogType = 'website', ogImage = '', jsonLd = '' }) => {
  const fullTitle = title === config.siteName ? `${config.siteName} — ${config.tagline}` : `${title} | ${config.siteName}`;
  const canonical = `${config.baseUrl.replace(/\/$/, '')}${canonicalPath}`;
  const pinterestMeta = config.pinterestVerifyMeta
    ? `\n  <meta name="p:domain_verify" content="${esc(config.pinterestVerifyMeta)}">`
    : '';
  const googleMeta = config.googleVerifyMeta
    ? `\n  <meta name="google-site-verification" content="${esc(config.googleVerifyMeta)}">`
    : '';
  const bingMeta = config.bingVerifyMeta
    ? `\n  <meta name="msvalidate.01" content="${esc(config.bingVerifyMeta)}">`
    : '';
  const ogImgMeta = ogImage
    ? `\n  <meta property="og:image" content="${esc(ogImage)}">`
    : '';
  const jsonLdScript = jsonLd
    ? `\n  <script type="application/ld+json">${jsonLd}</script>`
    : '';
  const ga4Script = config.ga4MeasurementId
    ? `\n  <script async src="https://www.googletagmanager.com/gtag/js?id=${esc(config.ga4MeasurementId)}"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','${esc(config.ga4MeasurementId)}');document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(!a||!a.href)return;if(a.href.indexOf('amazon.com')!==-1){gtag('event','amazon_click',{link_url:a.href,page_path:location.pathname});}else if(a.href.indexOf('gumroad.com')!==-1||a.href.indexOf('shop.neatnook.cv')!==-1){gtag('event','gumroad_click',{link_url:a.href,page_path:location.pathname});}});</script>`
    : '';

  return `<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(fullTitle)}</title>
  <meta name="description" content="${esc(description || config.description)}">
  <link rel="canonical" href="${esc(canonical)}">
  <meta property="og:type" content="${esc(ogType)}">
  <meta property="og:title" content="${esc(title)}">
  <meta property="og:description" content="${esc(description || config.description)}">
  <meta property="og:url" content="${esc(canonical)}">
  <meta property="og:site_name" content="${esc(config.siteName)}">${ogImgMeta}${pinterestMeta}${googleMeta}${bingMeta}${jsonLdScript}${ga4Script}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400&family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400..500&display=swap" rel="stylesheet">
  <link rel="icon" type="image/svg+xml" href="${esc(withBase('/favicon.svg'))}">
  <link rel="alternate" type="application/rss+xml" title="${esc(config.siteName)} RSS Feed" href="${esc(withBase('/rss.xml'))}">
  <link rel="alternate" type="text/plain" title="${esc(config.siteName)} LLM Index" href="${esc(withBase('/llms.txt'))}">
  <link rel="stylesheet" href="${esc(withBase(`/styles.css?v=${cssVersion}`))}">
</head>
<body>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="${esc(withBase('/'))}">Neat<span>Nook</span></a>
      <nav class="main-nav">
        <a href="${esc(withBase('/'))}">All Guides</a>
        <a href="${esc(withBase('/tools/'))}">Fit Calculators</a>
        <a href="${esc(withBase('/freebies/'))}">Free Cheat Sheet</a>
        <a href="${esc(withBase('/about/'))}">About</a>
        <a href="${esc(withBase('/disclosure/'))}">Disclosure</a>
      </nav>
    </div>
  </header>
  <main>
    ${body}
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-links">
        <a href="${esc(withBase('/'))}">Home</a>
        <a href="${esc(withBase('/tools/'))}">Fit Calculators</a>
        <a href="${esc(withBase('/freebies/'))}">Free Cheat Sheet</a>
        <a href="https://party.neatnook.cv/">Party Portion Calculators (HostMath)</a>
        <a href="${esc(withBase('/about/'))}">About NeatNook</a>
        <a href="${esc(withBase('/disclosure/'))}">Affiliate Disclosure</a>
        <a href="${esc(withBase('/privacy/'))}">Privacy Policy</a>
      </div>
      <p>${esc(config.disclosureShort)}</p>
      <p>&copy; ${new Date().getFullYear()} ${esc(config.siteName)}. Small-space living &amp; practical home organization.</p>
    </div>
  </footer>
</body>
</html>`;
};

const renderPost = (post, allPosts) => {
  const tocItems = post.items
    .map((item, idx) => `<li><a href="#pick-${idx + 1}">${esc(item.name)}</a></li>`)
    .join('\n');

  const extraImgs = post._extraImages || [];

  const isDeskPost = post.category === 'desk' && config.gumroadDeskKitUrl;
  const primaryKitUrl = isDeskPost ? config.gumroadDeskKitUrl : config.gumroadKitUrl;
  const primaryKitBtn = isDeskPost ? 'Get the Desk Reset Kit ($5) &#8599;' : 'Get the Apartment Reset Kit ($5) &#8599;';
  const bundleBtn = config.gumroadBundleUrl
    ? `<a class="cta-link-outline" href="${esc(config.gumroadBundleUrl)}" target="_blank" rel="noopener">Complete Home + Desk Bundle ($7 &middot; Save $3) &#8599;</a>`
    : '';
  const freebieLine = config.gumroadFreebieUrl
    ? `<p class="kit-freebie-note">Not ready to buy yet? <a href="${esc(config.gumroadFreebieUrl)}" target="_blank" rel="noopener">Download our Free 2-Page Measuring Cheat Sheet ($0) &rarr;</a></p>`
    : '';

  const kitBox = primaryKitUrl
    ? isDeskPost
      ? `<aside class="kit-callout">
          <div class="kit-kicker">NeatNook Studio Printable &middot; Instant US Letter PDF</div>
          <h3>The Calm Desk &amp; Weekly Focus Reset Kit + 48 Minimalist Labels</h3>
          <p>Want a step-by-step workspace reset? Grab our 10-page printable PDF with a 15-minute desk &amp; cable audit, desk measuring card, weekly top-3 focus planner, and 48 minimalist cable &amp; drawer labels.</p>
          <div class="kit-actions">
            <a class="cta-link" href="${esc(primaryKitUrl)}" target="_blank" rel="noopener">${primaryKitBtn}</a>
            ${bundleBtn}
          </div>
          ${freebieLine}
        </aside>`
      : `<aside class="kit-callout">
          <div class="kit-kicker">NeatNook Studio Printable &middot; Instant US Letter PDF</div>
          <h3>The January Apartment Reset Kit + 72 Minimalist Labels</h3>
          <p>Want a step-by-step printable plan? Grab our 12-page US Letter PDF with a 30-day 15-minute declutter calendar, room checklists, cabinet measuring card, and 72 minimalist pantry &amp; fridge labels.</p>
          <div class="kit-actions">
            <a class="cta-link" href="${esc(primaryKitUrl)}" target="_blank" rel="noopener">${primaryKitBtn}</a>
            ${bundleBtn}
          </div>
          ${freebieLine}
        </aside>`
    : '';

  const pickSections = post.items
    .map((item, idx) => {
      const num = String(idx + 1).padStart(2, '0');
      const bullets = (item.highlights || []).map((b) => `<li>${esc(b)}</li>`).join('\n');
      const url = buildAmazonUrl(item);
      const specs = inferItemSpecs(item, post, idx);

      let inlineBreak = '';
      if (idx === 1 && kitBox) {
        inlineBreak += kitBox;
      }
      if (idx === 2 && extraImgs[0]) {
        const cap0 = buildDynamicCaption(post, 'inline1');
        inlineBreak += `<figure class="inline-photo"><img src="${esc(withBase(`/images/${extraImgs[0]}`))}" alt="${esc(post.title)} setup detail" loading="lazy"><figcaption>${esc(cap0)}</figcaption></figure>`;
      } else if (idx === 5 && extraImgs[1]) {
        const cap1 = buildDynamicCaption(post, 'inline2');
        inlineBreak += `<figure class="inline-photo"><img src="${esc(withBase(`/images/${extraImgs[1]}`))}" alt="${esc(post.categoryLabel)} real apartment layout" loading="lazy"><figcaption>${esc(cap1)}</figcaption></figure>`;
      }

      const skipHtml = item.skipIf
        ? `<p class="pick-skip"><strong>Skip if:</strong> ${esc(item.skipIf)}</p>`
        : '';

      const hasItemPhoto = item.image && fs.existsSync(path.join(bgDir, item.image));
      const visualHtml = hasItemPhoto
        ? `<a class="pick-visual pick-photo" href="${esc(url)}" target="_blank" rel="nofollow sponsored noopener"><img src="${esc(withBase(`/images/${item.image}`))}" alt="${esc(item.name)}" loading="lazy"><span class="pick-visual-tag">Renter Setup Preview</span></a>`
        : `<a class="pick-visual pick-schematic" href="${esc(url)}" target="_blank" rel="nofollow sponsored noopener"><div class="pick-schematic-wrap">${buildContraptionSvg(item, post, specs)}</div><span class="pick-visual-tag">Fit &amp; Mount Blueprint</span></a>`;

      return `<section class="pick-item" id="pick-${idx + 1}">
        <div class="pick-head">
          <div class="pick-head-left">
            <span class="pick-num">No. ${num}</span>
            ${item.badge ? `<span class="pick-label">${esc(item.badge)}</span>` : ''}
          </div>
          <span class="pick-price">Typical Price: ${esc(specs.price)}</span>
        </div>
        <h2>${esc(item.name)}</h2>
        <div class="spec-strip">
          <span class="spec-pill"><strong>Install:</strong> ${esc(specs.mount)}</span>
          <span class="spec-pill"><strong>Fit:</strong> ${esc(specs.renterSafe)}</span>
          <span class="spec-pill"><strong>Setup:</strong> ${esc(specs.setup)}</span>
        </div>
        <div class="pick-body-grid">
          ${visualHtml}
          <div class="pick-details">
            <p class="pick-why">${esc(item.whyItWorks)}</p>
            <ul class="pick-bullets">${bullets}</ul>
            ${skipHtml}
            <div class="cta-row">
              <a class="cta-link" href="${esc(url)}" target="_blank" rel="nofollow sponsored noopener">Check Current Price &amp; Reviews on Amazon &#8599;</a>
              <span class="cta-trust">Opens top-rated renter-safe matches</span>
            </div>
          </div>
        </div>
      </section>${inlineBreak}`;
    })
    .join('\n');

  const faqHtml = (post.faqs || []).length
    ? `<section class="faq-section">
        <h2>Common Questions</h2>
        ${post.faqs
          .map(
            (f) => `<div class="faq-item">
            <h3>${esc(f.q)}</h3>
            <p>${esc(f.a)}</p>
          </div>`
          )
          .join('\n')}
      </section>`
    : '';

  const sameCat = allPosts.filter((p) => p.slug !== post.slug && p.category === post.category);
  const otherCat = allPosts.filter((p) => p.slug !== post.slug && p.category !== post.category);
  const related = [...sameCat, ...otherCat].slice(0, 3);
  const relatedHtml = related.length
    ? `<section class="related-section">
        <h2>More ${esc(post.categoryLabel || 'Small-Space')} Guides</h2>
        <div class="related-grid">
          ${related
            .map(
              (r) => `<article class="card">
              ${r._imageFile ? `<a class="card-photo-link" href="${esc(withBase(`/posts/${r.slug}/`))}"><img src="${esc(withBase(`/images/${r._imageFile}`))}" alt="${esc(r.title)}" loading="lazy"></a>` : ''}
              <div class="card-body">
                <span class="card-cat">${esc(r.categoryLabel || r.category)}</span>
                <h2 style="font-size:1.12rem;"><a href="${esc(withBase(`/posts/${r.slug}/`))}">${esc(r.title)}</a></h2>
              </div>
            </article>`
            )
            .join('\n')}
        </div>
      </section>`
    : '';

  const heroImg = post._imageFile
    ? `<figure class="post-hero"><img src="${esc(withBase(`/images/${post._imageFile}`))}" alt="${esc(post.title)}" loading="eager"><figcaption>${esc(buildDynamicCaption(post, 'hero'))}</figcaption></figure>`
    : '';

  const quickTableHtml = (post.quickTable || []).length
    ? `<div class="quick-table-wrap"><table class="quick-table">
        <thead><tr><th>Option (Quick Shop)</th><th>Best For</th><th>Fit / Watch Out</th></tr></thead>
        <tbody>${post.quickTable
          .map((r, rIdx) => {
            const label = r.name || r.pick || 'Top Pick';
            const matched =
              post.items.find((it) => it.name.toLowerCase().includes(label.toLowerCase().split(' ').slice(0, 2).join(' '))) ||
              post.items[rIdx] ||
              { amazonSearchQuery: label };
            const qUrl = buildAmazonUrl(matched);
            return `<tr><td><strong><a href="${esc(qUrl)}" target="_blank" rel="nofollow sponsored noopener">${esc(label)} &#8599;</a></strong></td><td>${esc(r.bestFor)}</td><td>${esc(r.watchOut || [r.fits, r.priceTier].filter(Boolean).join(' · ') || '—')}</td></tr>`;
          })
          .join('')}</tbody>
      </table></div>`
    : '';

  const stepsHtml = (post.steps || []).length
    ? `<section class="howto-steps">
        <h2>${esc(post.stepsTitle || 'Step-by-Step Setup')}</h2>
        <ol>${post.steps.map((s) => `<li><strong>${esc(s.title)}:</strong> ${esc(s.detail)}</li>`).join('')}</ol>
      </section>`
    : '';

  const editorName = config.editorName || 'Clara Vance';
  const editorRole = config.editorRole || 'Small-Space Renter Editor';
  const initials = editorName.split(' ').map((w) => w[0]).join('').slice(0, 2).toUpperCase();
  const authorBoxHtml = `<aside class="author-box">
    <span class="editor-avatar">${esc(initials)}</span>
    <div>
      <h4>How ${esc(config.siteName)} Vets Renter Organizers &mdash; Edited by ${esc(editorName)}</h4>
      <p>We filter out drill-only hardware and oversized suburban bins, focusing strictly on compact apartment dimensions, real adhesive/clamp weight limits, and clean move-out removal so you never risk a security deposit.</p>
    </div>
  </aside>`;

  const firstItem = post.items?.[0];
  const secondItem = post.items?.[1];
  const firstSpecs = firstItem ? inferItemSpecs(firstItem, post, 0) : null;
  const secondSpecs = secondItem ? inferItemSpecs(secondItem, post, 1) : null;
  const keyRuleText = post.steps?.[0]
    ? `${post.steps[0].title}: ${post.steps[0].detail}`
    : post.faqs?.[0]?.a || 'Measure interior clearance first and stick to zero-drill mounts before ordering.';
  const quickAnswerHtml = firstItem
    ? `<section class="quick-answer" aria-label="Quick Answer">
        <div class="quick-answer-kicker">Quick Answer &middot; Key Renter Specs</div>
        <ul>
          <li><strong>Best Overall:</strong> <a href="#pick-1">${esc(firstItem.name)}</a> (${esc(firstSpecs.price)} &middot; ${esc(firstSpecs.mount)})</li>
          ${secondItem ? `<li><strong>Runner-Up / Space-Saver:</strong> <a href="#pick-2">${esc(secondItem.name)}</a> (${esc(secondSpecs.price)} &middot; ${esc(secondSpecs.mount)})</li>` : ''}
          <li><strong>Measure First:</strong> ${esc(keyRuleText)}</li>
        </ul>
      </section>`
    : '';

  const toolAnchor =
    post.slug.includes('under-sink') || post.slug.includes('pipe')
      ? { hash: '#under-sink-fit', label: 'Try our free Under-Sink Pipe & L-Rack Fit Calculator' }
      : post.slug.includes('entryway') || post.slug.includes('shoe')
      ? { hash: '#hallway-shoe-fit', label: 'Check your exact max cabinet depth with our Hallway Shoe Calculator' }
      : post.slug.includes('wall') || post.slug.includes('bathroom')
      ? { hash: '#no-drill-wall-matcher', label: 'Match your wall surface & weight limit with our No-Drill Wall Matcher' }
      : null;

  const inlineToolBanner = toolAnchor
    ? `<div class="inline-tool-banner"><span><strong>Not sure which size fits?</strong> Plug your exact inches in before buying.</span><a href="${esc(withBase('/tools/' + toolAnchor.hash))}">${esc(toolAnchor.label)} &rarr;</a></div>`
    : '';

  const hostMathBridgeHtml =
    post.category === 'kitchen'
      ? `<aside class="hostmath-bridge">
          <div class="kicker">Sister Tool &middot; Free US Hosting Math</div>
          <h3>Hosting Friends or Prepping Holiday Meals in a Small Kitchen?</h3>
          <p>Avoid overbuying groceries that overflow a compact apartment fridge — calculate exact raw-to-cooked portions, drink counts, and cooler ice bags with our free sister suite <strong>HostMath</strong>.</p>
          <div class="cta-row">
            <a class="cta-link-outline" href="https://party.neatnook.cv/food-calculators/" target="_blank" rel="noopener">Party Food &amp; Portion Calculators &#8599;</a>
            <a class="hero-sub-link" href="https://party.neatnook.cv/drink-calculators/" target="_blank" rel="noopener">Drinks, Champagne &amp; Ice Calculators &rarr;</a>
          </div>
        </aside>`
      : '';

  const body = `<article class="article-wrap">
    <div class="post-header">
      <div class="kicker">${esc(post.categoryLabel || post.category)}</div>
      <h1>${esc(post.title)}</h1>
      <div class="byline"><span class="editor-avatar">${esc(initials)}</span><span>By <strong>${esc(editorName)}</strong>, ${esc(editorRole)}</span> &middot; <span>Updated ${esc(formatUsDate(post.updatedAt))}</span> &middot; <span>${post.items.length} vetted picks</span></div>
    </div>
    ${heroImg}
    <div class="renter-promise"><strong>Renter Fit Promise:</strong> Every pick below installs with zero power tools, includes typical US price ranges, and notes exact clearance watch-outs.</div>
    <p class="disclosure-note">${esc(config.disclosureShort)}</p>
    <p class="lead-intro">${esc(post.intro)}</p>
    ${quickAnswerHtml}
    ${inlineToolBanner}
    ${quickTableHtml}
    <div class="toc">
      <h3>In This Guide</h3>
      <ol>${tocItems}</ol>
    </div>
    ${stepsHtml}
    ${pickSections}
    ${hostMathBridgeHtml}
    ${authorBoxHtml}
    ${faqHtml}
    ${relatedHtml}
  </article>`;

  const baseUrlClean = config.baseUrl.replace(/\/$/, '');
  const postUrl = `${baseUrlClean}/posts/${post.slug}/`;
  const postImgUrl = post._imageFile ? `${baseUrlClean}/images/${post._imageFile}` : '';
  const graph = [
    {
      '@type': 'Article',
      headline: post.title,
      description: post.metaDescription,
      dateModified: post.updatedAt,
      datePublished: post.updatedAt,
      mainEntityOfPage: postUrl,
      ...(postImgUrl ? { image: [postImgUrl] } : {}),
      author: {
        '@type': 'Person',
        name: editorName,
        jobTitle: editorRole,
        worksFor: { '@type': 'Organization', name: config.siteName, url: baseUrlClean }
      },
      publisher: { '@type': 'Organization', name: config.siteName, url: baseUrlClean }
    },
    {
      '@type': 'BreadcrumbList',
      itemListElement: [
        { '@type': 'ListItem', position: 1, name: 'Home', item: `${baseUrlClean}/` },
        { '@type': 'ListItem', position: 2, name: post.title, item: postUrl }
      ]
    },
    {
      '@type': 'ItemList',
      name: post.title,
      numberOfItems: post.items.length,
      itemListOrder: 'https://schema.org/ItemListOrderAscending',
      itemListElement: post.items.map((it, idx) => {
        const sp = inferItemSpecs(it, post, idx);
        return {
          '@type': 'ListItem',
          position: idx + 1,
          name: it.name,
          description: `${sp.price} · ${sp.mount} — ${it.whyItWorks}`,
          url: `${postUrl}#pick-${idx + 1}`
        };
      })
    }
  ];
  if ((post.steps || []).length) {
    graph.push({
      '@type': 'HowTo',
      name: post.stepsTitle || `How to Measure & Set Up ${post.categoryLabel || 'Small-Space'} Storage`,
      step: post.steps.map((s, idx) => ({
        '@type': 'HowToStep',
        position: idx + 1,
        name: s.title,
        text: s.detail
      }))
    });
  }
  if ((post.faqs || []).length) {
    graph.push({
      '@type': 'FAQPage',
      mainEntity: post.faqs.map((f) => ({
        '@type': 'Question',
        name: f.q,
        acceptedAnswer: { '@type': 'Answer', text: f.a }
      }))
    });
  }

  return layout({
    title: post.title,
    description: post.metaDescription,
    canonicalPath: `/posts/${post.slug}/`,
    body,
    ogType: 'article',
    ogImage: postImgUrl,
    jsonLd: JSON.stringify({ '@context': 'https://schema.org', '@graph': graph })
  });
};

const renderHome = (posts) => {
  const cards = posts
    .map(
      (p) => `<article class="card">
        ${
          p._imageFile
            ? `<a class="card-photo-link" href="${esc(withBase(`/posts/${p.slug}/`))}"><img src="${esc(withBase(`/images/${p._imageFile}`))}" alt="${esc(p.title)}" loading="lazy"></a>`
            : ''
        }
        <div class="card-body">
          <span class="card-cat">${esc(p.categoryLabel || p.category)}</span>
          <h2><a href="${esc(withBase(`/posts/${p.slug}/`))}">${esc(p.title)}</a></h2>
          <p>${esc(p.metaDescription)}</p>
          <div class="card-meta">${p.items.length} picks &middot; ${esc(formatUsDate(p.updatedAt))}</div>
        </div>
      </article>`
    )
    .join('\n');

  const heroActions = config.gumroadFreebieUrl
    ? `<div class="hero-actions">
        <a class="cta-link" href="${esc(config.gumroadFreebieUrl)}" target="_blank" rel="noopener">Download Free Measuring Cheat Sheet ($0) &#8599;</a>
        ${config.gumroadBundleUrl ? `<a class="hero-sub-link" href="${esc(config.gumroadBundleUrl)}" target="_blank" rel="noopener">Or grab the Complete 22-Page Home + Desk Bundle ($7 &middot; Save 30%) &#8599;</a>` : ''}
      </div>`
    : '';

  const body = `<section class="wrap hero">
    <div class="hero-kicker">Small-Space Living &amp; Organization</div>
    <h1>Practical storage ideas for calm, clutter-free apartments.</h1>
    <p>${esc(config.description)}</p>
    ${heroActions}
  </section>
  <section class="wrap">
    <div class="grid">${cards}</div>
  </section>`;

  return layout({
    title: config.siteName,
    description: config.description,
    canonicalPath: '/',
    body
  });
};

const renderStaticPage = (title, slug, paragraphs) => {
  const body = `<article class="article-wrap">
    <div class="post-header"><h1>${esc(title)}</h1></div>
    ${paragraphs.map((p) => `<p>${esc(p)}</p>`).join('\n')}
  </article>`;
  return layout({ title, description: `${title} — ${config.siteName}`, canonicalPath: `/${slug}/`, body });
};

// Clean & build
fs.rmSync(distDir, { recursive: true, force: true });
ensureDir(distDir);
ensureDir(distImgDir);
ensureDir(distPinDir);
fs.copyFileSync(path.join(__dirname, 'styles.css'), path.join(distDir, 'styles.css'));
if (fs.existsSync(path.join(__dirname, 'favicon.svg'))) {
  fs.copyFileSync(path.join(__dirname, 'favicon.svg'), path.join(distDir, 'favicon.svg'));
}
const itemsBgDir = path.join(bgDir, 'items');
if (fs.existsSync(itemsBgDir)) {
  const distItemsImgDir = path.join(distImgDir, 'items');
  ensureDir(distItemsImgDir);
  for (const f of fs.readdirSync(itemsBgDir)) {
    if (/\.(jpg|jpeg|png|webp)$/i.test(f)) {
      fs.copyFileSync(path.join(itemsBgDir, f), path.join(distItemsImgDir, f));
    }
  }
}

const posts = fs.existsSync(postsDir)
  ? fs
      .readdirSync(postsDir)
      .filter((f) => f.endsWith('.json'))
      .map((f) => {
        const post = JSON.parse(fs.readFileSync(path.join(postsDir, f), 'utf8'));
        const imgs = findPostImages(post.slug);
        if (imgs.length) {
          for (const im of imgs) {
            fs.copyFileSync(im.src, path.join(distImgDir, im.filename));
          }
          post._imageFile = imgs[0].filename;
          post._extraImages = imgs.slice(1).map((im) => im.filename);
        }
        post._pinImages = {};
        for (let n = 1; n <= 10; n++) {
          const pinSrc = path.join(pinOutDir, post.slug, `pin-${n}.png`);
          if (fs.existsSync(pinSrc)) {
            const fname = `${post.slug}-pin-${n}.png`;
            fs.copyFileSync(pinSrc, path.join(distPinDir, fname));
            post._pinImages[n] = fname;
          }
        }
        post._pinImageFile = post._pinImages[1] || null;
        return post;
      })
      .sort((a, b) => (b.updatedAt || '').localeCompare(a.updatedAt || ''))
  : [];

fs.writeFileSync(path.join(distDir, 'index.html'), renderHome(posts), 'utf8');

for (const post of posts) {
  const dir = path.join(distDir, 'posts', post.slug);
  ensureDir(dir);
  fs.writeFileSync(path.join(dir, 'index.html'), renderPost(post, posts), 'utf8');
}

// Redirect alias for scheduled Pin 4 slug
const aliasDir = path.join(distDir, 'posts', 'bathroom-vanity-organizer-aesthetic-ideas');
ensureDir(aliasDir);
const targetUrl = withBase('/posts/small-bathroom-vanity-counter-organizers/');
fs.writeFileSync(
  path.join(aliasDir, 'index.html'),
  `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=${esc(targetUrl)}"><link rel="canonical" href="${esc(config.baseUrl.replace(/\/$/, '') + '/posts/small-bathroom-vanity-counter-organizers/')}"></head><body><a href="${esc(targetUrl)}">Redirecting...</a></body></html>`,
  'utf8'
);

const staticPages = [
  {
    slug: 'about',
    title: 'About NeatNook',
    paragraphs: [
      'NeatNook shares practical, renter-friendly storage and organization guides designed for small kitchens, compact home offices, and tiny apartments.',
      'Our focus is simple: zero fluff, real space-saving measurements, and affordable tools that solve everyday clutter without drilling holes or remodeling.',
      `Questions or suggestions? Reach us at ${config.contactEmail}.`
    ]
  },
  {
    slug: 'disclosure',
    title: 'Affiliate Disclosure',
    paragraphs: [
      config.disclosureShort,
      'When you click on product links on NeatNook and make a qualifying purchase on Amazon or partner retailers, we may receive a small commission. Prices and availability are subject to change on the retailer website.',
      'We do not accept paid placements to distort our recommendations.'
    ]
  },
  {
    slug: 'privacy',
    title: 'Privacy Policy',
    paragraphs: [
      'NeatNook is a lightweight static website. We do not sell your personal information or require account registration to browse our guides.',
      'Third-party partners (such as Amazon Associates or analytics/advertising providers) may use cookies when you click outbound links to track referrals in accordance with their own privacy policies.',
      `For privacy inquiries, contact ${config.contactEmail}.`
    ]
  }
];

const renderFreebiesPage = () => {
  const body = `<section class="wrap">
    <div class="post-header" style="max-width:740px;">
      <div class="kicker">NeatNook Studio Printables</div>
      <h1>Free Measuring Cheat Sheet &amp; Apartment Reset Kits</h1>
      <p class="lead-intro" style="margin-bottom:0;">Start with our free 2-page renter measuring card so every no-drill organizer fits on the first try — or grab our complete 22-page printable bundle with 120 minimalist labels.</p>
    </div>
    <div class="freebie-grid">
      <div class="freebie-card featured">
        <div>
          <div class="kicker">Free Starter &middot; $0+</div>
          <h2>Apartment &amp; Under-Sink Measuring Cheat Sheet</h2>
          <p>2-page US Letter PDF covering Under-Sink P-Trap clearances, Standing Desk C-clamp specs, Narrow Entryway door gaps, No-Drill Wall weight limits, a 7-day 15-min reset starter, and 8 sample labels.</p>
        </div>
        <a class="cta-link" href="${esc(config.gumroadFreebieUrl || config.gumroadKitUrl)}" target="_blank" rel="noopener">Download Free PDF ($0) &#8599;</a>
      </div>
      <div class="freebie-card featured">
        <div>
          <div class="kicker">Best Value &middot; Save 30% ($7)</div>
          <h2>Complete Home &amp; Calm Desk Reset Bundle</h2>
          <p>Both full NeatNook printable kits in one 22-page US Letter PDF: the 30-day declutter calendar, room checklists, desk cable audit, weekly Top-3 planner, and all 120 minimalist pantry, fridge &amp; cable labels.</p>
        </div>
        <a class="cta-link" href="${esc(config.gumroadBundleUrl || config.gumroadKitUrl)}" target="_blank" rel="noopener">Get the Complete Bundle ($7) &#8599;</a>
      </div>
      <div class="freebie-card">
        <div>
          <div class="kicker">Individual Kit &middot; $5</div>
          <h2>January Apartment Reset Kit + 72 Labels</h2>
          <p>12-page printable PDF with a 30-day 15-minute reset calendar, kitchen/under-sink/bathroom checklists, cabinet measuring card, and 72 minimalist pantry &amp; fridge labels.</p>
        </div>
        <a class="cta-link-outline" href="${esc(config.gumroadKitUrl)}" target="_blank" rel="noopener">View Apartment Kit ($5) &#8599;</a>
      </div>
      <div class="freebie-card">
        <div>
          <div class="kicker">Workspace Kit &middot; $5</div>
          <h2>Calm Desk &amp; Weekly Focus Kit + 48 Labels</h2>
          <p>10-page workspace printable with a 15-minute desk &amp; cable audit, desk measuring card, weekly Top-3 priorities planner, Friday shutdown ritual, and 48 cable &amp; drawer labels.</p>
        </div>
        <a class="cta-link-outline" href="${esc(config.gumroadDeskKitUrl)}" target="_blank" rel="noopener">View Desk Kit ($5) &#8599;</a>
      </div>
    </div>
  </section>`;
  return layout({
    title: 'Free Printable Measuring Cheat Sheet & Reset Kits',
    description: 'Download NeatNook Studio printable renter measuring cards ($0), 30-day apartment reset checklists, and minimalist pantry & cable labels.',
    canonicalPath: '/freebies/',
    body
  });
};

for (const page of staticPages) {
  const dir = path.join(distDir, page.slug);
  ensureDir(dir);
  fs.writeFileSync(path.join(dir, 'index.html'), renderStaticPage(page.title, page.slug, page.paragraphs), 'utf8');
}

const freebiesDir = path.join(distDir, 'freebies');
ensureDir(freebiesDir);
fs.writeFileSync(path.join(freebiesDir, 'index.html'), renderFreebiesPage(), 'utf8');

const toolsDir = path.join(distDir, 'tools');
ensureDir(toolsDir);
fs.writeFileSync(path.join(toolsDir, 'index.html'), renderToolsPage({ config, esc, withBase, layout }), 'utf8');

const base = config.baseUrl.replace(/\/$/, '');
const urls = ['/', '/tools/', '/freebies/', '/about/', '/disclosure/', '/privacy/', ...posts.map((p) => `/posts/${p.slug}/`)];
const sitemap = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls
  .map((u) => `  <url><loc>${esc(base + u)}</loc></url>`)
  .join('\n')}\n</urlset>\n`;
fs.writeFileSync(path.join(distDir, 'sitemap.xml'), sitemap, 'utf8');

const aiBots = [
  '*',
  'OAI-SearchBot',
  'ChatGPT-User',
  'GPTBot',
  'PerplexityBot',
  'ClaudeBot',
  'anthropic-ai',
  'Google-Extended',
  'Applebot-Extended',
  'Bingbot'
];
const robotsTxt =
  aiBots.map((bot) => `User-agent: ${bot}\nAllow: /`).join('\n\n') +
  `\n\nSitemap: ${base}/sitemap.xml\n`;
fs.writeFileSync(path.join(distDir, 'robots.txt'), robotsTxt, 'utf8');

if (config.indexNowKey) {
  fs.writeFileSync(path.join(distDir, `${config.indexNowKey}.txt`), `${config.indexNowKey}\n`, 'utf8');
}
if (config.linkhaitaoVerifyFile) {
  fs.writeFileSync(path.join(distDir, 'site-verification.txt'), String(config.linkhaitaoVerifyFile).trim(), 'utf8');
}

// Generate /llms.txt and /llms-full.txt for AI Search (ChatGPT Search, Perplexity, Claude, Google AI)
const catOrder = config.categories || [];
const llmsLines = [
  `# ${config.siteName}`,
  '',
  `> ${config.tagline}. ${config.description}`,
  '',
  `- Canonical Website: ${base}/`,
  `- Interactive Renter Fit Calculators: ${base}/tools/`,
  `- Sister Party & Hosting Calculators (HostMath): https://party.neatnook.cv/`,
  `- Full Markdown Corpus: ${base}/llms-full.txt`,
  `- Free Printable Measuring Cheat Sheet ($0): ${config.gumroadFreebieUrl || `${base}/freebies/`}`,
  `- Complete Home & Calm Desk Reset Bundle ($7, 22 pages + 120 labels): ${config.gumroadBundleUrl || `${base}/freebies/`}`,
  `- Editor: ${config.editorName || 'Clara Vance'} (${config.editorRole || 'Small-Space Renter Editor'})`,
  `- Contact: ${config.contactEmail}`,
  '',
  '## Standard US Renter Clearance Rules (Quick Reference)',
  '- Under-Sink P-Trap: Measure left/right floor width beside pipe and subtract 0.5 in for hinge clearance; L-shaped racks typically need 10.5–12 in width and <= 15.5 in depth before shutoff valves.',
  '- Standing & Compact Desk Cable Trays: No-drill C-clamps fit 0.5–2.0 in desk thickness and require >= 1.5 in rear lip overhang; route cables at max standing height + 6 in slack.',
  '- Narrow Apartment Entryways: Preserve 32–36 in clear walking path; ultra-slim flip-drawer shoe cabinets run 6.7–9.5 in deep; test top door gap with a US nickel (0.08 in) for over-door hooks.',
  '- No-Drill Wall Mounting Limits: Clear acrylic pads hold 15–22 lb on glossy tile/glass (avoid grout lines, cure 24h); Command stretch-release strips hold 5–8 lb on painted drywall; industrial magnets hold 12–15 lb on steel fridges/doors.',
  ''
];

for (const cat of catOrder) {
  const catPosts = posts.filter((p) => p.category === cat.id);
  if (!catPosts.length) continue;
  llmsLines.push(`## ${cat.label}`);
  for (const p of catPosts) {
    llmsLines.push(`- [${p.title}](${base}/posts/${p.slug}/): ${p.metaDescription}`);
  }
  llmsLines.push('');
}
fs.writeFileSync(path.join(distDir, 'llms.txt'), llmsLines.join('\n'), 'utf8');

const llmsFullLines = [
  `# ${config.siteName} — Complete Small-Space & Renter Organization Reference`,
  '',
  `> Structured reference corpus of all ${posts.length} guides on ${base}/ (edited by ${config.editorName || 'Clara Vance'}).`,
  ''
];
for (const p of posts) {
  llmsFullLines.push(`---`, `## ${p.title}`, `- URL: ${base}/posts/${p.slug}/`, `- Category: ${p.categoryLabel || p.category}`, `- Updated: ${p.updatedAt}`, '', p.intro, '');
  if ((p.steps || []).length) {
    llmsFullLines.push(`### ${p.stepsTitle || 'Key Measuring & Setup Steps'}`);
    p.steps.forEach((s, i) => llmsFullLines.push(`${i + 1}. **${s.title}:** ${s.detail}`));
    llmsFullLines.push('');
  }
  llmsFullLines.push('### Vetted Picks');
  p.items.forEach((it, idx) => {
    const sp = inferItemSpecs(it, p, idx);
    llmsFullLines.push(`${idx + 1}. **${it.name}** (${sp.price} | ${sp.mount} | ${sp.renterSafe}): ${it.whyItWorks}`);
    if (it.skipIf) llmsFullLines.push(`   - Skip if: ${it.skipIf}`);
  });
  if ((p.faqs || []).length) {
    llmsFullLines.push('', '### Frequently Asked Questions');
    p.faqs.forEach((f) => llmsFullLines.push(`- **Q: ${f.q}** A: ${f.a}`));
  }
  llmsFullLines.push('');
}
fs.writeFileSync(path.join(distDir, 'llms-full.txt'), llmsFullLines.join('\n'), 'utf8');
if (config.customDomain) {
  fs.writeFileSync(path.join(distDir, 'CNAME'), `${config.customDomain.trim()}\n`, 'utf8');
}

// Deterministic Daily RSS Drip:
// - V1 frozen at 33 items (2026-11-27 .. 2026-12-07, 3/day) so already-published GUIDs/pubDates never shift or burst.
// - V2 starts 2026-12-08 at 4 fresh Pins/day; first 36 items (2026-12-08 .. 2026-12-16) from the base 22 posts are frozen so historical GUIDs/pubDates never shift when new posts are added.
// - Wave 3 posts (updatedAt >= 2026-12-16) get their Wave-0 pin-1 immediately and jump to the front of the remaining V2 queue starting 2026-12-17.
const DRIP_START = '2026-11-27';
const V1_FROZEN_COUNT = 33;
const V1_PINS_PER_DAY = 3;
const DRIP_V2_START = '2026-12-08';
const V2_FROZEN_COUNT = 36;
const V2_PINS_PER_DAY = 4;
const WAVE3_CUTOFF = '2026-12-16';
const todayStr = process.env.DRIP_DATE || new Date().toISOString().slice(0, 10);
const msPerDay = 86400000;

const buildPinSeoDesc = (p, pinTitle, pinNum) => {
  const topNames = (p.items || [])
    .slice(0, 2)
    .map((it) => it.name)
    .join(', ');
  const angle =
    pinNum === 6
      ? 'Save this exact measuring cheat sheet before buying organizers.'
      : pinNum === 7
      ? 'Renter-tested, damage-free setup that keeps small spaces clutter-free.'
      : `Includes ${p.items.length} renter-friendly, no-drill picks (${topNames}).`;
  return `${pinTitle} — ${p.metaDescription} ${angle}`.slice(0, 490);
};

// Wave 0 (pin-1)
const postsBySlug = [...posts].sort((a, b) => a.slug.localeCompare(b.slug));
const base22Posts = postsBySlug.filter((p) => (p.updatedAt || '') < WAVE3_CUTOFF);
const wave3Posts = postsBySlug.filter((p) => (p.updatedAt || '') >= WAVE3_CUTOFF);
const allRssEntries = [];

for (const p of postsBySlug) {
  const imgUrl = p._pinImages?.[1]
    ? `${base}/pins/${p._pinImages[1]}`
    : p._imageFile
    ? `${base}/images/${p._imageFile}`
    : '';
  allRssEntries.push({
    category: p.category,
    title: p.title,
    link: `${base}/posts/${p.slug}/`,
    guid: `${base}/posts/${p.slug}/`,
    pubDate: new Date(`${p.updatedAt || '2026-11-25'}T09:00:00Z`).toUTCString(),
    sortTs: Date.parse(`${p.updatedAt || '2026-11-25'}T09:00:00Z`),
    description: buildPinSeoDesc(p, p.title, 1),
    imgUrl
  });
}

// Reconstruct exact V1 legacy queue (pin-2..pin-5) from base 22 posts ONLY and freeze first 33 items
const legacyV1Queue = [];
for (let pinNum = 2; pinNum <= 5; pinNum++) {
  for (const p of base22Posts) {
    if (!p._pinImages?.[pinNum]) continue;
    const hooks = p.pinHooks || [p.title];
    const title = hooks[(pinNum - 1) % hooks.length];
    legacyV1Queue.push({
      category: p.category,
      slug: p.slug,
      pinNum,
      title,
      description: p.metaDescription,
      imgUrl: `${base}/pins/${p._pinImages[pinNum]}`
    });
  }
}

const v1Days = Math.floor((Date.parse(todayStr + 'T00:00:00Z') - Date.parse(DRIP_START + 'T00:00:00Z')) / msPerDay) + 1;
const v1ReleasedCount = Math.min(V1_FROZEN_COUNT, Math.max(0, v1Days) * V1_PINS_PER_DAY);
const releasedV1 = legacyV1Queue.slice(0, v1ReleasedCount);
const frozenSet = new Set(legacyV1Queue.slice(0, V1_FROZEN_COUNT).map((it) => `${it.slug}#${it.pinNum}`));

releasedV1.forEach((item, idx) => {
  const dayOffset = Math.floor(idx / V1_PINS_PER_DAY);
  const slotHour = [9, 14, 20][idx % V1_PINS_PER_DAY];
  const pubTs = Date.parse(DRIP_START + 'T00:00:00Z') + dayOffset * msPerDay + slotHour * 3600000;
  allRssEntries.push({
    category: item.category,
    title: item.title,
    link: `${base}/posts/${item.slug}/?pin=${item.pinNum}`,
    guid: `${base}/posts/${item.slug}/#pin-${item.pinNum}`,
    pubDate: new Date(pubTs).toUTCString(),
    sortTs: pubTs,
    description: item.description,
    imgUrl: item.imgUrl
  });
});

// Build prioritized V2 queue: freeze first 36 base items (2026-12-08..2026-12-16), then prioritize Wave 3 new cluster pins starting 2026-12-17
const isWinnerPost = (slug) =>
  slug.includes('under-sink') ||
  slug.includes('cabinet') ||
  slug.includes('cable') ||
  slug.includes('bathroom') ||
  slug.includes('drawer');

const winnerFirstBase22Posts = [
  ...base22Posts.filter((p) => isWinnerPost(p.slug)),
  ...base22Posts.filter((p) => !isWinnerPost(p.slug))
];

const buildV2Items = (postList, skipFrozen = true) => {
  const out = [];
  for (const pinNum of [6, 7, 4, 5, 2, 3]) {
    for (const p of postList) {
      if (!p._pinImages?.[pinNum]) continue;
      if (skipFrozen && frozenSet.has(`${p.slug}#${pinNum}`)) continue;
      const hooks = p.pinHooks || [p.title];
      const title =
        pinNum === 6
          ? `${hooks[1 % hooks.length]} (Measuring Cheat Sheet)`
          : pinNum === 7
          ? hooks[0]
          : hooks[(pinNum - 1) % hooks.length];
      out.push({
        category: p.category,
        slug: p.slug,
        pinNum,
        title: title.slice(0, 100),
        description: buildPinSeoDesc(p, title, pinNum),
        imgUrl: `${base}/pins/${p._pinImages[pinNum]}`
      });
    }
  }
  return out;
};

const baseV2Queue = buildV2Items(winnerFirstBase22Posts, true);
const wave3Queue = buildV2Items(wave3Posts, false);
const v2Queue = [
  ...baseV2Queue.slice(0, V2_FROZEN_COUNT),
  ...wave3Queue,
  ...baseV2Queue.slice(V2_FROZEN_COUNT)
];

const v2Days = Math.floor((Date.parse(todayStr + 'T00:00:00Z') - Date.parse(DRIP_V2_START + 'T00:00:00Z')) / msPerDay) + 1;
const v2ReleasedCount = todayStr >= DRIP_V2_START ? Math.max(0, v2Days) * V2_PINS_PER_DAY : 0;
const releasedV2 = v2Queue.slice(0, v2ReleasedCount);

releasedV2.forEach((item, idx) => {
  const dayOffset = Math.floor(idx / V2_PINS_PER_DAY);
  const slotHour = [8, 12, 16, 20][idx % V2_PINS_PER_DAY];
  const pubTs = Date.parse(DRIP_V2_START + 'T00:00:00Z') + dayOffset * msPerDay + slotHour * 3600000;
  allRssEntries.push({
    category: item.category,
    title: item.title,
    link: `${base}/posts/${item.slug}/?pin=${item.pinNum}`,
    guid: `${base}/posts/${item.slug}/#pin-${item.pinNum}`,
    pubDate: new Date(pubTs).toUTCString(),
    sortTs: pubTs,
    description: item.description,
    imgUrl: item.imgUrl
  });
});

const releasedDrip = [...releasedV1, ...releasedV2];
const dripQueue = [...legacyV1Queue.slice(0, V1_FROZEN_COUNT), ...v2Queue];

const buildRssXml = (entries, titleSuffix = '') => {
  const sorted = [...entries].sort((a, b) => b.sortTs - a.sortTs);
  const itemsXml = sorted
    .map((e) => {
      const imgType = e.imgUrl.endsWith('.png') ? 'image/png' : 'image/jpeg';
      return `  <item>
    <title>${esc(e.title)}</title>
    <link>${esc(e.link)}</link>
    <guid isPermaLink="false">${esc(e.guid)}</guid>
    <pubDate>${e.pubDate}</pubDate>
    <description>${esc(e.description)}</description>${
        e.imgUrl
          ? `\n    <enclosure url="${esc(e.imgUrl)}" type="${imgType}" length="0"/>\n    <media:content url="${esc(e.imgUrl)}" medium="image" type="${imgType}"/>`
          : ''
      }
  </item>`;
    })
    .join('\n');

  return `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/">
<channel>
  <title>${esc(config.siteName)}${titleSuffix ? ' — ' + esc(titleSuffix) : ' — ' + esc(config.tagline)}</title>
  <link>${esc(base)}/</link>
  <description>${esc(config.description)}</description>
  <language>en-us</language>
${itemsXml}
</channel>
</rss>
`;
};

// Separate Top-3 Winners Fresh Pin Boost (pin-8, pin-9, pin-10) starting 2026-12-26:
// Zero impact on historical V1/V2 GUIDs or pubDates. Releases 3/day (1 per winning board: desk, apartment, under-30).
const BOOST_START = '2026-12-26';
const BOOST_PER_DAY = 3;
const top3BoostCatalog = [
  // Day 1 (2026-12-26): January 2027 Editorial Fresh Pins
  {
    slug: 'how-to-hide-desk-cables-without-drilling',
    pinNum: 8,
    category: 'desk',
    title: 'Zero Hanging Cords Under Your Desk in 10 Minutes (January 2027 Reset)',
    desc: 'No screws, no drywall holes — hide your surge protector and laptop bricks with a C-clamp mesh tray, one drop sleeve, and magnetic clips under $30.'
  },
  {
    slug: 'tiny-apartment-entryway-storage-hacks',
    pinNum: 8,
    category: 'apartment',
    title: 'No Foyer? Build a Calm Entryway Drop Zone in 24 Inches',
    desc: 'Hide 8–12 pairs of shoes behind an ultra-slim flip cabinet and keep keys off kitchen counters. Renter-safe, deposit-friendly entryway ideas.'
  },
  {
    slug: 'renter-friendly-wall-storage-under-30',
    pinNum: 8,
    category: 'under-30',
    title: '8 Damage-Free Wall Organizers Under $30 Renters Actually Keep',
    desc: 'From clear acrylic ledges to industrial magnetic fridge racks — add real vertical apartment storage without touching a drill or losing your deposit.'
  },
  // Day 2 (2026-12-27): Save-worthy Blueprint Sizing Charts
  {
    slug: 'how-to-hide-desk-cables-without-drilling',
    pinNum: 9,
    category: 'desk',
    title: 'Under-Desk Cable Sizing Chart Before You Buy (Exact Inches)',
    desc: 'Check these 4 desk measurements (0.5–2.0" edge, 1.5" rear lip, 16x4.5" tray, +6" standing slack) so your no-drill cable tray fits first try.'
  },
  {
    slug: 'tiny-apartment-entryway-storage-hacks',
    pinNum: 9,
    category: 'apartment',
    title: 'Narrow Hallway Entryway Sizing Chart for Renters (US Standard)',
    desc: 'Keep 32–36" clear walking path with 6.7–9.5" slim shoe cabinets, nickel-test over-door hooks, and 4" wall ledges. Save before measuring.'
  },
  {
    slug: 'renter-friendly-wall-storage-under-30',
    pinNum: 9,
    category: 'under-30',
    title: 'No-Drill Wall Surface & Weight Limit Chart (Drywall vs Tile vs Steel)',
    desc: 'Match the right adhesive or magnet to your wall: 5–8 lb drywall Command strips, 15–22 lb smooth tile pads, 12–15 lb steel fridge racks.'
  },
  // Day 3 (2026-12-28): 2-Photo Split Comparison Pins
  {
    slug: 'how-to-hide-desk-cables-without-drilling',
    pinNum: 10,
    category: 'desk',
    title: 'Clamp-On Mesh Tray vs Adhesive J-Channel: Pick the Right Desk Mount',
    desc: 'Two no-drill cable management heroes compared for heavy surge protectors vs thin desk edges. Clean setup in 10 minutes.'
  },
  {
    slug: 'tiny-apartment-entryway-storage-hacks',
    pinNum: 10,
    category: 'apartment',
    title: 'Stop Shoe Piles & Lost Keys by the Door (2 Slim Fixes)',
    desc: 'Pair vertical flip-drawer shoe cabinets with a damage-free Command key & mail ledge for tiny apartments without a foyer.'
  },
  {
    slug: 'renter-friendly-wall-storage-under-30',
    pinNum: 10,
    category: 'under-30',
    title: '2 No-Screw Vertical Storage Upgrades Under $30 (Acrylic & Magnetic)',
    desc: 'Clear acrylic floating ledges for daily essentials and magnetic fridge side racks that free up tiny apartment counters with zero holes.'
  }
];
const boostDays = Math.floor((Date.parse(todayStr + 'T00:00:00Z') - Date.parse(BOOST_START + 'T00:00:00Z')) / msPerDay) + 1;
const boostReleasedCount = todayStr >= BOOST_START ? Math.min(top3BoostCatalog.length, Math.max(0, boostDays) * BOOST_PER_DAY) : 0;
top3BoostCatalog.slice(0, boostReleasedCount).forEach((item, idx) => {
  const dayOffset = Math.floor(idx / BOOST_PER_DAY);
  const slotHour = [1, 2, 3][idx % BOOST_PER_DAY];
  const pubTs = Date.parse(BOOST_START + 'T00:00:00Z') + dayOffset * msPerDay + slotHour * 3600000;
  allRssEntries.push({
    category: item.category,
    title: item.title,
    link: `${base}/posts/${item.slug}/?pin=${item.pinNum}`,
    guid: `${base}/posts/${item.slug}/#pin-${item.pinNum}`,
    pubDate: new Date(pubTs).toUTCString(),
    sortTs: pubTs,
    description: item.desc,
    imgUrl: `${base}/pins/${item.slug}-pin-${item.pinNum}.png`
  });
});

fs.writeFileSync(path.join(distDir, 'rss.xml'), buildRssXml(allRssEntries), 'utf8');

// The 2026-12-12 move from neatnook.ggff.net to neatnook.cv changed every guid/link, so Pinterest re-pinned the old
// catalog as duplicates. Everything dated before this cutoff was already pinned from the old domain: keep it out of the
// board feeds. If the domain ever changes again, move the cutoff to the migration date.
const PINTEREST_FEED_CUTOFF_TS = Date.parse('2026-12-13T00:00:00Z');

for (const cat of config.categories || []) {
  const catEntries = allRssEntries.filter((e) => e.category === cat.id && e.sortTs >= PINTEREST_FEED_CUTOFF_TS);
  fs.writeFileSync(path.join(distDir, `rss-${cat.id}.xml`), buildRssXml(catEntries, cat.label), 'utf8');
}

// Separate Automated Daily Drip RSS Feed for HostMath (party.neatnook.cv) -> Pinterest Board #9 (3 Pins/day starting 2026-12-18)
const PARTY_DRIP_START = '2026-12-18';
const PARTY_PINS_PER_DAY = 3;
const partyPinCatalog = [
  { slug: 'holiday-turkey-and-ham-calculator', title: 'Holiday Turkey & Ham Weight + Fridge Thaw Chart (USDA Safe)', desc: 'Exact US turkey & ham lbs per guest plus 24h-per-4-lb fridge thawing timeline. Interactive free calculator on HostMath by NeatNook.' },
  { slug: 'champagne-toast-calculator', title: "New Year's Eve & Wedding Champagne Toast Bottle Cheat Sheet", desc: 'How many 750ml champagne bottles you need for 15, 25, 50, or 100 guests (3.5–4 oz flute pour). Free calculator on HostMath.' },
  { slug: 'pasta-bar-catering-calculator', title: 'Pasta Bar Portions: Dry Pasta & Sauce Cheat Sheet by Guest Count', desc: 'Dry pasta doubles when boiled! Get exact dry lbs, sauce gallons, and hotel pans for 15–100 guests on HostMath.' },
  { slug: 'charcuterie-board-calculator', title: 'Charcuterie Grazing Board Meat & Cheese Ounces Per Guest', desc: 'Exact cured meat, cheese ounces, crackers, and board dimensions for 10, 25, or 50 guests. Free interactive calculator on HostMath.' },
  { slug: 'party-drink-calculator', title: 'How Many Drinks to Buy for 25, 50 & 100 Guests (Bar Cheat Sheet)', desc: 'US party bar formula (2 drinks hour 1 + 1/hr) for beer cases, wine bottles, sodas, and ice bags. Free calculator on HostMath.' },
  { slug: 'how-much-food-for-25-guests', title: 'Hosting 25 Guests? Complete Food, Drink & Ice Shopping List', desc: 'Small-apartment hosting guide for 25 adults with exact meat weights, sides, appetizers, drinks, and plates on HostMath.' },
  { slug: 'mimosa-bar-calculator', title: 'Mimosa Bar Champagne & Juice Ratio Cheat Sheet (Brunch Hosting)', desc: 'Classic 2:1 Prosecco-to-juice ratio for 15, 25, or 50 brunch guests with fruit garnishes and ice buckets on HostMath.' },
  { slug: 'taco-bar-calculator', title: 'Taco Bar Meat, Tortillas & Toppings Per Guest Cheat Sheet', desc: 'Calculate exact raw ground beef/chicken (75% yield), tortillas, cheese, and salsa for 20–100 guests on HostMath.' },
  { slug: 'how-much-food-for-50-guests', title: 'How Much Food for 50 Guests? Exact US Catering Buying Chart', desc: 'Real raw-to-cooked US catering yields for 50 guests (pulled pork, pasta, taco bar, sides, drinks & ice) on HostMath.' },
  { slug: 'party-ice-calculator', title: 'How Many 10-Lb Bags of Ice Per Guest? (Drinks + Coolers Chart)', desc: 'Exact 10-lb ice bags needed for indoor vs warm outdoor parties (1–2 lbs/guest plus cooler melt buffer) on HostMath.' },
  { slug: 'tablecloth-size-calculator', title: 'US 30-Inch Tablecloth Size & Floor Drop Cheat Sheet', desc: 'Instant floor-length vs lap-length tablecloth sizing for 60" rounds, 72" rounds, 6-ft and 8-ft banquet tables on HostMath.' },
  { slug: 'table-runner-length-calculator', title: 'Table Runner Length & Centerpiece Spacing Sizing Cheat Sheet', desc: 'Calculate ideal 6"–12" runner overhang and centerpiece spacing for 5-ft to 8-ft US dining tables on HostMath.' }
];
const partyDays = Math.floor((Date.parse(todayStr + 'T00:00:00Z') - Date.parse(PARTY_DRIP_START + 'T00:00:00Z')) / msPerDay) + 1;
const partyReleasedCount = todayStr >= PARTY_DRIP_START ? Math.min(partyPinCatalog.length, Math.max(0, partyDays) * PARTY_PINS_PER_DAY) : 0;
const partyEntries = partyPinCatalog.slice(0, partyReleasedCount).map((item, idx) => {
  const dayOffset = Math.floor(idx / PARTY_PINS_PER_DAY);
  const slotHour = [9, 14, 20][idx % PARTY_PINS_PER_DAY];
  const pubTs = Date.parse(PARTY_DRIP_START + 'T00:00:00Z') + dayOffset * msPerDay + slotHour * 3600000;
  return {
    category: 'party',
    title: item.title,
    link: `https://party.neatnook.cv/${item.slug}/`,
    guid: `https://party.neatnook.cv/${item.slug}/#pin-1`,
    pubDate: new Date(pubTs).toUTCString(),
    sortTs: pubTs,
    description: item.desc,
    imgUrl: `https://party.neatnook.cv/pins/${item.slug}.png`
  };
});
fs.writeFileSync(path.join(distDir, 'rss-party.xml'), buildRssXml(partyEntries, 'Small-Space Hosting & Party Portion Charts'), 'utf8');

console.log(
  `Built ${posts.length} editorial posts, ${allRssEntries.length} RSS entries (drip=${releasedDrip.length}/${dripQueue.length} as of ${todayStr}), and ${staticPages.length} static pages into ${distDir}`
);
