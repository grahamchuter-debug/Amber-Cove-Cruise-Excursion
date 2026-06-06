"""Guide and home page content for Amber Cove Cruise Excursion."""
from amber_cove_config import (
    BEACHES_ALT, BEACHES_IMG, BEST_ALT, BEST_IMG, DAMAJAGUA_ALT, DAMAJAGUA_IMG,
    INTRO_ALT, INTRO_IMG, PLAYA_DORADA_ALT, PLAYA_DORADA_IMG,
    PORT_ARRIVAL_ALT, PORT_ARRIVAL_IMG, PORT_ALT, PORT_IMG,
    PUERTO_PLATA_ALT, PUERTO_PLATA_IMG, SIGHTSEEING_ALT, SIGHTSEEING_IMG,
    ZIPLINE_ALT, ZIPLINE_IMG,
)
from amber_cove_helpers import (
    card_grid, comparison_section, internal_links, snapshot_default,
)


def content_home() -> str:
    featured = card_grid([
        (DAMAJAGUA_IMG, DAMAJAGUA_ALT, "Damajagua Falls", "27 Charcos — jump, slide and swim through natural waterfall pools.", "damajagua-falls.html", "Damajagua"),
        (PUERTO_PLATA_IMG, PUERTO_PLATA_ALT, "Best of Puerto Plata", "Cable car, colonial streets and north-coast culture.", "explore-the-best-of-puerto-plata.html", "Puerto Plata"),
        (PLAYA_DORADA_IMG, PLAYA_DORADA_ALT, "Playa Dorada Beach", "Golden sand, turquoise water and beach loungers.", "playa-dorada-beach-day.html", "Beach Day"),
        (ZIPLINE_IMG, ZIPLINE_ALT, "Countryside Zip Lining", "8-course canopy track through Dominican hills.", "countryside-zip-lining.html", "Zip Line"),
    ])
    best_cards = card_grid([
        (DAMAJAGUA_IMG, DAMAJAGUA_ALT, "Damajagua Falls", "The Dominican Republic's most famous waterfall adventure.", "damajagua-falls.html", "Waterfalls"),
        (PUERTO_PLATA_IMG, PUERTO_PLATA_ALT, "Puerto Plata City Tour", "Fort San Felipe, Amber Museum and colonial streets.", "puerto-plata-city-tour.html", "City Tour"),
        (PLAYA_DORADA_IMG, PLAYA_DORADA_ALT, "Playa Dorada", "Relaxed golden-beach day 15 minutes from port.", "playa-dorada-beach-day.html", "Beach"),
        (ZIPLINE_IMG, ZIPLINE_ALT, "Zip &amp; Damajagua", "Canopy thrills plus 27 Charcos waterfall pools.", "quick-zip-and-waterfalls-of-damajagua.html", "Adventure"),
    ])
    snap = snapshot_default()
    return f"""<section class="pt-8 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-10">
    <div class="section-label mx-auto">Best Excursions</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-4">Best Amber Cove Cruise Excursions</h2>
    <p class="text-gray-600 text-sm max-w-2xl mx-auto">Ranked for cruise schedules — Damajagua waterfalls, Puerto Plata culture, golden beaches and zip-line adventures across the Dominican Republic north coast.</p>
  </div>
  {best_cards}
  <p class="text-center mt-8"><a href="best-amber-cove-shore-excursions.html" class="text-ocean-600 font-semibold text-sm">See full comparison →</a></p>
</div></section>
<section class="pt-4 pb-8 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <div class="inline-flex items-center gap-2 text-ocean-600 text-xs font-semibold tracking-widest uppercase mb-3"><div class="w-8 h-px bg-ocean-400"></div>Amber Cove Cruise Port</div>
    <h2 class="text-3xl sm:text-4xl font-display font-bold text-gray-900 mb-5">Why Cruise Passengers<br/><span class="text-ocean-600">Choose Amber Cove</span></h2>
    <p class="text-gray-600 leading-relaxed mb-5">Amber Cove pairs a modern cruise terminal with easy access to Puerto Plata's colonial culture, Damajagua's legendary waterfalls and golden Atlantic beaches — all within a typical <strong>6–10 hour</strong> port call. Dominican pesos (DOP) are official; <strong>USD</strong> is widely accepted at tourist businesses.</p>
    <a href="amber-cove-port-guide.html" class="btn-ocean inline-flex items-center gap-2 text-white font-semibold px-7 py-3.5 rounded-full text-sm shadow-lg">Port Guide</a>
  </div>
  <div class="info-image rounded-3xl aspect-[4/3] shadow-2xl overflow-hidden">
    <img src="{INTRO_IMG}" alt="{INTRO_ALT}" width="800" height="600" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-16 bg-amber-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="text-center mb-12"><h2 class="text-3xl font-display font-bold text-gray-900">Featured Excursions</h2>
  <p class="text-gray-600 text-sm mt-3 max-w-xl mx-auto">Most-booked shore excursions for Amber Cove cruise passengers.</p></div>
  {featured}
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-3xl font-display font-bold text-gray-900 text-center mb-10">Top Things To Do Near Amber Cove</h2>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Damajagua Falls</h3><p class="text-gray-600">27 Charcos — hike, jump and slide through natural limestone pools in the rainforest.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Puerto Plata City</h3><p class="text-gray-600">Fort San Felipe, Umbrella Street, Amber Museum and cable car to Mount Isabel de Torres.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Playa Dorada Beach</h3><p class="text-gray-600">Golden sand and calm turquoise water — Puerto Plata's top cruise beach day.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Zip Line Adventures</h3><p class="text-gray-600">Canopy courses through Dominican hills — at the port and in the countryside.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Squirrel Monkeys</h3><p class="text-gray-600">Interactive wildlife encounters with coffee and chocolate tastings in tropical gardens.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Port Village</h3><p class="text-gray-600">Pool, shops, zip line and waterfront lounging without leaving Amber Cove terminal.</p></div>
  </div>
</div></section>
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{DAMAJAGUA_IMG}" alt="{DAMAJAGUA_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
  <div>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Damajagua Waterfalls</h2>
    <p class="text-gray-600 leading-relaxed mb-4">The Waterfalls of Damajagua — 27 Charcos — are the Dominican Republic's most popular Amber Cove excursion. Cruise passengers hike rainforest trails, then jump, slide and swim through a chain of natural pools about <strong>22 miles / 45–60 minutes</strong> from the port near Imbert, Puerto Plata.</p>
    <p class="text-gray-600 leading-relaxed mb-5">Combine with a zip line on the <a href="quick-zip-and-waterfalls-of-damajagua.html" class="text-ocean-600 font-medium">Quick Zip and Damajagua</a> tour, or read our full <a href="damajagua-falls-guide.html" class="text-ocean-600 font-medium">Damajagua guide</a> for fitness and safety tips.</p>
    <a href="damajagua-falls.html" class="text-ocean-600 font-semibold text-sm">Damajagua Falls tour →</a>
  </div>
</div></div></section>
<section class="py-16 bg-sand-50"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Puerto Plata Highlights</h2>
    <p class="text-gray-600 leading-relaxed mb-4">Historic Puerto Plata sits just <strong>7–8 miles / 15–20 minutes</strong> west of Amber Cove. Colonial architecture, Fort San Felipe, the Amber Museum, Del Oro Chocolate Factory and the cable car to Mount Isabel de Torres make the city essential for first-time Dominican Republic visitors.</p>
    <p class="text-gray-600 leading-relaxed mb-5">The <a href="explore-the-best-of-puerto-plata.html" class="text-ocean-600 font-medium">Best of Puerto Plata</a> tour covers the highlights in one cruise-friendly itinerary. See our <a href="puerto-plata-from-amber-cove.html" class="text-ocean-600 font-medium">Puerto Plata guide</a> for distances and taxi tips.</p>
    <a href="puerto-plata-city-tour.html" class="text-ocean-600 font-semibold text-sm">City tour excursions →</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{PUERTO_PLATA_IMG}" alt="{PUERTO_PLATA_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-center">
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{BEACHES_IMG}" alt="{BEACHES_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
  <div>
    <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Best Beach Options Near Amber Cove</h2>
    <p class="text-gray-600 leading-relaxed mb-4">Playa Dorada and Golden Beach offer calm Atlantic swimming, golden sand and loungers within 15–25 minutes of Amber Cove. Beach day excursions include refreshments and cruise-timed returns — ideal for passengers who want sun without a strenuous adventure.</p>
    <p class="text-gray-600 leading-relaxed mb-5">Compare <a href="playa-dorada-beach-day.html" class="text-ocean-600 font-medium">Playa Dorada</a> and <a href="puerto-plata-highlights-and-golden-beach-escape.html" class="text-ocean-600 font-medium">Golden Beach Escape</a> in our <a href="best-beaches-near-amber-cove-cruise-port.html" class="text-ocean-600 font-medium">beach guide</a>.</p>
    <a href="playa-dorada-beach-day.html" class="text-ocean-600 font-semibold text-sm">Playa Dorada Beach Day →</a>
  </div>
</div></div></section>
{comparison_section()}
{home_faq_section()}
<section class="py-16 cta-gradient"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-white mb-4">Plan Your Amber Cove Port Day</h2>
  <p class="text-white/85 text-sm mb-6">Compare excursions, read the port guide and build your Dominican Republic itinerary before you dock at Amber Cove, Puerto Plata.</p>
  <div class="flex flex-col sm:flex-row gap-4 justify-center">
    <a href="best-amber-cove-shore-excursions.html" class="btn-primary inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Compare Excursions</a>
    <a href="amber-cove-port-guide.html" class="btn-outline inline-flex items-center justify-center text-white font-semibold px-8 py-4 rounded-full">Port Guide</a>
  </div>
</div></section>"""


def home_faq_section() -> str:
    return """<section class="py-16 bg-white"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-3xl font-display font-bold text-gray-900 text-center mb-8">Amber Cove Shore Excursions FAQ</h2>
  <div class="space-y-4">
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">How far is Puerto Plata from Amber Cove?</summary>
      <p class="mt-4 text-sm text-gray-500">Puerto Plata downtown is approximately 7–8 miles (12 km) west of Amber Cove — about 15–20 minutes by taxi or tour bus depending on traffic.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">How far is Damajagua Falls from Amber Cove?</summary>
      <p class="mt-4 text-sm text-gray-500">Damajagua Falls is roughly 22 miles (35 km) south of the port near Imbert — expect 45–60 minutes each way by tour bus on mountain roads.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">How long do cruise ships stay at Amber Cove?</summary>
      <p class="mt-4 text-sm text-gray-500">Most Amber Cove port calls are 6 to 10 hours. Damajagua and combo tours need at least 4–5 hours; beach days and city tours fit shorter calls comfortably.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">What currency is used at Amber Cove?</summary>
      <p class="mt-4 text-sm text-gray-500">Dominican pesos (DOP) are official. USD is widely accepted in the port village and tourist areas — carry small bills for taxis and tips.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">Can I explore Amber Cove without an excursion?</summary>
      <p class="mt-4 text-sm text-gray-500">Yes — Amber Cove has a pool, shops, waterfront areas and an on-site zip line. For Puerto Plata, Damajagua or beaches you need transport. See our <a href="can-you-explore-amber-cove-without-an-excursion.html" class="text-ocean-600">without excursion guide</a>.</p></details>
    <details class="faq-item rounded-2xl border border-pr-100 p-5"><summary class="font-semibold text-gray-900 cursor-pointer">Is Amber Cove safe for cruise passengers?</summary>
      <p class="mt-4 text-sm text-gray-500">Amber Cove is a purpose-built, gated cruise port. Organised excursions to Puerto Plata and Damajagua are heavily touristed. See our <a href="is-amber-cove-safe-for-cruise-passengers.html" class="text-ocean-600">safety guide</a> for practical tips.</p></details>
  </div>
</div></section>"""


def home_faq_data() -> list[tuple[str, str]]:
    return [
        ("How far is Puerto Plata from Amber Cove?", "Approximately 7–8 miles, 15–20 minutes by road."),
        ("How far is Damajagua Falls from Amber Cove?", "Roughly 22 miles, 45–60 minutes by tour bus."),
        ("How long do cruise ships stay at Amber Cove?", "Most port calls are 6 to 10 hours."),
        ("What currency is used at Amber Cove?", "Dominican pesos official; USD widely accepted."),
        ("Can I explore Amber Cove without an excursion?", "Yes at the port village; outside destinations need transport."),
        ("Is Amber Cove safe for cruise passengers?", "Purpose-built gated port; organised tours are standard for off-site visits."),
    ]


def content_best_excursions() -> str:
    snap = snapshot_default(best_for="Comparing all excursion types", popular="See comparison table below")
    rankings = """<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Excursions by Traveler Type</h2>
  <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-sand-50 rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Families</h3><p class="text-gray-600 mb-3">Tropical Forest Trek, squirrel monkey encounters and Playa Dorada beach days suit mixed ages.</p><a href="tropical-forest-nature-trek.html" class="text-ocean-600 font-semibold">Nature Trek →</a></div>
    <div class="bg-sand-50 rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Couples</h3><p class="text-gray-600 mb-3">Golden Beach Escape, zip + horseback combos and Best of Puerto Plata city tours.</p><a href="puerto-plata-highlights-and-golden-beach-escape.html" class="text-ocean-600 font-semibold">Beach Escape →</a></div>
    <div class="bg-sand-50 rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">First Timers</h3><p class="text-gray-600 mb-3">Best of Puerto Plata and city tours cover colonial culture and cable car views.</p><a href="explore-the-best-of-puerto-plata.html" class="text-ocean-600 font-semibold">Best of Puerto Plata →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Adventure</h3><p class="text-gray-600 mb-3">Damajagua Falls, Quick Zip combo and countryside zip lining.</p><a href="damajagua-falls.html" class="text-ocean-600 font-semibold">Damajagua →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Beach Lovers</h3><p class="text-gray-600 mb-3">Playa Dorada and Golden Beach Escape for calm Atlantic swimming.</p><a href="playa-dorada-beach-day.html" class="text-ocean-600 font-semibold">Playa Dorada →</a></div>
    <div class="bg-ocean-50 rounded-3xl p-6 border border-ocean-100"><h3 class="font-display font-bold text-lg mb-2">Short Port Calls</h3><p class="text-gray-600 mb-3">Port village, monkey encounter (3 hrs) or countryside zip (3 hrs).</p><a href="can-you-explore-amber-cove-without-an-excursion.html" class="text-ocean-600 font-semibold">Without Excursion →</a></div>
  </div>
</div></section>"""
    cards = card_grid([
        (DAMAJAGUA_IMG, DAMAJAGUA_ALT, "Damajagua Falls", "27 Charcos waterfall pools — the signature Amber Cove adventure.", "damajagua-falls.html", "Waterfalls"),
        (PUERTO_PLATA_IMG, PUERTO_PLATA_ALT, "Best of Puerto Plata", "Cable car, colonial streets and north-coast culture.", "explore-the-best-of-puerto-plata.html", "City Tour"),
        (PLAYA_DORADA_IMG, PLAYA_DORADA_ALT, "Playa Dorada", "Golden beach day with loungers and turquoise water.", "playa-dorada-beach-day.html", "Beach"),
        (ZIPLINE_IMG, ZIPLINE_ALT, "Countryside Zip", "8-course canopy track through Dominican hills.", "countryside-zip-lining.html", "Zip Line"),
    ])
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <h2 class="text-3xl font-display font-bold text-gray-900 mb-4">Best Amber Cove Shore Excursions</h2>
  <p class="text-gray-600 leading-relaxed text-sm">Operators meet at the <strong>Amber Cove cruise terminal</strong> in Maimón, Puerto Plata and plan returns with buffer before all aboard on your Dominican Republic cruise.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
{comparison_section()}
{rankings}
<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Excursion Guides</h2>
  {cards}
  <div class="mt-12 max-w-3xl mx-auto">{internal_links()}</div>
</div></section>"""


def content_port_guide() -> str:
    snap = snapshot_default(activity_level="Low at terminal; moderate on tours", popular="Taxis, tour pickups, port village")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <p class="text-gray-600 leading-relaxed text-sm">Ships dock at <strong>Amber Cove</strong> in Maimón, Puerto Plata Province — a purpose-built Dominican Republic cruise port with waterfalls, colonial city tours and golden beaches on a typical <strong>6–10 hour</strong> call.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Amber Cove Cruise Port Location</h2>
  <div class="info-image rounded-3xl aspect-[21/9] shadow-xl overflow-hidden mb-8 max-w-5xl mx-auto">
    <img src="{PORT_ARRIVAL_IMG}" alt="{PORT_ARRIVAL_ALT}" width="1200" height="514" loading="lazy" decoding="async" />
  </div>
  <div class="grid lg:grid-cols-3 gap-6 text-sm">
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Where Is Amber Cove?</h3><p class="text-gray-600">Bay of Maimón, west of Puerto Plata city on the Dominican Republic north coast. Opened 2015 as a Carnival Corporation port with modern terminal facilities.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Port Village</h3><p class="text-gray-600">Free-entry area with pool, shops, restaurants, waterfront lounging and an on-site zip line — no excursion needed to enjoy the terminal.</p></div>
    <div class="bg-white rounded-3xl p-6 border border-pr-100"><h3 class="font-display font-bold text-lg mb-2">Transportation Plaza</h3><p class="text-gray-600">Taxi stands and tour operator pickups inside the gated port. Agree fares before departing for Puerto Plata or beaches.</p></div>
  </div>
</div></section>
<section class="py-12 bg-white"><div class="max-w-7xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Practical Port Day Info</h2>
  <div class="grid sm:grid-cols-3 gap-6 text-sm">
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Distance to Puerto Plata</strong><p class="mt-2 text-gray-600">~7–8 miles / <strong>15–20 min</strong> west to downtown Puerto Plata by road.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Distance to Damajagua</strong><p class="mt-2 text-gray-600">~22 miles / <strong>45–60 min</strong> south to 27 Charcos near Imbert.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Currency</strong><p class="mt-2 text-gray-600">Dominican pesos (DOP) official. <strong>USD</strong> accepted — carry small bills for taxis and tips.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Taxis</strong><p class="mt-2 text-gray-600">Official taxis at the transportation plaza — negotiate fare before departing. Organised tours include port pickup.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Return Timing</strong><p class="mt-2 text-gray-600">Allow <strong>60–90 minutes</strong> before all aboard. Shore excursions build buffer; independent guests track ship time carefully.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Weather</strong><p class="mt-2 text-gray-600">Tropical year-round, 75–85°F typical. Rainy season May–November; morning tours avoid afternoon showers.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Safety</strong><p class="mt-2 text-gray-600">Gated port is secure. See our <a href="is-amber-cove-safe-for-cruise-passengers.html" class="text-ocean-600 font-medium">safety guide</a>.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-6"><strong class="text-gray-900">Playa Dorada</strong><p class="mt-2 text-gray-600">~5 miles / <strong>15 min</strong> east along the coast — top beach day destination.</p></div>
    <div class="bg-sand-50 rounded-2xl p-6"><strong class="text-gray-900">Few Hours Only?</strong><p class="mt-2 text-gray-600">Stay in port village or book a 3-hour monkey encounter or zip line tour.</p></div>
  </div>
  <p class="text-center mt-8"><a href="one-day-in-amber-cove-from-a-cruise-ship.html" class="text-ocean-600 font-semibold text-sm">One-day itinerary →</a> · <a href="best-amber-cove-shore-excursions.html" class="text-ocean-600 font-semibold text-sm">Compare excursions →</a></p>
  <div class="mt-10 max-w-3xl mx-auto">{internal_links()}</div>
</div></section>"""


def content_one_day() -> str:
    snap = snapshot_default(best_for="Morning Damajagua or city tour + afternoon beach")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4 text-center">
  <p class="text-gray-600 text-sm">Sample timeline for a <strong>6–10 hour</strong> Amber Cove call. Adjust for your ship's actual gangway and all-aboard times.</p>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="py-12 bg-sand-50"><div class="max-w-3xl mx-auto px-4">
  <h2 class="text-2xl font-display font-bold text-center mb-8">Classic Amber Cove Port Day</h2>
  <ol class="space-y-4 text-sm">
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">08:00</span><div><strong>Depart pier</strong><p class="text-gray-600 mt-1">Meet Damajagua or Puerto Plata city tour — morning departures avoid afternoon heat and rain.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">09:30</span><div><strong>Main activity</strong><p class="text-gray-600 mt-1">Waterfall adventure at 27 Charcos, or Fort San Felipe and colonial Puerto Plata streets.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">12:30</span><div><strong>Lunch</strong><p class="text-gray-600 mt-1">Included on most tours, or stop at a Puerto Plata restaurant between activities.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">14:00</span><div><strong>Beach or port village</strong><p class="text-gray-600 mt-1">Playa Dorada loungers if time allows, or relax at Amber Cove pool and shops.</p></div></li>
    <li class="flex gap-4 bg-white rounded-2xl p-5 border border-pr-100"><span class="font-bold text-ocean-600 shrink-0">16:30</span><div><strong>Return toward ship</strong><p class="text-gray-600 mt-1">Tour transfer or taxi to terminal — allow margin before all aboard.</p></div></li>
  </ol>
  <div class="mt-8 bg-white rounded-2xl p-6 border border-pr-100">
    <h3 class="font-display font-bold text-lg mb-3">Suggested Excursions</h3>
    <ul class="space-y-2 text-sm text-gray-600">
      <li><a href="damajagua-falls.html" class="text-ocean-600 font-medium">Damajagua Falls</a> — best single adventure excursion</li>
      <li><a href="explore-the-best-of-puerto-plata.html" class="text-ocean-600 font-medium">Best of Puerto Plata</a> — culture for first-timers</li>
      <li><a href="playa-dorada-beach-day.html" class="text-ocean-600 font-medium">Playa Dorada Beach Day</a> — relaxed sun and swim</li>
    </ul>
  </div>
  <div class="mt-10">{internal_links()}</div>
</div></section>"""


def content_damajagua_guide() -> str:
    snap = snapshot_default(best_for="Planning a Damajagua waterfall excursion", popular="27 Charcos, jump and slide tours")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <p class="text-gray-600 leading-relaxed mb-6">Damajagua Falls — 27 Charcos de Damajagua — is a protected natural monument south of Puerto Plata where the Damajagua River has carved 27 limestone pools connected by waterfalls, natural slides and cliff jumps. It is the most popular Amber Cove shore excursion and requires guided tours with helmets and life vests.</p>
    <ul class="space-y-3 mb-6 text-sm text-gray-600">
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Distance from port:</strong> ~22 miles / 45–60 min by bus</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Duration:</strong> 4 hours typical on organised tours</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Activity level:</strong> Difficult — hiking, jumping, swimming required</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Age/health:</strong> Not suitable for mobility issues or weak swimmers</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>What to bring:</strong> Water shoes, towel, secure strap for glasses; leave valuables at port</li>
    </ul>
    <a href="damajagua-falls.html" class="btn-ocean inline-flex items-center text-white font-semibold px-6 py-3 rounded-full text-sm">Damajagua Tour</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{DAMAJAGUA_IMG}" alt="{DAMAJAGUA_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links([("quick-zip-and-waterfalls-of-damajagua.html", "Zip + Damajagua")])}</div></section>"""


def content_puerto_plata_guide() -> str:
    snap = snapshot_default(best_for="Puerto Plata sightseeing from Amber Cove", popular="City tour, cable car, fort")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <p class="text-gray-600 leading-relaxed mb-6">Puerto Plata is the Dominican Republic's north-coast cultural capital — colonial streets, Fort San Felipe, the Amber Museum, Umbrella Street and the cable car to Mount Isabel de Torres. Just 15–20 minutes from Amber Cove, it is essential for cruise passengers who want history over extreme adventure.</p>
    <ul class="space-y-3 mb-6 text-sm text-gray-600">
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Distance:</strong> 7–8 miles / 15–20 min from Amber Cove</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Top sights:</strong> Fort San Felipe, Amber Museum, Del Oro Chocolate, cable car</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Taxi fare:</strong> Negotiate round-trip to downtown — $25–40 USD typical</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Best tours:</strong> City Tour, Best of Puerto Plata, Historic Town &amp; Countryside</li>
    </ul>
    <a href="puerto-plata-city-tour.html" class="btn-ocean inline-flex items-center text-white font-semibold px-6 py-3 rounded-full text-sm">City Tour</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{PUERTO_PLATA_IMG}" alt="{PUERTO_PLATA_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links([("explore-the-best-of-puerto-plata.html", "Best of Puerto Plata")])}</div></section>"""


def content_beaches_guide() -> str:
    snap = snapshot_default(best_for="Choosing a beach near Amber Cove", popular="Playa Dorada, Golden Beach")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"><div class="grid lg:grid-cols-2 gap-12 items-start">
  <div>
    <p class="text-gray-600 leading-relaxed mb-6">Amber Cove cruise passengers reach golden Atlantic beaches within 15–25 minutes. Playa Dorada is the classic resort beach with loungers and calm water; Golden Beach offers a recently regenerated stretch with clean facilities. Both suit relaxed port days without strenuous hiking.</p>
    <ul class="space-y-3 mb-6 text-sm text-gray-600">
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Playa Dorada</strong> — ~5 miles / 15 min east. <a href="playa-dorada-beach-day.html" class="text-ocean-600">Tour →</a></li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Golden Beach</strong> — paired with city tour on Golden Beach Escape.</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Port pool</strong> — free alternative inside Amber Cove terminal.</li>
      <li class="flex gap-2"><span class="text-ocean-500">✓</span><strong>Return timing:</strong> Beach tours include 60–90 min ship buffer.</li>
    </ul>
    <a href="playa-dorada-beach-day.html" class="text-ocean-600 font-semibold text-sm">Playa Dorada excursions →</a>
  </div>
  <div class="card-media rounded-3xl overflow-hidden aspect-[4/3] shadow-lg">
    <img src="{BEACHES_IMG}" alt="{BEACHES_ALT}" width="600" height="450" loading="lazy" decoding="async" />
  </div>
</div></div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links([("puerto-plata-highlights-and-golden-beach-escape.html", "Golden Beach")])}</div></section>"""


def content_safety() -> str:
    snap = snapshot_default(best_for="Understanding Amber Cove safety", activity_level="N/A")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed text-sm mb-6">Amber Cove is a purpose-built, gated cruise port in Puerto Plata Province. Cruise passengers generally report safe experiences when using organised excursions, official port taxis and staying in tourist areas around Puerto Plata and Damajagua.</p>
  <div class="space-y-4 text-sm">
    <div class="bg-sand-50 rounded-2xl p-5 border border-pr-100"><h3 class="font-display font-bold mb-2">Port &amp; Terminal</h3><p class="text-gray-600">Amber Cove is a secure, enclosed facility with controlled entry. Port village, pool and shops are patrolled and designed for cruise guests.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-5 border border-ocean-100"><h3 class="font-display font-bold mb-2">Excursions</h3><p class="text-gray-600">Book through reputable operators with return-to-ship guarantees. Damajagua requires guides, helmets and life vests — never attempt independently.</p></div>
    <div class="bg-sand-50 rounded-2xl p-5 border border-pr-100"><h3 class="font-display font-bold mb-2">Taxis &amp; Transport</h3><p class="text-gray-600">Use the official transportation plaza inside Amber Cove. Agree fares before departing; avoid unlicensed offers outside the gate.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-5 border border-ocean-100"><h3 class="font-display font-bold mb-2">Health &amp; Water</h3><p class="text-gray-600">Drink bottled water if sensitive. Water shoes essential at Damajagua. Travel insurance recommended for adventure tours.</p></div>
  </div>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links()}</div></section>"""


def content_without_excursion() -> str:
    snap = snapshot_default(best_for="Self-guided port village and short visits", activity_level="Low")
    return f"""<section class="pt-8 pb-4 bg-white"><div class="max-w-3xl mx-auto px-4">
  <p class="text-gray-600 leading-relaxed text-sm mb-6">Yes — you can enjoy Amber Cove without a booked shore excursion. The port village offers a large pool, shops, restaurants, waterfront lounging and a paid on-site zip line. For Puerto Plata, Damajagua or beaches you need a taxi or organised tour.</p>
  <div class="space-y-4 text-sm">
    <div class="bg-sand-50 rounded-2xl p-5 border border-pr-100"><h3 class="font-display font-bold mb-2">Few Hours Only</h3><p class="text-gray-600">Stay in the port village — pool, shopping and dining without leaving the terminal. Ideal for short calls or mobility concerns.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-5 border border-ocean-100"><h3 class="font-display font-bold mb-2">Taxi to Puerto Plata</h3><p class="text-gray-600">Negotiate round-trip from the transportation plaza — 15–20 min to downtown. Confirm return pickup before all aboard.</p></div>
    <div class="bg-sand-50 rounded-2xl p-5 border border-pr-100"><h3 class="font-display font-bold mb-2">When Book a Tour</h3><p class="text-gray-600">Damajagua, zip-line combos and countryside attractions need organised transport, guides and safety equipment.</p></div>
    <div class="bg-ocean-50 rounded-2xl p-5 border border-ocean-100"><h3 class="font-display font-bold mb-2">Short Excursions</h3><p class="text-gray-600">3-hour squirrel monkey or countryside zip tours fit tighter schedules. <a href="countryside-zip-lining.html" class="text-ocean-600">Zip lining →</a></p></div>
  </div>
</div></section>
<section class="pb-8 bg-white"><div class="max-w-7xl mx-auto px-4">{snap}</div></section>
<section class="pb-16 bg-white"><div class="max-w-3xl mx-auto px-4">{internal_links()}</div></section>"""


def all_guide_content() -> dict[str, str]:
    return {
        "home.html": content_home(),
        "best-amber-cove-shore-excursions.html": content_best_excursions(),
        "amber-cove-port-guide.html": content_port_guide(),
        "one-day-in-amber-cove-from-a-cruise-ship.html": content_one_day(),
        "damajagua-falls-guide.html": content_damajagua_guide(),
        "puerto-plata-from-amber-cove.html": content_puerto_plata_guide(),
        "best-beaches-near-amber-cove-cruise-port.html": content_beaches_guide(),
        "is-amber-cove-safe-for-cruise-passengers.html": content_safety(),
        "can-you-explore-amber-cove-without-an-excursion.html": content_without_excursion(),
    }
