#!/usr/bin/env python3
"""Generate Amber Cove Cruise Excursion static site files."""
from pathlib import Path

from amber_cove_config import (
    ACCENT,
    ALL_IMAGES,
    BEST_ALT,
    BEST_IMG,
    BEACHES_ALT,
    BEACHES_IMG,
    DAMAJAGUA_ALT,
    DAMAJAGUA_IMG,
    DAMAJAGUA_ZIP_ALT,
    DAMAJAGUA_ZIP_IMG,
    DATE,
    DOMAIN,
    GOLDEN_BEACH_ALT,
    GOLDEN_BEACH_IMG,
    HERO_GRADIENT,
    HOME_HERO,
    HOME_HERO_ALT,
    HORSEBACK_ALT,
    HORSEBACK_IMG,
    MONKEY_ALT,
    MONKEY_HORSE_ALT,
    MONKEY_HORSE_IMG,
    MONKEY_IMG,
    MONKEY_ZIP_ALT,
    MONKEY_ZIP_IMG,
    NATURE_TREK_ALT,
    NATURE_TREK_IMG,
    ONE_DAY_ALT,
    ONE_DAY_IMG,
    PLACEHOLDER_PNG,
    PLAYA_DORADA_ALT,
    PLAYA_DORADA_IMG,
    PORT_ALT,
    PORT_IMG,
    PUERTO_PLATA_ALT,
    PUERTO_PLATA_CITY_ALT,
    PUERTO_PLATA_CITY_IMG,
    PUERTO_PLATA_HISTORIC_ALT,
    PUERTO_PLATA_HISTORIC_IMG,
    PUERTO_PLATA_IMG,
    RIDING_ADVENTURE_ALT,
    RIDING_ADVENTURE_IMG,
    ROOT,
    SIGHTSEEING_ALT,
    SIGHTSEEING_IMG,
    SITE,
    SITEMAP_PAGES,
    ZIPLINE_ALT,
    ZIPLINE_IMG,
    ZIP_SIGHTSEEING_ALT,
    ZIP_SIGHTSEEING_IMG,
)
from amber_cove_guides import all_guide_content, home_faq_data
from amber_cove_helpers import hero_inner, hero_wave, home_schema, page_shell, tourist_trip_schema
from amber_cove_tours import all_tour_content


def write(path: str, content: str) -> None:
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print(f"  wrote {path}")


def hero_home() -> str:
    return f"""  <section class="site-hero">
    <div class="absolute inset-0 hero-bg" style="background-image: {HERO_GRADIENT}, url('{HOME_HERO}');" role="img" aria-label="{HOME_HERO_ALT}"></div>
    <div class="site-hero__inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="max-w-3xl">
        <div class="site-hero__eyebrow inline-flex items-center gap-2 bg-white/15 backdrop-blur-sm border border-white/30 rounded-full px-4 py-1.5 mb-3">
          <span class="w-2 h-2 rounded-full bg-pr-400 animate-pulse"></span>
          <span class="text-white/90 text-xs font-semibold tracking-widest uppercase">Amber Cove · Dominican Republic</span>
        </div>
        <h1 class="site-hero__title text-4xl sm:text-5xl lg:text-[3.25rem] font-display font-bold text-white leading-tight mb-3">
          Amber Cove Cruise<br/><span class="{ACCENT}">Excursions</span><br/>from the Port
        </h1>
        <p class="site-hero__lead text-base sm:text-lg text-white/85 font-light leading-relaxed mb-5 max-w-2xl">
          Damajagua waterfalls, Puerto Plata culture, golden beaches and zip-line adventures — the shore excursions cruise passengers book most from Amber Cove, Puerto Plata.
        </p>
        <div class="site-hero__actions flex flex-col sm:flex-row gap-3">
          <a href="best-amber-cove-shore-excursions.html" class="btn-primary inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm shadow-xl">Compare Excursions</a>
          <a href="damajagua-falls.html" class="btn-outline inline-flex items-center justify-center gap-2 text-white font-semibold px-7 py-3 rounded-full text-sm">Damajagua Falls</a>
        </div>
        <div class="site-hero__tags flex flex-wrap gap-2 mt-5 pt-4 border-t border-white/20">
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Damajagua Falls</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Puerto Plata</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Playa Dorada</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">Cruise Passengers</span>
          <span class="inline-flex items-center bg-white/10 border border-white/25 rounded-full px-3.5 py-1.5 text-xs font-semibold text-white">DOP &amp; USD</span>
        </div>
      </div>
    </div>
    {hero_wave()}
  </section>"""


HERO_DEFS = {
    "hero-home.html": hero_home(),
    "hero-excursions.html": hero_inner(
        "Amber Cove · Dominican Republic", f"Best Amber Cove<br/><span class=\"{ACCENT}\">Shore Excursions</span>",
        "Compare Damajagua waterfalls, Puerto Plata city tours, zip lines, beach days and wildlife encounters for your ship schedule.",
        BEST_IMG, BEST_ALT, breadcrumb="Best Excursions",
    ),
    "hero-port-guide.html": hero_inner(
        "Cruise Passenger Guide", f"Amber Cove<br/><span class=\"{ACCENT}\">Cruise Port Guide</span>",
        "Maimón terminal, Puerto Plata distances, taxis, currency, port village and how to plan shore time in the Dominican Republic.",
        PORT_IMG, PORT_ALT, breadcrumb="Port Guide",
        cta=("best-amber-cove-shore-excursions.html", "View Shore Excursions →"),
        tags=["🚢 Cruise Port", "🏖️ Beaches", "💵 DOP & USD", "💧 Damajagua"],
    ),
    "hero-one-day.html": hero_inner(
        "Port Day Timeline", f"One Day in<br/><span class=\"{ACCENT}\">Amber Cove</span>",
        "Hour-by-hour plan from gangway to departure — Damajagua, Puerto Plata or beach day with return-to-ship buffer.",
        ONE_DAY_IMG, ONE_DAY_ALT, breadcrumb="One Day in Amber Cove",
    ),
    "hero-beaches.html": hero_inner(
        "North-Coast Beaches", f"Best Beaches Near<br/><span class=\"{ACCENT}\">Amber Cove</span>",
        "Playa Dorada and Golden Beach — calm Atlantic swimming, golden sand and loungers for cruise passenger beach days.",
        BEACHES_IMG, BEACHES_ALT, breadcrumb="Best Beaches",
    ),
    "hero-safety.html": hero_inner(
        "Cruise Passenger Safety", f"Is Amber Cove<br/><span class=\"{ACCENT}\">Safe</span>?",
        "Practical safety advice for cruise guests — gated port zones, organised excursions, water activities and travel tips in Puerto Plata, Dominican Republic.",
        PORT_IMG, PORT_ALT, breadcrumb="Safety Guide",
    ),
    "hero-without-excursion.html": hero_inner(
        "Independent Exploring", f"Explore Amber Cove<br/><span class=\"{ACCENT}\">Without an Excursion</span>",
        "Port village pool, shops, zip line and tips for reaching Puerto Plata or beaches without a tour booking.",
        PORT_IMG, PORT_ALT, breadcrumb="Without Excursion",
    ),
    "hero-damajagua-guide.html": hero_inner(
        "27 Charcos", f"Damajagua Falls<br/><span class=\"{ACCENT}\">Guide</span>",
        "Jump, slide and swim through natural limestone pools — the Dominican Republic's signature Amber Cove waterfall adventure.",
        DAMAJAGUA_IMG, DAMAJAGUA_ALT, breadcrumb="Damajagua Guide",
    ),
    "hero-puerto-plata-guide.html": hero_inner(
        "Colonial City", f"Puerto Plata<br/><span class=\"{ACCENT}\">from Amber Cove</span>",
        "Fort San Felipe, cable car, Umbrella Street and north-coast culture — Puerto Plata essentials for cruise passengers.",
        PUERTO_PLATA_IMG, PUERTO_PLATA_ALT, breadcrumb="Puerto Plata Guide",
    ),
    "hero-damajagua-falls.html": hero_inner(
        "27 Charcos", f"Damajagua<br/><span class=\"{ACCENT}\">Falls Tour</span>",
        "Hike rainforest trails, then jump, slide and swim through natural limestone pools on Amber Cove's top waterfall excursion.",
        DAMAJAGUA_IMG, DAMAJAGUA_ALT, breadcrumb="Damajagua Falls",
    ),
    "hero-quick-zip-and-waterfalls-of-damajagua.html": hero_inner(
        "Zip + Waterfalls", f"Quick Zip &amp;<br/><span class=\"{ACCENT}\">Damajagua</span>",
        "Canopy zip line thrills followed by the famous 27 Charcos waterfall pools — two Dominican Republic highlights in one cruise-friendly tour.",
        DAMAJAGUA_ZIP_IMG, DAMAJAGUA_ZIP_ALT, breadcrumb="Zip + Damajagua",
    ),
    "hero-explore-the-best-of-puerto-plata.html": hero_inner(
        "Island Highlights", f"Best of<br/><span class=\"{ACCENT}\">Puerto Plata</span>",
        "Cable car to Mount Isabel de Torres, colonial streets and pirate-era history — the essential cultural Amber Cove shore excursion.",
        PUERTO_PLATA_IMG, PUERTO_PLATA_ALT, breadcrumb="Best of Puerto Plata",
    ),
    "hero-puerto-plata-city-tour.html": hero_inner(
        "Colonial Culture", f"Puerto Plata<br/><span class=\"{ACCENT}\">City Tour</span>",
        "Fort San Felipe, Amber Museum, Del Oro Chocolate Factory and colourful colonial streets 15 minutes from Amber Cove.",
        PUERTO_PLATA_CITY_IMG, PUERTO_PLATA_CITY_ALT, breadcrumb="City Tour",
    ),
    "hero-puerto-plata-historic-town-and-dominican-countryside-culture.html": hero_inner(
        "City &amp; Countryside", f"Historic Town &amp;<br/><span class=\"{ACCENT}\">Countryside</span>",
        "Puerto Plata's colonial centre and authentic Dominican rural communities on one cultural Amber Cove excursion.",
        PUERTO_PLATA_HISTORIC_IMG, PUERTO_PLATA_HISTORIC_ALT, breadcrumb="Historic &amp; Countryside",
    ),
    "hero-tropical-forest-nature-trek.html": hero_inner(
        "Rainforest Hike", f"Tropical Forest<br/><span class=\"{ACCENT}\">Nature Trek</span>",
        "Guided rainforest trail to a secluded waterfall pool — lush Dominican scenery without the extreme demands of Damajagua.",
        NATURE_TREK_IMG, NATURE_TREK_ALT, breadcrumb="Nature Trek",
    ),
    "hero-countryside-zip-lining.html": hero_inner(
        "Canopy Adventure", f"Countryside<br/><span class=\"{ACCENT}\">Zip Lining</span>",
        "8-course zip line track above rolling Dominican hills — maximum thrills in a compact 3-hour Amber Cove excursion.",
        ZIPLINE_IMG, ZIPLINE_ALT, breadcrumb="Zip Lining",
    ),
    "hero-zip-lines-and-horseback-ride.html": hero_inner(
        "Dual Adventure", f"Zip Lines &amp;<br/><span class=\"{ACCENT}\">Horseback Ride</span>",
        "Soar through tropical canopy, then ride gentle countryside trails with a traditional Dominican lunch included.",
        HORSEBACK_IMG, HORSEBACK_ALT, breadcrumb="Zip + Horseback",
    ),
    "hero-puerto-plata-highlights-and-golden-beach-escape.html": hero_inner(
        "Culture + Beach", f"Golden Beach<br/><span class=\"{ACCENT}\">Escape</span>",
        "Morning Puerto Plata sightseeing followed by an afternoon at a regenerated golden-sand beach with calm turquoise water.",
        GOLDEN_BEACH_IMG, GOLDEN_BEACH_ALT, breadcrumb="Golden Beach Escape",
    ),
    "hero-playa-dorada-beach-day.html": hero_inner(
        "Beach · Caribbean", f"Playa Dorada<br/><span class=\"{ACCENT}\">Beach Day</span>",
        "Golden sand, turquoise Atlantic water and beach loungers timed for your Amber Cove cruise schedule.",
        PLAYA_DORADA_IMG, PLAYA_DORADA_ALT, breadcrumb="Playa Dorada",
    ),
    "hero-amber-cove-sightseeing-and-countryside.html": hero_inner(
        "City &amp; Rural Life", f"Sightseeing &amp;<br/><span class=\"{ACCENT}\">Countryside</span>",
        "Puerto Plata landmarks, scenic countryside drives and authentic Dominican cuisine on an easy 5-hour Amber Cove tour.",
        SIGHTSEEING_IMG, SIGHTSEEING_ALT, breadcrumb="Sightseeing Tour",
    ),
    "hero-amber-cove-sightseeing-and-riding-adventure.html": hero_inner(
        "Culture + Riding", f"Sightseeing &amp;<br/><span class=\"{ACCENT}\">Riding Adventure</span>",
        "Explore Puerto Plata landmarks, taste Dominican cuisine and ride horses through the countryside from Amber Cove.",
        RIDING_ADVENTURE_IMG, RIDING_ADVENTURE_ALT, breadcrumb="Riding Adventure",
    ),
    "hero-amber-cove-zipline-and-sightseeing-adventure.html": hero_inner(
        "Zip + Culture", f"Zipline &amp;<br/><span class=\"{ACCENT}\">Sightseeing</span>",
        "Puerto Plata city highlights, canopy zip lines and an authentic Dominican meal — culture and adrenaline combined.",
        ZIP_SIGHTSEEING_IMG, ZIP_SIGHTSEEING_ALT, breadcrumb="Zip + Sightseeing",
    ),
    "hero-puerto-plata-squirrel-monkey-encounter-with-lunch.html": hero_inner(
        "Wildlife Encounter", f"Squirrel Monkey<br/><span class=\"{ACCENT}\">Encounter</span>",
        "Interactive squirrel monkeys, Dominican coffee and chocolate tastings in a lush tropical garden near Puerto Plata.",
        MONKEY_IMG, MONKEY_ALT, breadcrumb="Monkey Encounter",
    ),
    "hero-squirrel-monkey-encounter-and-horseback-riding-with-lunch.html": hero_inner(
        "Wildlife + Riding", f"Monkey &amp;<br/><span class=\"{ACCENT}\">Horseback</span>",
        "Curious squirrel monkeys, scenic horseback rides and a traditional Dominican lunch in a tropical garden setting.",
        MONKEY_HORSE_IMG, MONKEY_HORSE_ALT, breadcrumb="Monkey + Horseback",
    ),
    "hero-squirrel-monkey-encounter-and-zip-with-lunch.html": hero_inner(
        "Wildlife + Zip", f"Monkey &amp;<br/><span class=\"{ACCENT}\">Zip Line</span>",
        "Squirrel monkey encounters, canopy zip lines and local coffee, chocolate and lunch — wildlife, culture and adrenaline.",
        MONKEY_ZIP_IMG, MONKEY_ZIP_ALT, breadcrumb="Monkey + Zip",
    ),
}

PAGE_META = [
    dict(file="index.html", title=f"{SITE} | Damajagua, Puerto Plata &amp; Beach Tours from Amber Cove",
         description="Plan Amber Cove shore excursions for cruise passengers — Damajagua waterfalls, Puerto Plata culture, Playa Dorada beach days and zip-line adventures from Dominican Republic cruise port.",
         keywords="Amber Cove shore excursions, Amber Cove cruise excursions, Damajagua Falls cruise excursion, Puerto Plata shore excursion, Amber Cove beach day",
         path="", data_page="home", hero="partials/hero-home.html", content="home.html", schema=home_schema(home_faq_data())),
    dict(file="best-amber-cove-shore-excursions.html", title="Best Amber Cove Shore Excursions | Compare Dominican Republic Cruise Tours",
         description="Compare the best Amber Cove shore excursions — Damajagua waterfalls, Puerto Plata city tours, zip lines, beach days and wildlife encounters with cruise timing.",
         keywords="best Amber Cove shore excursions, Amber Cove cruise port tours, compare Amber Cove excursions, Dominican Republic shore trips",
         path="best-amber-cove-shore-excursions.html", data_page="excursions", hero="partials/hero-excursions.html",
         content="best-amber-cove-shore-excursions.html", preload=BEST_IMG,
         schema={"@context": "https://schema.org", "@type": "WebPage", "name": "Best Amber Cove Shore Excursions", "url": f"{DOMAIN}/best-amber-cove-shore-excursions.html"}),
    dict(file="amber-cove-port-guide.html", title="Amber Cove Cruise Port Guide | Puerto Plata for Cruise Passengers",
         description="Amber Cove cruise port guide — Maimón terminal, Puerto Plata distances, taxis, currency, port village and top shore excursions in the Dominican Republic.",
         keywords="Amber Cove cruise port guide, Amber Cove port day, cruise passenger guide Amber Cove, Puerto Plata from cruise ship",
         path="amber-cove-port-guide.html", data_page="port", hero="partials/hero-port-guide.html",
         content="amber-cove-port-guide.html", preload=PORT_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "Amber Cove Cruise Port Guide", "url": f"{DOMAIN}/amber-cove-port-guide.html"}),
    dict(file="one-day-in-amber-cove-from-a-cruise-ship.html", title="One Day in Amber Cove from a Cruise Ship | Port Itinerary",
         description="How to spend one day in Amber Cove on a cruise stop — Damajagua, Puerto Plata highlights or beach time with return-to-ship buffer for Dominican Republic port calls.",
         keywords="one day in Amber Cove cruise, Amber Cove port day itinerary, cruise stop Amber Cove planning",
         path="one-day-in-amber-cove-from-a-cruise-ship.html", data_page="port", hero="partials/hero-one-day.html",
         content="one-day-in-amber-cove-from-a-cruise-ship.html", preload=ONE_DAY_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "One Day in Amber Cove from a Cruise Ship", "url": f"{DOMAIN}/one-day-in-amber-cove-from-a-cruise-ship.html"}),
    dict(file="damajagua-falls-guide.html", title="Damajagua Falls Guide | 27 Charcos Amber Cove Excursion",
         description="Damajagua Falls guide for Amber Cove cruise passengers — 27 Charcos waterfall pools, fitness requirements, distances from port and tour booking tips in Puerto Plata, Dominican Republic.",
         keywords="Damajagua Falls guide, 27 Charcos Amber Cove, Damajagua cruise excursion Puerto Plata",
         path="damajagua-falls-guide.html", data_page="damajagua", hero="partials/hero-damajagua-guide.html",
         content="damajagua-falls-guide.html", preload=DAMAJAGUA_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "Damajagua Falls Guide", "url": f"{DOMAIN}/damajagua-falls-guide.html"}),
    dict(file="puerto-plata-from-amber-cove.html", title="Puerto Plata from Amber Cove | City Guide for Cruise Passengers",
         description="Puerto Plata guide for Amber Cove visitors — Fort San Felipe, cable car, colonial streets, distances from cruise port and shore excursion options in the Dominican Republic.",
         keywords="Puerto Plata from Amber Cove, Puerto Plata cruise excursion, Amber Cove city tour guide",
         path="puerto-plata-from-amber-cove.html", data_page="puerto-plata", hero="partials/hero-puerto-plata-guide.html",
         content="puerto-plata-from-amber-cove.html", preload=PUERTO_PLATA_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "Puerto Plata from Amber Cove", "url": f"{DOMAIN}/puerto-plata-from-amber-cove.html"}),
    dict(file="best-beaches-near-amber-cove-cruise-port.html", title="Best Beaches Near Amber Cove Cruise Port | Dominican Republic Guide",
         description="Best beaches near Amber Cove for cruise passengers — Playa Dorada, Golden Beach, distances from port and beach day excursion options in Puerto Plata, Dominican Republic.",
         keywords="best beaches Amber Cove cruise, Playa Dorada cruise, Amber Cove beach day cruise passengers",
         path="best-beaches-near-amber-cove-cruise-port.html", data_page="beaches", hero="partials/hero-beaches.html",
         content="best-beaches-near-amber-cove-cruise-port.html", preload=BEACHES_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "Best Beaches Near Amber Cove Cruise Port", "url": f"{DOMAIN}/best-beaches-near-amber-cove-cruise-port.html"}),
    dict(file="is-amber-cove-safe-for-cruise-passengers.html", title="Is Amber Cove Safe for Cruise Passengers? | Port Safety Guide",
         description="Is Amber Cove safe for cruise passengers? Practical safety tips for the gated port, organised excursions to Puerto Plata and Damajagua, and independent exploring in the Dominican Republic.",
         keywords="is Amber Cove safe cruise, Amber Cove safety cruise passengers, safe Amber Cove shore excursions",
         path="is-amber-cove-safe-for-cruise-passengers.html", data_page="port", hero="partials/hero-safety.html",
         content="is-amber-cove-safe-for-cruise-passengers.html", preload=PORT_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "Is Amber Cove Safe for Cruise Passengers?", "url": f"{DOMAIN}/is-amber-cove-safe-for-cruise-passengers.html"}),
    dict(file="can-you-explore-amber-cove-without-an-excursion.html", title="Can You Explore Amber Cove Without an Excursion? | Cruise Guide",
         description="Explore Amber Cove without a booked excursion — port village pool, shops, zip line and tips for reaching Puerto Plata or beaches independently from the Dominican Republic cruise terminal.",
         keywords="Amber Cove without excursion, explore Amber Cove cruise ship, self guided Amber Cove port day",
         path="can-you-explore-amber-cove-without-an-excursion.html", data_page="port", hero="partials/hero-without-excursion.html",
         content="can-you-explore-amber-cove-without-an-excursion.html", preload=PORT_IMG,
         schema={"@context": "https://schema.org", "@type": "Article", "headline": "Can You Explore Amber Cove Without an Excursion?", "url": f"{DOMAIN}/can-you-explore-amber-cove-without-an-excursion.html"}),
    dict(file="damajagua-falls.html", title="Damajagua Falls Tour | Amber Cove Cruise Shore Excursion",
         description="Damajagua Falls shore excursion for Amber Cove cruise passengers — 27 Charcos waterfall pools, rainforest hike, jump and slide with guides, gear and cruise-timed returns.",
         keywords="Damajagua Falls tour, 27 Charcos Amber Cove excursion, Damajagua waterfall cruise Puerto Plata",
         path="damajagua-falls.html", data_page="damajagua", hero="partials/hero-damajagua-falls.html",
         content="damajagua-falls.html", preload=DAMAJAGUA_IMG,
         schema=tourist_trip_schema("Damajagua Falls Tour", "27 Charcos waterfall adventure shore excursion from Amber Cove cruise port.")),
    dict(file="quick-zip-and-waterfalls-of-damajagua.html", title="Quick Zip and Damajagua Waterfalls | Amber Cove Excursion",
         description="Quick Zip and Damajagua Waterfalls tour for Amber Cove cruise passengers — canopy zip line plus 27 Charcos waterfall pools with lunch and cruise-friendly timing.",
         keywords="zip line Damajagua Amber Cove, Quick Zip Damajagua excursion, waterfall zip combo Puerto Plata",
         path="quick-zip-and-waterfalls-of-damajagua.html", data_page="adventure", hero="partials/hero-quick-zip-and-waterfalls-of-damajagua.html",
         content="quick-zip-and-waterfalls-of-damajagua.html", preload=DAMAJAGUA_ZIP_IMG,
         schema=tourist_trip_schema("Quick Zip and Damajagua Waterfalls", "Zip line and 27 Charcos waterfall combo from Amber Cove.")),
    dict(file="explore-the-best-of-puerto-plata.html", title="Best of Puerto Plata Tour | Amber Cove Cruise Shore Excursion",
         description="Best of Puerto Plata shore excursion for Amber Cove cruise passengers — cable car to Mount Isabel de Torres, colonial streets and north-coast culture with cruise-timed returns.",
         keywords="best of Puerto Plata tour, Puerto Plata highlights Amber Cove, cable car cruise excursion Dominican Republic",
         path="explore-the-best-of-puerto-plata.html", data_page="puerto-plata", hero="partials/hero-explore-the-best-of-puerto-plata.html",
         content="explore-the-best-of-puerto-plata.html", preload=PUERTO_PLATA_IMG,
         schema=tourist_trip_schema("Best of Puerto Plata Tour", "Cable car and colonial city highlights from Amber Cove cruise port.")),
    dict(file="puerto-plata-city-tour.html", title="Puerto Plata City Tour | Amber Cove Cruise Shore Excursion",
         description="Puerto Plata City Tour for Amber Cove cruise passengers — Fort San Felipe, Amber Museum, Del Oro Chocolate Factory and colonial streets with cruise-friendly returns.",
         keywords="Puerto Plata city tour, Fort San Felipe cruise excursion, Amber Cove city tour Dominican Republic",
         path="puerto-plata-city-tour.html", data_page="puerto-plata", hero="partials/hero-puerto-plata-city-tour.html",
         content="puerto-plata-city-tour.html", preload=PUERTO_PLATA_CITY_IMG,
         schema=tourist_trip_schema("Puerto Plata City Tour", "Colonial city and cultural landmarks shore excursion from Amber Cove.")),
    dict(file="puerto-plata-historic-town-and-dominican-countryside-culture.html", title="Puerto Plata Historic Town &amp; Countryside Culture | Amber Cove Tour",
         description="Puerto Plata historic town and Dominican countryside culture tour for Amber Cove cruise passengers — colonial centre, rural communities and cultural immersion.",
         keywords="Puerto Plata historic tour, Dominican countryside culture Amber Cove, Umbrella Street cruise excursion",
         path="puerto-plata-historic-town-and-dominican-countryside-culture.html", data_page="puerto-plata", hero="partials/hero-puerto-plata-historic-town-and-dominican-countryside-culture.html",
         content="puerto-plata-historic-town-and-dominican-countryside-culture.html", preload=PUERTO_PLATA_HISTORIC_IMG,
         schema=tourist_trip_schema("Puerto Plata Historic Town and Countryside Culture", "City and rural cultural shore excursion from Amber Cove.")),
    dict(file="tropical-forest-nature-trek.html", title="Tropical Forest Nature Trek | Amber Cove Cruise Excursion",
         description="Tropical Forest Nature Trek for Amber Cove cruise passengers — guided rainforest hike to a secluded waterfall pool with moderate activity and cruise-timed returns.",
         keywords="tropical forest trek Amber Cove, rainforest hike Puerto Plata cruise, waterfall nature trek Dominican Republic",
         path="tropical-forest-nature-trek.html", data_page="adventure", hero="partials/hero-tropical-forest-nature-trek.html",
         content="tropical-forest-nature-trek.html", preload=NATURE_TREK_IMG,
         schema=tourist_trip_schema("Tropical Forest Nature Trek", "Rainforest waterfall hike shore excursion from Amber Cove.")),
    dict(file="countryside-zip-lining.html", title="Countryside Zip Lining | Amber Cove Cruise Shore Excursion",
         description="Countryside Zip Lining for Amber Cove cruise passengers — 8-course canopy track above Dominican hills with safety briefing, gear and cruise-friendly 3-hour format.",
         keywords="countryside zip line Amber Cove, zip lining Puerto Plata cruise, canopy adventure Dominican Republic",
         path="countryside-zip-lining.html", data_page="adventure", hero="partials/hero-countryside-zip-lining.html",
         content="countryside-zip-lining.html", preload=ZIPLINE_IMG,
         schema=tourist_trip_schema("Countryside Zip Lining", "8-course canopy zip line excursion from Amber Cove cruise port.")),
    dict(file="zip-lines-and-horseback-ride.html", title="Zip Lines and Horseback Ride | Amber Cove Cruise Excursion",
         description="Zip Lines and Horseback Ride tour for Amber Cove cruise passengers — canopy flight, countryside riding and traditional Dominican lunch with cruise-timed returns.",
         keywords="zip line horseback Amber Cove, zip and ride Puerto Plata cruise, adventure combo Dominican Republic",
         path="zip-lines-and-horseback-ride.html", data_page="adventure", hero="partials/hero-zip-lines-and-horseback-ride.html",
         content="zip-lines-and-horseback-ride.html", preload=HORSEBACK_IMG,
         schema=tourist_trip_schema("Zip Lines and Horseback Ride", "Zip line and horseback riding combo from Amber Cove.")),
    dict(file="puerto-plata-highlights-and-golden-beach-escape.html", title="Puerto Plata Highlights &amp; Golden Beach Escape | Amber Cove Tour",
         description="Puerto Plata Highlights and Golden Beach Escape for Amber Cove cruise passengers — morning city sightseeing and afternoon golden-sand beach with loungers and calm water.",
         keywords="golden beach escape Amber Cove, Puerto Plata and beach cruise excursion, city beach combo Dominican Republic",
         path="puerto-plata-highlights-and-golden-beach-escape.html", data_page="beaches", hero="partials/hero-puerto-plata-highlights-and-golden-beach-escape.html",
         content="puerto-plata-highlights-and-golden-beach-escape.html", preload=GOLDEN_BEACH_IMG,
         schema=tourist_trip_schema("Puerto Plata Highlights and Golden Beach Escape", "City sightseeing and golden beach day from Amber Cove.")),
    dict(file="playa-dorada-beach-day.html", title="Playa Dorada Beach Day | Amber Cove Cruise Shore Excursion",
         description="Playa Dorada Beach Day for Amber Cove cruise passengers — golden sand, turquoise Atlantic water, loungers and refreshments with cruise-timed returns from Puerto Plata.",
         keywords="Playa Dorada beach day, Playa Dorada Amber Cove cruise, beach excursion Puerto Plata Dominican Republic",
         path="playa-dorada-beach-day.html", data_page="beaches", hero="partials/hero-playa-dorada-beach-day.html",
         content="playa-dorada-beach-day.html", preload=PLAYA_DORADA_IMG,
         schema=tourist_trip_schema("Playa Dorada Beach Day", "Golden beach day excursion from Amber Cove cruise port.")),
    dict(file="amber-cove-sightseeing-and-countryside.html", title="Amber Cove Sightseeing &amp; Countryside | Cruise Shore Excursion",
         description="Amber Cove Sightseeing and Countryside tour for cruise passengers — Puerto Plata landmarks, rural Dominican communities and authentic local lunch with cruise-friendly timing.",
         keywords="Amber Cove sightseeing tour, countryside tour Puerto Plata cruise, Dominican Republic cultural excursion",
         path="amber-cove-sightseeing-and-countryside.html", data_page="tours", hero="partials/hero-amber-cove-sightseeing-and-countryside.html",
         content="amber-cove-sightseeing-and-countryside.html", preload=SIGHTSEEING_IMG,
         schema=tourist_trip_schema("Amber Cove Sightseeing and Countryside", "City and countryside sightseeing with lunch from Amber Cove.")),
    dict(file="amber-cove-sightseeing-and-riding-adventure.html", title="Amber Cove Sightseeing &amp; Riding Adventure | Cruise Excursion",
         description="Amber Cove Sightseeing and Riding Adventure for cruise passengers — Puerto Plata landmarks, horseback riding and Dominican lunch with cruise-timed returns.",
         keywords="sightseeing horseback Amber Cove, riding adventure Puerto Plata cruise, horse tour Dominican Republic",
         path="amber-cove-sightseeing-and-riding-adventure.html", data_page="adventure", hero="partials/hero-amber-cove-sightseeing-and-riding-adventure.html",
         content="amber-cove-sightseeing-and-riding-adventure.html", preload=RIDING_ADVENTURE_IMG,
         schema=tourist_trip_schema("Amber Cove Sightseeing and Riding Adventure", "Sightseeing and horseback riding combo from Amber Cove.")),
    dict(file="amber-cove-zipline-and-sightseeing-adventure.html", title="Amber Cove Zipline &amp; Sightseeing Adventure | Cruise Excursion",
         description="Amber Cove Zipline and Sightseeing Adventure for cruise passengers — Puerto Plata city highlights, canopy zip lines and authentic Dominican meal with cruise-friendly timing.",
         keywords="zipline sightseeing Amber Cove, zip and city tour Puerto Plata cruise, adventure cultural excursion Dominican Republic",
         path="amber-cove-zipline-and-sightseeing-adventure.html", data_page="adventure", hero="partials/hero-amber-cove-zipline-and-sightseeing-adventure.html",
         content="amber-cove-zipline-and-sightseeing-adventure.html", preload=ZIP_SIGHTSEEING_IMG,
         schema=tourist_trip_schema("Amber Cove Zipline and Sightseeing Adventure", "Zip line and city sightseeing combo from Amber Cove.")),
    dict(file="puerto-plata-squirrel-monkey-encounter-with-lunch.html", title="Squirrel Monkey Encounter with Lunch | Amber Cove Cruise Excursion",
         description="Puerto Plata Squirrel Monkey Encounter for Amber Cove cruise passengers — interactive wildlife, Dominican coffee and chocolate tastings with lunch in a tropical garden.",
         keywords="squirrel monkey encounter Amber Cove, monkey tour Puerto Plata cruise, wildlife excursion Dominican Republic",
         path="puerto-plata-squirrel-monkey-encounter-with-lunch.html", data_page="wildlife", hero="partials/hero-puerto-plata-squirrel-monkey-encounter-with-lunch.html",
         content="puerto-plata-squirrel-monkey-encounter-with-lunch.html", preload=MONKEY_IMG,
         schema=tourist_trip_schema("Squirrel Monkey Encounter with Lunch", "Wildlife encounter shore excursion from Amber Cove cruise port.")),
    dict(file="squirrel-monkey-encounter-and-horseback-riding-with-lunch.html", title="Squirrel Monkey &amp; Horseback Riding with Lunch | Amber Cove Tour",
         description="Squirrel Monkey and Horseback Riding tour for Amber Cove cruise passengers — wildlife encounter, countryside riding and traditional Dominican lunch with cruise-timed returns.",
         keywords="monkey horseback Amber Cove, squirrel monkey ride Puerto Plata cruise, wildlife horseback Dominican Republic",
         path="squirrel-monkey-encounter-and-horseback-riding-with-lunch.html", data_page="wildlife", hero="partials/hero-squirrel-monkey-encounter-and-horseback-riding-with-lunch.html",
         content="squirrel-monkey-encounter-and-horseback-riding-with-lunch.html", preload=MONKEY_HORSE_IMG,
         schema=tourist_trip_schema("Squirrel Monkey Encounter and Horseback Riding with Lunch", "Wildlife and horseback riding combo from Amber Cove.")),
    dict(file="squirrel-monkey-encounter-and-zip-with-lunch.html", title="Squirrel Monkey &amp; Zip Line with Lunch | Amber Cove Cruise Excursion",
         description="Squirrel Monkey and Zip Line tour for Amber Cove cruise passengers — wildlife encounter, canopy zip lines, coffee, chocolate and traditional Dominican lunch.",
         keywords="monkey zip line Amber Cove, squirrel monkey zip Puerto Plata cruise, wildlife adventure Dominican Republic",
         path="squirrel-monkey-encounter-and-zip-with-lunch.html", data_page="wildlife", hero="partials/hero-squirrel-monkey-encounter-and-zip-with-lunch.html",
         content="squirrel-monkey-encounter-and-zip-with-lunch.html", preload=MONKEY_ZIP_IMG,
         schema=tourist_trip_schema("Squirrel Monkey Encounter and Zip with Lunch", "Wildlife encounter and zip line combo from Amber Cove.")),
]


def nav_html() -> str:
    return f"""<nav class="fixed top-0 left-0 right-0 z-50 bg-white/90 border-b border-pr-100 shadow-sm">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-12">
      <a href="index.html" class="flex items-center gap-2">
        <div class="w-7 h-7 rounded-full btn-ocean flex items-center justify-center">
          <svg class="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9V8h2v8zm4 0h-2V8h2v8z"/>
          </svg>
        </div>
        <span class="font-display font-semibold text-ocean-800 text-base leading-tight">Amber Cove<br/><span class="text-[10px] font-body font-normal text-pr-600 tracking-widest uppercase">Cruise Excursion</span></span>
      </a>
      <div class="hidden lg:flex items-center gap-5 text-sm font-medium">
        <a href="index.html" data-nav="home" class="text-gray-600 hover:text-ocean-600 transition-colors">Home</a>
        <a href="best-amber-cove-shore-excursions.html" data-nav="excursions" class="text-gray-600 hover:text-ocean-600 transition-colors">Excursions</a>
        <a href="damajagua-falls-guide.html" data-nav="damajagua" class="text-gray-600 hover:text-ocean-600 transition-colors">Damajagua</a>
        <a href="puerto-plata-from-amber-cove.html" data-nav="puerto-plata" class="text-gray-600 hover:text-ocean-600 transition-colors">Puerto Plata</a>
        <a href="best-beaches-near-amber-cove-cruise-port.html" data-nav="beaches" class="text-gray-600 hover:text-ocean-600 transition-colors">Beaches</a>
        <a href="amber-cove-port-guide.html" data-nav="port" class="text-gray-600 hover:text-ocean-600 transition-colors">Port Guide</a>
      </div>
      <a href="best-amber-cove-shore-excursions.html" class="hidden md:inline-flex items-center gap-2 btn-ocean text-white text-sm font-semibold px-4 py-2 rounded-full shadow-md">
        Compare Tours
      </a>
      <button type="button" class="lg:hidden p-2 rounded-lg text-gray-600 hover:bg-sand-50" aria-label="Open menu">
        <svg class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
  </div>
</nav>
"""


def footer_html() -> str:
    return f"""  <footer class="bg-gray-900 text-gray-400 py-14">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
        <div class="sm:col-span-2 lg:col-span-1">
          <a href="index.html" class="font-display font-semibold text-white text-lg">{SITE}</a>
          <p class="mt-3 text-sm leading-relaxed">Planning guide for cruise visitors to Amber Cove, Puerto Plata, Dominican Republic. Not affiliated with any cruise line.</p>
        </div>
        <div>
          <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Excursions</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="damajagua-falls.html" class="hover:text-white transition-colors">Damajagua Falls</a></li>
            <li><a href="quick-zip-and-waterfalls-of-damajagua.html" class="hover:text-white transition-colors">Quick Zip &amp; Damajagua</a></li>
            <li><a href="explore-the-best-of-puerto-plata.html" class="hover:text-white transition-colors">Best of Puerto Plata</a></li>
            <li><a href="puerto-plata-city-tour.html" class="hover:text-white transition-colors">Puerto Plata City Tour</a></li>
            <li><a href="puerto-plata-historic-town-and-dominican-countryside-culture.html" class="hover:text-white transition-colors">Historic Town &amp; Countryside</a></li>
            <li><a href="tropical-forest-nature-trek.html" class="hover:text-white transition-colors">Tropical Forest Trek</a></li>
            <li><a href="countryside-zip-lining.html" class="hover:text-white transition-colors">Countryside Zip Lining</a></li>
            <li><a href="zip-lines-and-horseback-ride.html" class="hover:text-white transition-colors">Zip Lines &amp; Horseback</a></li>
            <li><a href="puerto-plata-highlights-and-golden-beach-escape.html" class="hover:text-white transition-colors">Golden Beach Escape</a></li>
            <li><a href="playa-dorada-beach-day.html" class="hover:text-white transition-colors">Playa Dorada Beach Day</a></li>
            <li><a href="amber-cove-sightseeing-and-countryside.html" class="hover:text-white transition-colors">Sightseeing &amp; Countryside</a></li>
            <li><a href="amber-cove-sightseeing-and-riding-adventure.html" class="hover:text-white transition-colors">Sightseeing &amp; Riding</a></li>
            <li><a href="amber-cove-zipline-and-sightseeing-adventure.html" class="hover:text-white transition-colors">Zipline &amp; Sightseeing</a></li>
            <li><a href="puerto-plata-squirrel-monkey-encounter-with-lunch.html" class="hover:text-white transition-colors">Squirrel Monkey Encounter</a></li>
            <li><a href="squirrel-monkey-encounter-and-horseback-riding-with-lunch.html" class="hover:text-white transition-colors">Monkey &amp; Horseback</a></li>
            <li><a href="squirrel-monkey-encounter-and-zip-with-lunch.html" class="hover:text-white transition-colors">Monkey &amp; Zip Line</a></li>
          </ul>
        </div>
        <div>
          <h3 class="text-white text-sm font-semibold uppercase tracking-wider mb-4">Guides</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="best-amber-cove-shore-excursions.html" class="hover:text-white transition-colors">Best Excursions</a></li>
            <li><a href="amber-cove-port-guide.html" class="hover:text-white transition-colors">Port Guide</a></li>
            <li><a href="one-day-in-amber-cove-from-a-cruise-ship.html" class="hover:text-white transition-colors">One Day in Amber Cove</a></li>
            <li><a href="damajagua-falls-guide.html" class="hover:text-white transition-colors">Damajagua Guide</a></li>
            <li><a href="puerto-plata-from-amber-cove.html" class="hover:text-white transition-colors">Puerto Plata Guide</a></li>
            <li><a href="best-beaches-near-amber-cove-cruise-port.html" class="hover:text-white transition-colors">Best Beaches</a></li>
            <li><a href="is-amber-cove-safe-for-cruise-passengers.html" class="hover:text-white transition-colors">Safety Guide</a></li>
            <li><a href="can-you-explore-amber-cove-without-an-excursion.html" class="hover:text-white transition-colors">Without an Excursion</a></li>
          </ul>
        </div>
      </div>
      <div class="border-t border-gray-800 pt-8 text-xs text-center sm:text-left">
        <p>&copy; 2026 {SITE}. Verify times and prices with operators before booking.</p>
      </div>
    </div>
  </footer>
"""


def trust_strip_html() -> str:
    return """<section class="trust-strip" aria-label="Amber Cove shore excursion highlights">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <ul class="trust-strip__list">
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Damajagua Falls</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Puerto Plata</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Beach Days</li>
      <li class="trust-strip__item"><span class="trust-strip__check" aria-hidden="true">✔</span> Cruise-Friendly Returns</li>
    </ul>
  </div>
</section>
"""


def main() -> None:
    print("Building Amber Cove Cruise Excursion site…")

    write("partials/nav.html", nav_html())
    write("partials/footer.html", footer_html())
    write("partials/trust-strip.html", trust_strip_html())

    for name, html in HERO_DEFS.items():
        write(f"partials/{name}", html)

    for name, html in all_guide_content().items():
        write(f"content/{name}", html)

    for name, html in all_tour_content().items():
        write(f"content/{name}", html)

    for p in PAGE_META:
        write(
            p["file"],
            page_shell(
                title=p["title"],
                description=p["description"],
                keywords=p["keywords"],
                canonical_path=p["path"],
                data_page=p["data_page"],
                hero=p["hero"],
                content=p["content"],
                preload=p.get("preload", HOME_HERO),
                schema=p.get("schema"),
            ),
        )

    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, priority, freq in SITEMAP_PAGES:
        url = f"{DOMAIN}/{loc}" if loc else f"{DOMAIN}/"
        lines += [
            "  <url>",
            f"    <loc>{url}</loc>",
            f"    <lastmod>{DATE}</lastmod>",
            f"    <changefreq>{freq}</changefreq>",
            f"    <priority>{priority}</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    write("sitemap.xml", "\n".join(lines) + "\n")

    write("package.json", """{
  "name": "amber-cove-cruise-excursion",
  "private": true,
  "scripts": {
    "build": "python3 scripts/build-amber-cove-site.py",
    "images": "python3 scripts/fetch-amber-cove-images.py",
    "deploy": "wrangler deploy",
    "preview": "python3 -m http.server 8906"
  },
  "devDependencies": {
    "wrangler": "^4.94.0"
  }
}
""")

    write("wrangler.jsonc", """{
  "$schema": "node_modules/wrangler/config-schema.json",
  "name": "amber-cove-cruise-excursion",
  "compatibility_date": "2026-06-06",
  "observability": { "enabled": true },
  "assets": { "directory": "." },
  "routes": [
    {
      "pattern": "ambercovecruiseexcursion.com",
      "custom_domain": true
    }
  ]
}
""")

    write("deploy.sh", f"""#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

if [[ ! -f node_modules/.bin/wrangler ]]; then
  npm install
fi

echo "Deploying {SITE} to Cloudflare..."
npx wrangler deploy

echo "Done. Check {DOMAIN}/ shortly."
""")

    (ROOT / "deploy.sh").chmod(0o755)

    images_dir = ROOT / "images"
    images_dir.mkdir(exist_ok=True)
    for img in ALL_IMAGES:
        p = ROOT / img
        if p.exists() and p.stat().st_size > 5000:
            continue
        p.write_bytes(PLACEHOLDER_PNG)

    write("images/ATTRIBUTION.md", """# Image attribution

Hero and content images are sourced from [Unsplash](https://unsplash.com) under the [Unsplash License](https://unsplash.com/license).

Run `npm run images` to download stock photos. Replace any image with your own assets — keep filenames consistent with `scripts/amber_cove_config.py`.
""")

    print("Done.")


if __name__ == "__main__":
    main()
