"""Rebuild the embedded runway index from OurAirports airports.csv and runways.csv."""
import base64
import csv
import json
import re
import sys
import zlib
from collections import defaultdict
from pathlib import Path


def surface(raw):
    # OurAirports uses free text, including FAA condition suffixes (e.g. ASPH-G).
    raw = re.sub(r"-[EFGP]$", "", raw.upper().strip())
    words = set(re.findall(r"[A-Z]+", raw))
    kinds = set()
    for label, tokens in {
        "Asphalt": "ASP ASPH ASPHALT BIT BITUMEN TARMAC",
        "Concrete": "CON CONC CONCRETE CEMENT",
        "Grass": "GRS GRASS TURF GRAS SOD GRASSED",
        "Gravel": "GRE GVL GRVL GRAVEL GRV",
        "Dirt": "DIRT EARTH SOIL CLAY SAND TER",
        "Paved": "PAVED HARD PEM",
    }.items():
        if words.intersection(tokens.split()):
            kinds.add(label)
    if kinds == {"Asphalt", "Concrete"}:
        return "Asphalt/concrete"
    if len(kinds) > 1:
        return "Mixed"
    return next(iter(kinds), "Other" if raw not in ("", "UNK", "UNKNOWN", "X") else "Unknown")


def rows(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        yield from csv.DictReader(file)


def build(ports, airports_file, runways_file):
    airports = defaultdict(list)
    for a in rows(airports_file):
        if a["type"] not in ("large_airport", "medium_airport", "small_airport"):
            continue
        for code in {a["ident"], a["icao_code"]} - {""}:
            airports[code].append(a)
    by_id = defaultdict(list)
    for row in rows(runways_file):
        ends = [row["le_ident"], row["he_ident"]]
        if (row["closed"] != "0" or re.match(r"^(H\d|HEL)", ends[0], re.I)
                or re.match(r"^(WAT|PAD|ROOF|HEL)", row["surface"], re.I)):
            continue
        by_id[row["airport_ref"]].append([int(row["length_ft"] or 0),
                                          surface(row["surface"]), "/".join(filter(None, ends))])
    index = []
    for code, _, _, _, country, lon, lat, _ in ports:
        # A few public codes are reused. Join using the location and numeric ID.
        matches = [a for a in airports[code] if a["iso_country"] == country]
        def distance(a):
            return (float(a["latitude_deg"]) - lat)**2 + (float(a["longitude_deg"]) - lon)**2
        airport = min(matches, key=distance, default=None)
        if not airport or distance(airport) > 0.01**2 or not by_id[airport["id"]]:
            index.append(None)
            continue
        index.append([int(airport["scheduled_service"] == "yes"),
                      *sorted(by_id[airport["id"]], reverse=True)])
    return index


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "index.html"
    html = path.read_text(encoding="utf-8")
    blob = re.search(r'id="data-ports">([^<]+)', html)[1]
    ports = json.loads(zlib.decompress(base64.b64decode(blob)))
    index = build(ports, *sys.argv[1:])
    payload = json.dumps(index, separators=(",", ":")).encode()
    encoded = base64.b64encode(zlib.compress(payload, 9)).decode()
    html, count = re.subn(r'(?<=id="data-runways">)[^<]*', encoded, html)
    assert count == 1
    print(sum(len(r)-1 for r in index if r), "runways at", sum(bool(r) for r in index), "airports")
    path.write_text(html, encoding="utf-8")
