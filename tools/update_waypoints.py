"""Build the offline search index from FAA FIX, Canadian DAH, OurAirports, GWA and FRA."""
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

from pypdf import PdfReader


# EUROCONTROL's "Loc. indicators" are airspace identifiers, not countries.
# Include cross-border points when at least one of their FIRs/ACCs is in scope.
EU_AIRSPACES = set("""
    EBUR EDMM EDUU EDVV EDWW EETT EFIN EHAA EISN EKDK EPWW ESAA EVRR EYVL
    GCCC LBSR LCCC LDZO LECB LECM LFFF LGGG LHCC LIBB LICB LIMM LIRR LJLA
    LKAA LMMM LOVV LPPC LPPO LRBB LZBB
""".split())
NM_LIMIT = math.sin(1.852 / (2 * 6371.0088)) ** 2


def nearby(lat, lon, y, x):
    # Same spherical distance and 1 NM tolerance as the coverage check.
    a, b = math.radians(lat), math.radians(y)
    return (math.sin((a - b) / 2) ** 2
            + math.cos(a) * math.cos(b) * math.sin(math.radians(lon - x) / 2) ** 2) < NM_LIMIT


def dms(value):
    sign = -1 if value[0] in "SW" else 1
    return sign * (int(value[1:-4]) + int(value[-4:-2])/60 + int(value[-2:])/3600)


def fra_points(path):
    # Read columns by their cell references: workbooks may omit empty cells.
    with zipfile.ZipFile(path) as book:
        strings = ["".join(x.itertext()) for x in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        sheet = ET.fromstring(book.read("xl/worksheets/sheet2.xml"))
    positions = defaultdict(set)
    kinds = {}
    for row in sheet.findall(".//{*}row"):
        cells = {}
        for cell in row.findall("{*}c"):
            v = cell.findtext("{*}v")
            if v:
                cells[cell.get("r")[0]] = strings[int(v)] if cell.get("t") == "s" else v
        areas = EU_AIRSPACES.intersection(code.strip() for code in cells.get("N", "").split(","))
        if not areas or cells.get("A", "").strip() == "DEL" or not cells.get("C"):
            continue
        # A position can be listed repeatedly with different altitudes,
        # availability or neighbouring airspaces. Keep only the point itself.
        key = cells["C"], dms(cells["D"]), dms(cells["E"])
        positions[key].update(areas)
        kind = cells.get("B", "").strip()
        if kind:
            kinds[key] = "VOR-DME" if kind == "VORDME" else kind
    for (code, lat, lon), areas in sorted(positions.items()):
        yield code, lat, lon, "/".join(sorted(areas)), kinds.get((code, lat, lon), "")


def canadian_fixes(path):
    # TP 1820E issue 324, printed pages 17–21. Layout mode keeps the
    # initial letters in the two-column table attached to their identifiers.
    pdf = PdfReader(path)
    pages = [page.extract_text(extraction_mode="layout") for page in pdf.pages[19:24]]
    section = re.split(r"2\.2\s+INTERSECTION/FIX COORDINATES", "\n".join(pages))
    if len(section) != 2 or "3. DESIGNATION" not in pdf.pages[24].extract_text():
        raise ValueError("Check DAH section 2.2 page boundaries")
    pattern = re.compile(
        r'''([A-Za-z]{5}),\s*([A-Z]{2})[ .]+N(\d{2})°(\d{2})'(\d{2}(?:\.\d+)?)"\s*'''
        r'''W(\d{3})°(\d{2})'(\d{2}(?:\.\d+)?)"'''
    )
    entries = pattern.findall(section[1])
    if not entries or len(entries) * 2 != section[1].count("°"):
        raise ValueError("Incomplete DAH coordinate extraction")

    def degrees(d, m, s):
        if int(m) >= 60 or float(s) >= 60:
            raise ValueError(f"Invalid DAH coordinate: {d} {m} {s}")
        return int(d) + int(m) / 60 + float(s) / 3600

    for code, province, a, b, c, d, e, f in entries:
        yield code.upper(), degrees(a, b, c), -degrees(d, e, f), province


def build(fix, dah, navaids, worldwide, fra):
    by_code = defaultdict(list)

    def add(code, lat, lon, area, source, kind=""):
        lat, lon = round(float(lat), 6), round(float(lon), 6)
        if not re.fullmatch("[A-Z0-9]{1,10}", code) or not (-90 <= lat <= 90 and -180 <= lon <= 180):
            return
        # Preserve reused identifiers in different areas. A near-duplicate
        # keeps the first source's position; never average coordinates.
        for _, x, y, *_ in by_code[code]:
            if nearby(lat, lon, y, x):
                return
        by_code[code].append([code, lon, lat, area, source, kind])

    def check(label, points):
        missing = [code for code, lat, lon, *_ in points
                   if not any(nearby(lat, lon, y, x) for _, x, y, *_ in by_code[code])]
        if not points or missing:
            raise ValueError(f"Check {label} input: {len(points)} positions, missing {missing}")
        print(f"Matched {len(points)} {label} positions within 1 NM")

    us = []
    with zipfile.ZipFile(fix) as archive, archive.open("FIX_BASE.csv") as data:
        for r in csv.DictReader(io.TextIOWrapper(data, encoding="latin-1")):
            use = r["FIX_USE_CODE"].strip()
            if use == "VFR":
                continue
            point = r["FIX_ID"], float(r["LAT_DECIMAL"]), float(r["LONG_DECIMAL"])
            add(*point, r["COUNTRY_CODE"], "FAA", "Reporting point" if use == "RP" else "")
            if r["COUNTRY_CODE"] == "US":
                us.append(point)
    check("US FAA non-VFR", us)
    canada = list(canadian_fixes(dah))
    for code, lat, lon, province in canada:
        add(code, lat, lon, "CA", "DAH", f"Fix · {province}")
    check("Canadian DAH section 2.2", canada)
    with open(navaids, encoding="utf-8-sig", newline="") as data:
        for r in csv.DictReader(data):
            add(r["ident"], r["latitude_deg"], r["longitude_deg"], r["iso_country"], "OA", r["type"])
    with open(worldwide, encoding="utf-8-sig", newline="") as data:
        for r in csv.DictReader(data):
            add(r["IDENT"], r["LATITUDE"], r["LONGITUDE"], r["COUNTRY_CODE"], "GWA")
    points = list(fra_points(fra))
    for code, lat, lon, area, kind in points:
        add(code, lat, lon, area, "FRA", kind)
    check("EU FRA", points)
    return sorted(p for group in by_code.values() for p in group)


if __name__ == "__main__":
    index = build(*sys.argv[1:])
    counts = Counter(p[4] for p in index)
    if set(counts) != {"FAA", "DAH", "OA", "GWA", "FRA"}:
        raise ValueError(f"Check source files: {counts}")
    path = Path(__file__).resolve().parents[1] / "index.html"
    payload = json.dumps(index, separators=(",", ":")).encode()
    encoded = base64.b64encode(zlib.compress(payload, 9)).decode()
    html, count = re.subn(r'(?<=id="data-waypoints">)[^<]*', encoded, path.read_text(encoding="utf-8"))
    assert count == 1
    print(len(index), "locations:", dict(counts))
    path.write_text(html, encoding="utf-8")
