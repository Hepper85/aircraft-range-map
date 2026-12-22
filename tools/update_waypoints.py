"""Build the offline search index from FAA FIX, OurAirports, Global Aviation Waypoints and FRA."""
import base64
import csv
import io
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
import zlib
from collections import Counter, defaultdict
from pathlib import Path


def dms(value):
    sign = -1 if value[0] in "SW" else 1
    return sign * (int(value[1:-4]) + int(value[-4:-2])/60 + int(value[-2:])/3600)


def fra_points(path):
    # Read columns by their cell references: workbooks may omit empty cells.
    with zipfile.ZipFile(path) as book:
        strings = ["".join(x.itertext()) for x in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        sheet = ET.fromstring(book.read("xl/worksheets/sheet2.xml"))
    for row in sheet.findall(".//{*}row"):
        cells = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v:
                cells[cell.get("r")[0]] = strings[int(v)] if cell.get("t") == "s" else v
        # Only supplement missing positions in Copenhagen FIR. No route rules
        # or full worksheets are stored in the published map.
        if "EKDK" in cells.get("N", "") and cells.get("A") != "DEL" and cells.get("C"):
            yield cells["C"], dms(cells["D"]), dms(cells["E"])


def build(fix, navaids, worldwide, fra):
    by_code = defaultdict(list)

    def add(code, lat, lon, area, source, kind=""):
        lat, lon = round(float(lat), 6), round(float(lon), 6)
        if not re.fullmatch("[A-Z0-9]{1,6}", code) or not (-90 <= lat <= 90 and -180 <= lon <= 180):
            return
        # Preserve reused identifiers in different areas. A near-duplicate
        # keeps the first source's position; never average coordinates.
        for _, x, y, *_ in by_code[code]:
            delta = (lon - x + 180) % 360 - 180
            if math.hypot(lat - y, delta * math.cos(math.radians(lat))) < 1 / 60:
                return
        by_code[code].append([code, lon, lat, area, source, kind])

    with zipfile.ZipFile(fix) as archive, archive.open("FIX_BASE.csv") as data:
        for r in csv.DictReader(io.TextIOWrapper(data, encoding="latin-1")):
            if r["FIX_USE_CODE"].strip() != "VFR":
                add(r["FIX_ID"], r["LAT_DECIMAL"], r["LONG_DECIMAL"], r["COUNTRY_CODE"], "FAA")
    with open(navaids, encoding="utf-8-sig", newline="") as data:
        for r in csv.DictReader(data):
            add(r["ident"], r["latitude_deg"], r["longitude_deg"], r["iso_country"], "OA", r["type"])
    with open(worldwide, encoding="utf-8-sig", newline="") as data:
        for r in csv.DictReader(data):
            add(r["IDENT"], r["LATITUDE"], r["LONGITUDE"], r["COUNTRY_CODE"], "GWA")
    for code, lat, lon in fra_points(fra):
        add(code, lat, lon, "EKDK", "FRA")
    return sorted(p for group in by_code.values() for p in group)


if __name__ == "__main__":
    index = build(*sys.argv[1:])
    counts = Counter(p[4] for p in index)
    if set(counts) != {"FAA", "OA", "GWA", "FRA"}:
        raise ValueError(f"Check source files: {counts}")
    path = Path(__file__).resolve().parents[1] / "index.html"
    payload = json.dumps(index, separators=(",", ":")).encode()
    encoded = base64.b64encode(zlib.compress(payload, 9)).decode()
    html, count = re.subn(r'(?<=id="data-waypoints">)[^<]*', encoded, path.read_text(encoding="utf-8"))
    assert count == 1
    print(len(index), "locations:", dict(counts))
    path.write_text(html, encoding="utf-8")
