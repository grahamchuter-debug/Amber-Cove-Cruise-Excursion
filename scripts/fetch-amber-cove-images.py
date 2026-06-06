#!/usr/bin/env python3
"""Download images from Wikimedia Commons and Unsplash for Amber Cove site."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"

# (filename, url, source_note)
DOWNLOADS: list[tuple[str, str, str]] = [
    # Amber Cove — Wikimedia Commons (location-accurate)
    ("hero-amber-cove.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/Amber_Cove_Sunrise_%2832711814678%29.jpg/1920px-Amber_Cove_Sunrise_%2832711814678%29.jpg",
     "Wikimedia: Amber Cove Sunrise, Dominican Republic"),
    ("amber-cove-cruise-port.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cd/Terminal_de_Cruceros_Amber_Cove.jpg/1920px-Terminal_de_Cruceros_Amber_Cove.jpg",
     "Wikimedia: Amber Cove cruise terminal"),
    ("amber-cove-port-arrival.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/CCL_Horizon_in_Amber_Cove.jpg/1920px-CCL_Horizon_in_Amber_Cove.jpg",
     "Wikimedia: Cruise ship in Amber Cove"),
    ("amber-cove-intro.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f2/Amber_Cove%2C_Dominican_Republic.jpg/1920px-Amber_Cove%2C_Dominican_Republic.jpg",
     "Wikimedia: Amber Cove, Dominican Republic"),
    ("amber-cove-sightseeing.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Puertoplatafromtheair.JPG/1920px-Puertoplatafromtheair.JPG",
     "Wikimedia: Puerto Plata aerial view from Amber Cove region"),
    # Damajagua — Wikimedia Commons
    ("damajagua-falls.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1b/Damajagua_Waterfall.jpg/1920px-Damajagua_Waterfall.jpg",
     "Wikimedia: Damajagua Waterfall, Puerto Plata Province"),
    ("damajagua-zip.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/27_Charcas_rio_Damajagua_-_panoramio.jpg/1920px-27_Charcas_rio_Damajagua_-_panoramio.jpg",
     "Wikimedia: 27 Charcos Damajagua river pools"),
    ("tropical-forest-trek.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/9/93/Damajagua_Tours.jpg/1920px-Damajagua_Tours.jpg",
     "Wikimedia: Damajagua rainforest tour trail"),
    # Puerto Plata — Wikimedia Commons
    ("puerto-plata.png",
     "https://upload.wikimedia.org/wikipedia/commons/a/a5/Puerto_Plata%2C_Dominican_Republic.jpg",
     "Wikimedia: Puerto Plata, Dominican Republic"),
    ("puerto-plata-city.png",
     "https://upload.wikimedia.org/wikipedia/commons/c/cf/Fortaleza_San_Felipe_en_Puerto_Plata%2C_Rep%C3%BAblica_Dominicana_%28c._1920%29.jpg",
     "Wikimedia: Fort San Felipe, Puerto Plata"),
    ("puerto-plata-historic.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/Street_Scene_with_Pedestrian_-_Puerto_Plata_-_Dominican_Republic.jpg/1920px-Street_Scene_with_Pedestrian_-_Puerto_Plata_-_Dominican_Republic.jpg",
     "Wikimedia: Historic street scene, Puerto Plata"),
    # Beaches — Wikimedia Commons (Puerto Plata)
    ("playa-dorada.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b6/Playa_Dorada%2C_Provincia_Puerto_Plata_-_panoramio.jpg/1920px-Playa_Dorada%2C_Provincia_Puerto_Plata_-_panoramio.jpg",
     "Wikimedia: Playa Dorada, Puerto Plata Province"),
    ("golden-beach.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Playa_Blanca%2C_the_Playa_Dorada-1.JPG/1920px-Playa_Blanca%2C_the_Playa_Dorada-1.JPG",
     "Wikimedia: Playa Blanca golden beach, Playa Dorada area"),
    ("amber-cove-beaches.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ad/Playa_Blanca%2C_the_Playa_Dorada-2.JPG/1920px-Playa_Blanca%2C_the_Playa_Dorada-2.JPG",
     "Wikimedia: Playa Blanca beach near Puerto Plata"),
    # Unsplash — verified Dominican Republic
    ("best-amber-cove-excursions.png",
     "https://unsplash.com/photos/o2CElSJQHIw/download?force=true&w=1920",
     "Unsplash: Waterfall in Dominican Republic (Kevin Wolf)"),
    ("one-day-amber-cove.png",
     "https://unsplash.com/photos/HMFg9UlURvc/download?force=true&w=1920",
     "Unsplash: Beach in Dominican Republic (Kamil Kalbarczyk)"),
    # Zip line — generic tropical canopy (not Amber Cove specific)
    ("countryside-zipline.png",
     "https://upload.wikimedia.org/wikipedia/commons/d/d5/Zip-line_over_rainforest_canopy_4_January_2005%2C_Costa_Rica.jpg",
     "Wikimedia: Rainforest zip line canopy (Costa Rica — illustrative)"),
    ("zipline-sightseeing.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Zip-line_Tirolesa.jpg/1920px-Zip-line_Tirolesa.jpg",
     "Wikimedia: Zip line canopy tour (illustrative)"),
    # Horseback — tropical stand-in
    ("zip-horseback.png",
     "https://unsplash.com/photos/qd0ahRcogyE/download?force=true&w=1920",
     "Unsplash: Horse in tropical setting (Cuba — illustrative for countryside rides)"),
    ("riding-adventure.png",
     "https://unsplash.com/photos/qd0ahRcogyE/download?force=true&w=1920",
     "Unsplash: Horse in tropical setting (Cuba — illustrative)"),
    # Squirrel monkey — correct species, zoo photo
    ("squirrel-monkey.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/2/20/Saimiri_sciureus-1_Luc_Viatour.jpg/1920px-Saimiri_sciureus-1_Luc_Viatour.jpg",
     "Wikimedia: Squirrel monkey Saimiri sciureus (species match — zoo photo)"),
    ("monkey-horseback.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/2/20/Saimiri_sciureus-1_Luc_Viatour.jpg/1920px-Saimiri_sciureus-1_Luc_Viatour.jpg",
     "Wikimedia: Squirrel monkey Saimiri sciureus"),
    ("monkey-zip.png",
     "https://upload.wikimedia.org/wikipedia/commons/thumb/2/20/Saimiri_sciureus-1_Luc_Viatour.jpg/1920px-Saimiri_sciureus-1_Luc_Viatour.jpg",
     "Wikimedia: Squirrel monkey Saimiri sciureus"),
]


def download(filename: str, url: str, note: str) -> bool:
    dest = IMAGES / filename
    print(f"  {filename}")
    print(f"    {note}")
    result = subprocess.run(
        ["curl", "-fsSL", "-o", str(dest), url],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"    FAILED: {result.stderr.strip()}", file=sys.stderr)
        return False
    size = dest.stat().st_size
    if size < 10_000:
        print(f"    WARNING: small file ({size} bytes)", file=sys.stderr)
    print(f"    OK ({size // 1024} KB)")
    return True


def main() -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    print("Downloading Amber Cove images…")
    failed = 0
    for filename, url, note in DOWNLOADS:
        if not download(filename, url, note):
            failed += 1
    if failed:
        raise SystemExit(f"{failed} download(s) failed.")
    print("Done.")


if __name__ == "__main__":
    main()
