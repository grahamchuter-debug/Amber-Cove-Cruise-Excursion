"""Amber Cove Cruise Excursion site configuration."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://ambercovecruiseexcursion.com"
SITE = "Amber Cove Cruise Excursion"
DATE = "2026-06-06"
FONTS = (
    "https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700"
    "&family=Source+Sans+3:wght@400;500;600;700&display=swap"
)
HERO_GRADIENT = (
    "linear-gradient(135deg, rgba(37, 99, 235, 0.75) 0%, "
    "rgba(249, 115, 22, 0.65) 50%, rgba(30, 58, 138, 0.55) 100%)"
)
ACCENT = "text-pr-300"

HOME_HERO = "images/hero-amber-cove.png"
HOME_HERO_ALT = (
    "Amber Cove cruise port in Puerto Plata Dominican Republic with turquoise "
    "Caribbean water and tropical hills for cruise passenger shore excursions"
)
PORT_IMG = "images/amber-cove-cruise-port.png"
PORT_ALT = (
    "Amber Cove cruise terminal in Maimón Puerto Plata Dominican Republic with "
    "ships docked for cruise passenger shore excursions"
)
PORT_ARRIVAL_IMG = "images/amber-cove-port-arrival.png"
PORT_ARRIVAL_ALT = (
    "Cruise ship arriving at Amber Cove port near Puerto Plata Dominican Republic "
    "with north coast Caribbean coastline for shore excursion passengers"
)
BEST_IMG = "images/best-amber-cove-excursions.png"
BEST_ALT = (
    "Damajagua waterfalls and Puerto Plata highlights representing the best "
    "Amber Cove shore excursions for Dominican Republic cruise passengers"
)
ONE_DAY_IMG = "images/one-day-amber-cove.png"
ONE_DAY_ALT = (
    "Puerto Plata colonial streets and Amber Cove cruise port planning a one-day "
    "shore excursion itinerary in the Dominican Republic"
)
INTRO_IMG = "images/amber-cove-intro.png"
INTRO_ALT = (
    "Tropical Dominican Republic coastline near Amber Cove cruise port Puerto Plata "
    "with lush hills for cruise passenger adventure and culture tours"
)

DAMAJAGUA_IMG = "images/damajagua-falls.png"
DAMAJAGUA_ALT = (
    "Cruise passengers visiting Damajagua Falls natural pools on an Amber Cove "
    "shore excursion near Puerto Plata Dominican Republic"
)
DAMAJAGUA_ZIP_IMG = "images/damajagua-zip.png"
DAMAJAGUA_ZIP_ALT = (
    "Zip line and Damajagua waterfall adventure on an Amber Cove shore excursion "
    "in the Dominican Republic rainforest near Puerto Plata"
)
PUERTO_PLATA_IMG = "images/puerto-plata.png"
PUERTO_PLATA_ALT = (
    "Colourful colonial buildings and Umbrella Street in Puerto Plata Dominican "
    "Republic on an Amber Cove cruise shore excursion city tour"
)
PUERTO_PLATA_CITY_IMG = "images/puerto-plata-city.png"
PUERTO_PLATA_CITY_ALT = (
    "Fort San Felipe and historic Puerto Plata waterfront on a cruise passenger "
    "city tour from Amber Cove Dominican Republic"
)
PUERTO_PLATA_HISTORIC_IMG = "images/puerto-plata-historic.png"
PUERTO_PLATA_HISTORIC_ALT = (
    "Puerto Plata historic town and Dominican countryside culture tour from "
    "Amber Cove cruise port in the Dominican Republic"
)
NATURE_TREK_IMG = "images/tropical-forest-trek.png"
NATURE_TREK_ALT = (
    "Tropical rainforest nature trek with waterfall pool on an Amber Cove shore "
    "excursion in the Dominican Republic near Puerto Plata"
)
ZIPLINE_IMG = "images/countryside-zipline.png"
ZIPLINE_ALT = (
    "Zip line canopy adventure through tropical forest on an Amber Cove shore "
    "excursion in the Dominican Republic countryside near Puerto Plata"
)
HORSEBACK_IMG = "images/zip-horseback.png"
HORSEBACK_ALT = (
    "Horseback riding through Dominican Republic countryside on an Amber Cove "
    "shore excursion near Puerto Plata"
)
GOLDEN_BEACH_IMG = "images/golden-beach.png"
GOLDEN_BEACH_ALT = (
    "Golden sand beach with turquoise water near Puerto Plata on an Amber Cove "
    "cruise shore excursion beach escape in the Dominican Republic"
)
PLAYA_DORADA_IMG = "images/playa-dorada.png"
PLAYA_DORADA_ALT = (
    "Playa Dorada golden beach with loungers and turquoise Caribbean water on an "
    "Amber Cove cruise passenger beach day in Puerto Plata Dominican Republic"
)
SIGHTSEEING_IMG = "images/amber-cove-sightseeing.png"
SIGHTSEEING_ALT = (
    "Amber Cove sightseeing tour through Puerto Plata city and Dominican "
    "countryside for cruise passengers in the Dominican Republic"
)
RIDING_ADVENTURE_IMG = "images/riding-adventure.png"
RIDING_ADVENTURE_ALT = (
    "Horseback riding adventure combined with Puerto Plata sightseeing from "
    "Amber Cove cruise port Dominican Republic"
)
ZIP_SIGHTSEEING_IMG = "images/zipline-sightseeing.png"
ZIP_SIGHTSEEING_ALT = (
    "Zipline and Puerto Plata sightseeing adventure from Amber Cove cruise port "
    "in the Dominican Republic"
)
MONKEY_IMG = "images/squirrel-monkey.png"
MONKEY_ALT = (
    "Squirrel monkey wildlife encounter in tropical garden on an Amber Cove shore "
    "excursion near Puerto Plata Dominican Republic"
)
MONKEY_HORSE_IMG = "images/monkey-horseback.png"
MONKEY_HORSE_ALT = (
    "Squirrel monkey encounter and horseback riding with lunch on an Amber Cove "
    "shore excursion in the Dominican Republic countryside"
)
MONKEY_ZIP_IMG = "images/monkey-zip.png"
MONKEY_ZIP_ALT = (
    "Squirrel monkey encounter and zip line adventure with lunch from Amber Cove "
    "cruise port Puerto Plata Dominican Republic"
)
BEACHES_IMG = "images/amber-cove-beaches.png"
BEACHES_ALT = (
    "Playa Dorada and golden beaches near Amber Cove cruise port with turquoise "
    "Caribbean water for Dominican Republic cruise passengers"
)

ALL_IMAGES = [
    HOME_HERO, PORT_IMG, PORT_ARRIVAL_IMG, BEST_IMG, ONE_DAY_IMG, INTRO_IMG,
    DAMAJAGUA_IMG, DAMAJAGUA_ZIP_IMG, PUERTO_PLATA_IMG, PUERTO_PLATA_CITY_IMG,
    PUERTO_PLATA_HISTORIC_IMG, NATURE_TREK_IMG, ZIPLINE_IMG, HORSEBACK_IMG,
    GOLDEN_BEACH_IMG, PLAYA_DORADA_IMG, SIGHTSEEING_IMG, RIDING_ADVENTURE_IMG,
    ZIP_SIGHTSEEING_IMG, MONKEY_IMG, MONKEY_HORSE_IMG, MONKEY_ZIP_IMG, BEACHES_IMG,
]

SITEMAP_PAGES = [
    ("", "1.0", "weekly"),
    ("best-amber-cove-shore-excursions.html", "0.9", "monthly"),
    ("amber-cove-port-guide.html", "0.8", "monthly"),
    ("one-day-in-amber-cove-from-a-cruise-ship.html", "0.8", "monthly"),
    ("damajagua-falls-guide.html", "0.8", "monthly"),
    ("puerto-plata-from-amber-cove.html", "0.8", "monthly"),
    ("best-beaches-near-amber-cove-cruise-port.html", "0.8", "monthly"),
    ("is-amber-cove-safe-for-cruise-passengers.html", "0.8", "monthly"),
    ("can-you-explore-amber-cove-without-an-excursion.html", "0.8", "monthly"),
    ("damajagua-falls.html", "0.9", "monthly"),
    ("quick-zip-and-waterfalls-of-damajagua.html", "0.9", "monthly"),
    ("explore-the-best-of-puerto-plata.html", "0.9", "monthly"),
    ("puerto-plata-city-tour.html", "0.9", "monthly"),
    ("puerto-plata-historic-town-and-dominican-countryside-culture.html", "0.9", "monthly"),
    ("tropical-forest-nature-trek.html", "0.9", "monthly"),
    ("countryside-zip-lining.html", "0.9", "monthly"),
    ("zip-lines-and-horseback-ride.html", "0.9", "monthly"),
    ("puerto-plata-highlights-and-golden-beach-escape.html", "0.9", "monthly"),
    ("playa-dorada-beach-day.html", "0.9", "monthly"),
    ("amber-cove-sightseeing-and-countryside.html", "0.9", "monthly"),
    ("amber-cove-sightseeing-and-riding-adventure.html", "0.9", "monthly"),
    ("amber-cove-zipline-and-sightseeing-adventure.html", "0.9", "monthly"),
    ("puerto-plata-squirrel-monkey-encounter-with-lunch.html", "0.9", "monthly"),
    ("squirrel-monkey-encounter-and-horseback-riding-with-lunch.html", "0.9", "monthly"),
    ("squirrel-monkey-encounter-and-zip-with-lunch.html", "0.9", "monthly"),
]

SHIP_ICON = (
    '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">'
    '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
    'd="M3 17h18M5 17l2-8h10l2 8M9 9l1-4h4l1 4"/></svg>'
)

PLACEHOLDER_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01"
    b"\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
    b"\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\r\n"
    b"\xdb\x00\x00\x00\x00IEND\xaeB`\x82"
)

TOUR_PAGES = [
    "damajagua-falls",
    "quick-zip-and-waterfalls-of-damajagua",
    "explore-the-best-of-puerto-plata",
    "puerto-plata-city-tour",
    "puerto-plata-historic-town-and-dominican-countryside-culture",
    "tropical-forest-nature-trek",
    "countryside-zip-lining",
    "zip-lines-and-horseback-ride",
    "puerto-plata-highlights-and-golden-beach-escape",
    "playa-dorada-beach-day",
    "amber-cove-sightseeing-and-countryside",
    "amber-cove-sightseeing-and-riding-adventure",
    "amber-cove-zipline-and-sightseeing-adventure",
    "puerto-plata-squirrel-monkey-encounter-with-lunch",
    "squirrel-monkey-encounter-and-horseback-riding-with-lunch",
    "squirrel-monkey-encounter-and-zip-with-lunch",
]

GUIDE_PAGES = [
    "amber-cove-port-guide",
    "one-day-in-amber-cove-from-a-cruise-ship",
    "best-amber-cove-shore-excursions",
    "damajagua-falls-guide",
    "puerto-plata-from-amber-cove",
    "best-beaches-near-amber-cove-cruise-port",
    "is-amber-cove-safe-for-cruise-passengers",
    "can-you-explore-amber-cove-without-an-excursion",
]
