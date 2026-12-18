/**
 * NeatNook Interactive Renter Fit Calculators (/tools/)
 * Zero-dependency client-side calculators inspired by HostMath,
 * generating exact US clearance specs + dynamic Amazon search links + GA4 events.
 */
export function renderToolsPage({ config, esc, withBase, layout }) {
  const tag = encodeURIComponent(config.amazonTag || 'YOUR_AMAZON_TAG-20');
  const baseUrlClean = config.baseUrl.replace(/\/$/, '');

  const jsonLd = JSON.stringify({
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'WebApplication',
        name: 'NeatNook Small-Apartment Fit & No-Drill Storage Calculators',
        url: `${baseUrlClean}/tools/`,
        applicationCategory: 'UtilitiesApplication',
        operatingSystem: 'Any',
        offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
        description:
          '3 free interactive US renter storage calculators: Under-Sink Pipe & L-Rack Fit Finder, Narrow Hallway Flip-Shoe Cabinet Depth Calculator, and No-Drill Wall Weight & Surface Matcher.'
      },
      {
        '@type': 'FAQPage',
        mainEntity: [
          {
            '@type': 'Question',
            name: 'How much clearance should I subtract for under-sink cabinet hinges?',
            acceptedAnswer: {
              '@type': 'Answer',
              text: 'Subtract at least 0.5 inches from your measured left/right floor width beside the P-trap so pull-out sliding drawers clear cabinet door hinges smoothly.'
            }
          },
          {
            '@type': 'Question',
            name: 'How wide must a clear apartment hallway walkway stay?',
            acceptedAnswer: {
              '@type': 'Answer',
              text: 'Keep at least 32 to 36 inches of unobstructed walking width. Subtract 32 inches (plus baseboard depth) from your total hallway width to find your maximum shoe cabinet depth.'
            }
          }
        ]
      }
    ]
  });

  const body = `<section class="wrap">
    <div class="post-header" style="max-width:760px;">
      <div class="kicker">Interactive Renter Tools &middot; 100% Free &middot; Instant US Math</div>
      <h1>Small-Apartment Fit &amp; No-Drill Storage Calculators</h1>
      <p class="lead-intro" style="margin-bottom:14px;">Stop returning organizers that bump into P-trap pipes, block narrow apartment hallways, or fall off painted drywall at 2 AM. Enter your exact inches below to get the safe size &amp; matching no-drill setup.</p>
      <div class="tool-jump-bar">
        <a href="#under-sink-fit">01. Under-Sink Pipe Fit</a>
        <a href="#hallway-shoe-fit">02. Narrow Hallway Shoe Cabinet</a>
        <a href="#no-drill-wall-matcher">03. No-Drill Wall Weight Matcher</a>
      </div>
    </div>

    <!-- TOOL 1: UNDER-SINK PIPE FIT FINDER -->
    <section class="nn-tool-card" id="under-sink-fit">
      <div class="nn-tool-head">
        <span class="kicker">Calculator 01 &middot; Kitchen &amp; Bath</span>
        <h2>Under-Sink Pipe &amp; L-Rack Fit Finder</h2>
        <p>Measure the clear floor width beside your center PVC P-trap and depth in front of back shutoff valves.</p>
      </div>
      <div class="nn-tool-grid">
        <div class="nn-tool-inputs">
          <label class="nn-field">
            <span>Clear Floor Width Beside Pipe (in)</span>
            <input type="number" id="us-side" value="11.5" min="4" max="24" step="0.5">
            <div class="nn-chips" data-target="us-side">
              <button type="button" data-val="7">7"</button>
              <button type="button" data-val="10">10"</button>
              <button type="button" data-val="11.5" class="active">11.5"</button>
              <button type="button" data-val="14">14"</button>
            </div>
          </label>
          <label class="nn-field">
            <span>Usable Depth Before Back Valves (in)</span>
            <input type="number" id="us-depth" value="16" min="10" max="24" step="0.5">
            <div class="nn-chips" data-target="us-depth">
              <button type="button" data-val="14">14"</button>
              <button type="button" data-val="16" class="active">16"</button>
              <button type="button" data-val="18">18"</button>
            </div>
          </label>
          <label class="nn-field">
            <span>Garbage Disposal Under Sink?</span>
            <select id="us-disposal">
              <option value="no">No — Center P-trap only</option>
              <option value="yes">Yes — Bulky disposal on one side</option>
            </select>
          </label>
        </div>
        <div class="nn-tool-output">
          <div class="nn-kpi-row">
            <div class="nn-kpi"><span>Max Rack Width</span><strong id="us-out-w">11.0"</strong><small>Includes 0.5" hinge buffer</small></div>
            <div class="nn-kpi"><span>Max Rack Depth</span><strong id="us-out-d">15.5"</strong><small>Clears shutoff valves</small></div>
          </div>
          <div class="nn-rec-box">
            <strong id="us-out-title">Best Match: 2-Tier Narrow-Top L-Shaped Sliding Rack</strong>
            <p id="us-out-note">Fits cleanly beside a center P-trap while letting tall 32-oz spray bottles stand upright in the bottom pull-out drawer.</p>
          </div>
          <div class="cta-row">
            <a class="cta-link" id="us-out-cta" href="https://www.amazon.com/s?k=L+shaped+2+tier+pull+out+under+sink+organizer&amp;tag=${tag}" target="_blank" rel="nofollow sponsored noopener">Check Matching Size on Amazon &#8599;</a>
            <a class="hero-sub-link" href="${esc(withBase('/posts/l-shaped-under-sink-organizer-pipe-guide/'))}">Read Full Pipe Guide &rarr;</a>
          </div>
        </div>
      </div>
    </section>

    <!-- TOOL 2: NARROW HALLWAY SHOE CABINET CALCULATOR -->
    <section class="nn-tool-card" id="hallway-shoe-fit">
      <div class="nn-tool-head">
        <span class="kicker">Calculator 02 &middot; Small Entryway</span>
        <h2>Narrow Hallway Shoe Cabinet Depth Calculator</h2>
        <p>Protects a safe 32-inch US apartment walking path while accounting for baseboard trim thickness.</p>
      </div>
      <div class="nn-tool-grid">
        <div class="nn-tool-inputs">
          <label class="nn-field">
            <span>Total Hallway Width Wall-to-Wall (in)</span>
            <input type="number" id="hw-width" value="40" min="32" max="72" step="0.5">
            <div class="nn-chips" data-target="hw-width">
              <button type="button" data-val="36">36"</button>
              <button type="button" data-val="40" class="active">40"</button>
              <button type="button" data-val="44">44"</button>
              <button type="button" data-val="48">48"</button>
            </div>
          </label>
          <label class="nn-field">
            <span>Baseboard Trim Thickness (in)</span>
            <input type="number" id="hw-baseboard" value="0.6" min="0" max="1.5" step="0.1">
          </label>
          <label class="nn-field">
            <span>Daily Shoe Pairs by Door</span>
            <input type="number" id="hw-pairs" value="10" min="2" max="24" step="1">
          </label>
        </div>
        <div class="nn-tool-output">
          <div class="nn-kpi-row">
            <div class="nn-kpi"><span>Max Safe Depth</span><strong id="hw-out-d">7.4"</strong><small>Keeps 32" walkway clear</small></div>
            <div class="nn-kpi"><span>Recommended Tiers</span><strong id="hw-out-t">2 Flip Drawers</strong><small>Holds ~10–12 pairs</small></div>
          </div>
          <div class="nn-rec-box">
            <strong id="hw-out-title">Best Match: Ultra-Slim 6.7" Flip-Drawer Shoe Cabinet</strong>
            <p id="hw-out-note">Tilts shoes vertically so your hallway stays snag-free. Choose a model with a rear baseboard notch so it sits flush.</p>
          </div>
          <div class="cta-row">
            <a class="cta-link" id="hw-out-cta" href="https://www.amazon.com/s?k=ultra+slim+7+inch+flip+drawer+shoe+cabinet+narrow+entryway&amp;tag=${tag}" target="_blank" rel="nofollow sponsored noopener">Check Matching Size on Amazon &#8599;</a>
            <a class="hero-sub-link" href="${esc(withBase('/posts/narrow-hallway-shoe-storage-tiny-entryway/'))}">Read Full Entryway Guide &rarr;</a>
          </div>
        </div>
      </div>
    </section>

    <!-- TOOL 3: NO-DRILL WALL SURFACE & WEIGHT MATCHER -->
    <section class="nn-tool-card" id="no-drill-wall-matcher">
      <div class="nn-tool-head">
        <span class="kicker">Calculator 03 &middot; Deposit-Safe Mounting</span>
        <h2>No-Drill Wall Surface &amp; Weight Matcher</h2>
        <p>Match your exact wall surface and load weight so shelves never peel paint or crash down at 2 AM.</p>
      </div>
      <div class="nn-tool-grid">
        <div class="nn-tool-inputs">
          <label class="nn-field">
            <span>Wall / Mounting Surface</span>
            <select id="wl-surface">
              <option value="tile">Glossy Subway Tile / Shower Glass</option>
              <option value="drywall">Painted Rental Drywall / Plaster</option>
              <option value="steel">Steel Fridge Side / Metal Fire Door</option>
              <option value="textured">Matte / Textured / Bumpy Tile</option>
            </select>
          </label>
          <label class="nn-field">
            <span>Total Weight to Hold (lbs)</span>
            <input type="number" id="wl-weight" value="8" min="1" max="30" step="1">
            <div class="nn-chips" data-target="wl-weight">
              <button type="button" data-val="3">3 lb</button>
              <button type="button" data-val="8" class="active">8 lb</button>
              <button type="button" data-val="15">15 lb</button>
              <button type="button" data-val="20">20 lb</button>
            </div>
          </label>
          <label class="nn-field">
            <span>Moisture Level</span>
            <select id="wl-wet">
              <option value="wet">Steamy Shower / Bathroom</option>
              <option value="dry">Dry Room / Kitchen / Entryway</option>
            </select>
          </label>
        </div>
        <div class="nn-tool-output">
          <div class="nn-kpi-row">
            <div class="nn-kpi"><span>Safe Mount Type</span><strong id="wl-out-mount">Clear Acrylic Pad</strong><small id="wl-out-cure">Degrease + cure 24h</small></div>
            <div class="nn-kpi"><span>Safe Load Limit</span><strong id="wl-out-cap">Up to 20 lbs</strong><small>Zero drill holes</small></div>
          </div>
          <div class="nn-rec-box">
            <strong id="wl-out-title">Best Match: Rustproof Adhesive Wire Shower Caddy</strong>
            <p id="wl-out-note">Center clear locking pads strictly inside smooth tile faces (never bridge grout lines) and wait 24 hours before loading pump bottles.</p>
          </div>
          <div class="cta-row">
            <a class="cta-link" id="wl-out-cta" href="https://www.amazon.com/s?k=heavy+duty+adhesive+shower+caddy+rustproof+no+drill&amp;tag=${tag}" target="_blank" rel="nofollow sponsored noopener">Check Matching Mount on Amazon &#8599;</a>
            <a class="hero-sub-link" href="${esc(withBase('/posts/heavy-duty-no-drill-wall-organizers-under-25/'))}">Read Full Wall Guide &rarr;</a>
          </div>
        </div>
      </div>
    </section>

    <aside class="kit-callout" style="margin-top:32px;">
      <div class="kit-kicker">Hosting a Dinner or Holiday Party? &middot; Sister Tool</div>
      <h3>Need Exact Party Food, Drink &amp; Tablecloth Math?</h3>
      <p>Use our free sister suite <strong>HostMath</strong> (32 interactive US catering &amp; party calculators calibrated to USDA yields and 30-inch banquet tables) so you never overbuy groceries for a small apartment fridge.</p>
      <div class="kit-actions">
        <a class="cta-link" href="https://party.neatnook.cv/" target="_blank" rel="noopener">Open HostMath Party Calculators &#8599;</a>
        ${config.gumroadFreebieUrl ? `<a class="cta-link-outline" href="${esc(config.gumroadFreebieUrl)}" target="_blank" rel="noopener">Download Free Measuring Card ($0) &#8599;</a>` : ''}
      </div>
    </aside>
  </section>

  <script>
  (function(){
    var TAG = ${JSON.stringify(config.amazonTag || 'YOUR_AMAZON_TAG-20')};
    function amz(q){ return 'https://www.amazon.com/s?k=' + encodeURIComponent(q) + '&tag=' + encodeURIComponent(TAG); }
    function track(tool){ if(typeof gtag==='function'){ gtag('event','tool_calculate',{tool_name:tool}); } }

    document.querySelectorAll('.nn-chips').forEach(function(bar){
      var target = document.getElementById(bar.dataset.target);
      bar.querySelectorAll('button').forEach(function(btn){
        btn.addEventListener('click', function(){
          target.value = btn.dataset.val;
          bar.querySelectorAll('button').forEach(function(b){ b.classList.remove('active'); });
          btn.classList.add('active');
          target.dispatchEvent(new Event('input'));
        });
      });
    });

    function calcSink(){
      var side = Math.max(4, Number(document.getElementById('us-side').value) || 11.5);
      var depth = Math.max(10, Number(document.getElementById('us-depth').value) || 16);
      var disp = document.getElementById('us-disposal').value === 'yes';
      var maxW = Math.max(4, +(side - 0.5).toFixed(1));
      var maxD = Math.max(10, +(depth - 0.5).toFixed(1));
      document.getElementById('us-out-w').textContent = maxW + '"';
      document.getElementById('us-out-d').textContent = maxD + '"';
      var title, note, q;
      if (maxW < 8) {
        title = 'Best Match: Slim 6-Inch Pull-Out Clear Acrylic Bin';
        note = 'Standard 2-tier L-racks need at least 10" floor width. A slim 6" handled acrylic caddy slides cleanly past tight pipes and hinges.';
        q = 'narrow 6 inch pull out clear bin under sink organizer';
      } else if (disp || maxW < 10.5) {
        title = 'Best Match: Height-Adjustable L-Shaped Rack (Narrow Top)';
        note = 'Place the narrow upper basket toward the disposal/P-trap so tall spray bottles fit below without hitting low plumbing.';
        q = 'height adjustable L shaped under sink organizer pull out';
      } else {
        title = 'Best Match: 2-Tier L-Shaped Sliding Metal Rack (' + Math.min(11.5, maxW) + '" W)';
        note = 'You have full clearance for a reversible 2-tier L-shaped sliding drawer (' + maxD + '" max depth) + silicone drip mat underneath.';
        q = 'L shaped 2 tier pull out under sink organizer sliding drawer';
      }
      document.getElementById('us-out-title').textContent = title;
      document.getElementById('us-out-note').textContent = note;
      document.getElementById('us-out-cta').href = amz(q);
    }

    function calcHall(){
      var w = Math.max(32, Number(document.getElementById('hw-width').value) || 40);
      var bb = Math.max(0, Number(document.getElementById('hw-baseboard').value) || 0.6);
      var pairs = Math.max(2, Number(document.getElementById('hw-pairs').value) || 10);
      var maxD = Math.max(0, +(w - 32 - bb).toFixed(1));
      document.getElementById('hw-out-d').textContent = maxD + '"';
      var tiers, title, note, q;
      if (maxD < 6.5) {
        tiers = 'Over-Door + Corner';
        title = 'Hallway Too Narrow for Floor Cabinets (<6.5" Safe Depth)';
        note = 'Preserve your 32" clear walkway by using a padded over-the-door rack + a 10" corner shoe tower tucked out of the walk lane.';
        q = 'narrow vertical corner shoe rack tower 10 inch small entryway';
      } else if (maxD <= 10.5) {
        tiers = pairs > 12 ? '3 Flip Drawers' : '2 Flip Drawers';
        title = 'Best Match: Ultra-Slim 6.7"–9.4" Flip-Drawer Shoe Cabinet';
        note = 'Tilting drawers conceal ' + pairs + ' pairs vertically while keeping a full 32"+ clear walkway. Look for a ' + bb + '" baseboard cutout.';
        q = 'ultra slim 7 inch flip drawer shoe cabinet narrow entryway';
      } else {
        tiers = 'Bench or Flip Cabinet';
        title = 'Best Match: Narrow Storage Bench or 2-Row Flip Cabinet';
        note = 'You have room for a 10"–12" slim shoe bench with seating, or a 6.7" flip cabinet for an extra-wide airy corridor.';
        q = 'narrow entryway shoe storage bench 11 inch deep';
      }
      document.getElementById('hw-out-t').textContent = tiers;
      document.getElementById('hw-out-title').textContent = title;
      document.getElementById('hw-out-note').textContent = note;
      document.getElementById('hw-out-cta').href = amz(q);
    }

    function calcWall(){
      var surf = document.getElementById('wl-surface').value;
      var wt = Math.max(1, Number(document.getElementById('wl-weight').value) || 8);
      var wet = document.getElementById('wl-wet').value === 'wet';
      var mount, cure, cap, title, note, q;
      if (surf === 'steel') {
        mount = 'Industrial Magnet'; cure = 'Instant · Zero glue'; cap = 'Up to 15 lbs';
        title = 'Best Match: Full-Back Magnetic Organizer Rack';
        note = 'Snaps straight onto steel fridge sides or metal apartment front doors with zero adhesive residue on move-out.';
        q = 'magnetic fridge spice rack paper towel holder heavy duty';
      } else if (surf === 'textured') {
        mount = 'Spring Tension Pole'; cure = 'Zero glue / suction'; cap = 'Up to 25 lbs';
        title = 'Best Match: Floor-to-Ceiling Tension Corner Pole';
        note = 'Skip both suction and acrylic pads on matte/bumpy tile — spring tension locks securely between tub ledge and ceiling.';
        q = 'tension pole shower caddy corner rustproof adjustable no drill';
      } else if (surf === 'drywall') {
        if (wt > 8) {
          mount = 'Over-Door / Tension'; cure = 'Drywall limit >8 lb'; cap = 'Up to 20 lbs';
          title = 'Warning: Too Heavy for Painted Drywall Strips (>8 lbs)';
          note = 'Never stick acrylic glue pads on painted drywall (they rip paint). For ' + wt + ' lbs, switch to a padded over-door rack or freestanding slim shelf.';
          q = 'over the door heavy duty organizer rack padded no drill';
        } else {
          mount = 'Stretch-Release Strips'; cure = 'Press 30s · Wait 1h'; cap = '5–8 lbs max';
          title = 'Best Match: Command Picture Ledge / Stretch-Release Strips';
          note = 'Pulls straight down cleanly when your lease ends without peeling apartment latex paint.';
          q = 'Command picture ledge floating wall shelf damage free';
        }
      } else {
        mount = wt > 18 ? 'Tension Pole' : 'Clear Acrylic Pad';
        cure = wt > 18 ? 'Heavy load >18 lb' : 'Alcohol wipe + 24h cure';
        cap = wt > 18 ? 'Up to 25 lbs' : '15–22 lbs';
        title = wt > 18 ? 'Best Match: Rustproof Tension Corner Shower Pole' : 'Best Match: Heavy-Duty Clear Adhesive Wire Caddy';
        note = wet ? 'Center acrylic pads cleanly inside smooth subway tile (avoid grout lines) and wait 24h before loading wet pump bottles.' : 'Bonds rock-solid to smooth tile or glass; remove cleanly on move-out with 60 seconds of hairdryer warmth.';
        q = wt > 18 ? 'tension pole shower caddy corner rustproof adjustable' : 'heavy duty adhesive shower caddy rustproof 2 pack no drill';
      }
      document.getElementById('wl-out-mount').textContent = mount;
      document.getElementById('wl-out-cure').textContent = cure;
      document.getElementById('wl-out-cap').textContent = cap;
      document.getElementById('wl-out-title').textContent = title;
      document.getElementById('wl-out-note').textContent = note;
      document.getElementById('wl-out-cta').href = amz(q);
    }

    ['us-side','us-depth','us-disposal'].forEach(function(id){ document.getElementById(id).addEventListener('input', function(){ calcSink(); track('under-sink-fit'); }); });
    ['hw-width','hw-baseboard','hw-pairs'].forEach(function(id){ document.getElementById(id).addEventListener('input', function(){ calcHall(); track('hallway-shoe-fit'); }); });
    ['wl-surface','wl-weight','wl-wet'].forEach(function(id){ document.getElementById(id).addEventListener('input', function(){ calcWall(); track('no-drill-wall-matcher'); }); });
    calcSink(); calcHall(); calcWall();
  })();
  </script>`;

  return layout({
    title: 'Free Small-Apartment Fit & No-Drill Storage Calculators',
    description:
      'Interactive US renter storage calculators for under-sink P-trap racks, narrow hallway flip shoe cabinets, and no-drill wall weight limits.',
    canonicalPath: '/tools/',
    body,
    jsonLd
  });
}
