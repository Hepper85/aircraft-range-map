<div align="center">

# Aircraft Range Map

Compare eight aircraft and explore routes with waypoints, landings and fuel stops on an offline globe.

**[Open the map](https://hepper85.github.io/aircraft-range-map/)** · [Offline download](https://github.com/Hepper85/aircraft-range-map/archive/refs/heads/main.zip) · [Route planner](#route-planner) · [Aircraft](#aircraft)

![Daher TBM 960 and Pilatus PC-12 compared on a flight from Esbjerg to Copenhagen via the automatically selected NAVDA and DOBEL waypoints.](docs/aircraft-range-map.webp)

</div>

## Quick start

Unzip the [download](https://github.com/Hepper85/aircraft-range-map/archive/refs/heads/main.zip) and open **`index.html`** in a browser. The file includes the map, terrain, aircraft data, 48,062 airports and airfields, and 7,342 cities. It works offline without an account, API key or build step.

1. **Pick a departure.** Click the globe or search by city, airport, ICAO or IATA code, or coordinates.
2. **Choose an aircraft.** Adjust the available load and cruise settings. On a phone, open **Settings** first.
3. **Compare ranges.** The solid outline belongs to the first aircraft. Long dashes show the second aircraft’s range. The smaller time rings apply to the first aircraft.
4. **Plan a route.** Turn on **Waypoints**, select **Plan route** and enter a destination or two airport codes such as `EKEB EKCH`. [Try automatic waypoints from Esbjerg to Copenhagen](https://hepper85.github.io/aircraft-range-map/?route=EKEB+EKCH).
5. **Copy the trip.** Select **Copy route** beside the total distance to paste a route brief into notes, a manuscript or an AI assistant.

## Route planner

### Copy or export a route

**Copy route** copies the current plan in one click, even with the itinerary collapsed. The arrow beside it opens a preview. Choose a format, then **Copy** or **Save file**:

- **Route brief** (`.txt`): aircraft and load, cruise speed, reserve, range check, comparison if enabled, and an ordered timeline with coordinates, distances, initial true courses and runway details.
- **Route only** (`.txt`): a single line such as `EKEB → NAVDA → DOBEL → EKCH`.
- **JSON** (`.json`): structured data including the full sequence of events, coordinates, distances in NM and km, and airborne minutes. Unavailable times are `null`.

The timeline distinguishes flyovers, landings and suggested fuel stops. Round trips include the return in reverse order with new courses. `T+01:15` means 75 minutes in the air since departure. Add ground time separately. The map only copies or downloads locally. If clipboard access is blocked, copy the selected text from the preview.

### Waypoints and landings

- **Auto waypoints** follows the **Waypoints** map switch by default. Change the checkbox in the destination search or itinerary to control routing independently for that trip. Turn it off to remove only automatic flyovers. Pasting an explicit sequence such as `EKEB ABINO ODDON EKCH` keeps that exact route unless you turn auto routing on.
- **How fixes are chosen:** The planner looks for real, named fixes and navaids near the great-circle track between consecutive required points. It favors five-letter fixes, even spacing and small detours. It adds up to 16 fixes per segment, limits the added distance to 3%, and flies direct across gaps or on segments shorter than 12 NM. The itinerary shows the number of automatic fixes and extra distance. These estimates do not follow or validate published airways, procedures or airspace restrictions.
- **Add waypoint** inserts a flyover before the destination. Enter a waypoint or navaid identifier, multiple codes such as `ABINO ODDON`, or a custom position such as `WP1 55.40, 8.20`. Flyovers do not reset range. When a code has several matches, check the positions and select one. A sequence with missing or ambiguous codes is rejected as a whole.
- **Waypoint density** in the globe menu controls label spacing only. Automatic routing searches the full offline index regardless of zoom. Zoom in to separate crowded markers, or uncheck **Route waypoint markers** to hide them. **Choose on map** temporarily shows nearby fixes unless you have set the map switch yourself.
- **Drag a route line** to insert a waypoint. Drag a turquoise diamond to move it. Dropping on a named fix uses its position; dropping elsewhere creates a custom coordinate.
- **Add stop** inserts a landing. Open the leg count to edit, reorder or remove points. Each segment shows its distance, initial true course (°T) and estimated flight time. An entire flight between landings counts as one leg.

### Range and fuel

Choose **Trip type** and **Extra fuel reserve** in the aircraft panel. On a phone, open **Settings**.

| Trip type | Map outline | Route check |
| --- | --- | --- |
| **One way** (default) | Range after reserve | Each leg is checked separately, assuming refueling at every stop. |
| **Round trip** | Half the range after reserve | Fly back via the same stops in reverse order, without refueling. The summary includes both directions. |

**Extra fuel reserve** defaults to **Off**. Choose **30, 45 or 60 minutes** to subtract the equivalent distance at each aircraft’s estimated cruise speed. This is an approximation, in addition to reserves already included by the manufacturer. It applies once per one-way leg or once for the whole round trip. It requires a cruise speed and is unavailable in Citation Ferry mode.

For example, a **1,000 NM** range at **300 kt** with **30 minutes** of extra reserve leaves **850 NM** one way or **425 NM** each way without refueling.

**Try it:** Leave the departure at Esbjerg (`EKEB`), choose **Vision Jet**, select **Plan route** and enter `KJFK`. The direct leg exceeds the aircraft’s range. Select **Fuel stops** to see a possible chain of shorter legs.

- **Runways** filters airport searches, map labels and suggested stops. Set a minimum length in feet or meters and a surface. Both criteria must match the same runway. Physical length is not the available landing distance.
- **Fuel stops** keeps manual stops and waypoints in order and looks for scheduled-service airports on each one-way leg beyond the adjusted range. It then recalculates automatic flyovers between stops and drops optional detours as needed to stay within range. It uses paved runways by default, prioritizes fewer stops and rejects proposed detours above 50%. Run it again after changing aircraft, reserve or filters. In round-trip mode, existing stops are retained without refueling and new suggestions are disabled.
- **Fit route** closes the itinerary and frames the route. Red dashes mark legs beyond the first aircraft’s range or, on a round trip, where the cumulative outbound distance exceeds the return radius. Time rings show outbound time. Total time excludes ground stops.

> **Fuel availability is unverified.** Suggestions are based on distance, scheduled service and runway data. They do not confirm fuel, airport access or operational suitability.

## Aircraft

| Manufacturer | Models | Range inputs |
| --- | --- | --- |
| Pilatus | PC-12 · PC-24 | Passengers, cargo and cruise profile |
| Daher | TBM 960 | Three cruise profiles at FL310 with a 45-minute reserve included |
| Cessna | Citation CJ3 Gen3 · CJ4 Gen3 | Total occupants at high-speed cruise, or ferry range |
| Embraer | Phenom 100EX · 300EV | Fixed reference loads; adjustable speed for time estimates |
| Cirrus | G3 Vision Jet (SF50) | 1,275 NM maximum range at 55% power; adjustable speed for time estimates |
| Custom | Your own aircraft | Range and optional cruise speed |

The Vision Jet’s maximum cruise speed of 317 kt and its maximum range describe different power settings. The speed slider changes flight times and the extra reserve estimate, not the published range.

### Daher TBM 960

| Cruise profile | True airspeed | One-way range |
| --- | ---: | ---: |
| Long range (default) | 252 kt | 1,730 NM |
| Recommended | 290 kt | 1,585 NM |
| High speed | 326 kt | 1,440 NM |

[Daher’s figures](https://www.tbm.aero/page/tbm960) assume full fuel, one pilot, maximum takeoff weight, standard conditions and no wind at 31,000 ft. All three profiles already include a 45-minute reserve. **Extra fuel reserve** subtracts an additional allowance at the selected speed. The aircraft’s maximum of 330 kt is quoted at 28,000 ft.

Select **TBM 960** and turn on **Compare** to see it alongside the PC-12. The selected TBM profile also applies when it is the second aircraft.

## Map views

Use the **globe button** to change projections, toggle shaded relief or show the coordinate grid.

| View | Best for |
| --- | --- |
| **Globe** · default | Rotating the Earth to explore destinations across a hemisphere |
| **Stereographic** | Preserving local angles and shapes |
| **Equidistant** | Reading distances from the map center in every direction |

All three views use the same great-circle calculations. The map switches to the equidistant view when a route or range extends beyond the selected view.

**Keyboard:** `/` search · `+` / `−` zoom · arrow keys pan · `Home` recenter · `Esc` close

## Data and assumptions

Range figures come from Pilatus, [Daher](https://www.tbm.aero/page/tbm960), Textron Aviation, Embraer and [Cirrus](https://cirrusaircraft.com/aircraft/vision-jet/). Geography and terrain come from [Natural Earth](https://www.naturalearthdata.com/) and [World Atlas](https://github.com/topojson/world-atlas). Open **About the calculations** in the app for the sources, assumptions and third-party licenses.

The [OurAirports](https://ourairports.com/data/) runway snapshot includes 35,906 runways at 30,429 airports. Airports without matching data are omitted when filtering. To refresh the embedded index, download `airports.csv` and `runways.csv` from OurAirports and run `python3 tools/update_runways.py airports.csv runways.csv`. The script uses the Python standard library. The map itself runs entirely in the browser.

### Waypoint coverage

The offline index contains **127,228 positions**, including radio navaids and reporting points. Coverage checks match an identifier and a position within 1 NM:

- **United States:** 68,734 of 68,734 US-coded records in FAA NASR FIX excluding VFR-coded entries, including 46,743 waypoints. [Try the GEORGETOWN reporting point](https://hepper85.github.io/aircraft-range-map/?route=KIAD+GEORGETOWN+KBWI).
- **Canada:** 507 of 507 intersections and fixes in section 2.2 of the Designated Airspace Handbook. This list covers fixes used to designate airspace, not all Canadian IFR waypoints. [Try Toronto to Montréal via KIVUN, TESUK, TALEB, MIVOK and MITIG](https://hepper85.github.io/aircraft-range-map/?route=CYYZ+KIVUN+TESUK+TALEB+MIVOK+MITIG+CYUL).
- **EU Free Route Airspace:** 5,411 of 5,411 positions in the [EUROCONTROL AIRAC 2612 list](https://www.eurocontrol.int/sites/default/files/2026-10/eurocontrol-airac-2612-fra-points-26-nov-2026.xlsx) associated with at least one EU airspace identifier. The check excludes withdrawn rows and counts each distinct code and coordinate pair once. Nearby variants can match a single map entry. FRA points are a subset of IFR points.
- **Denmark:** 237 of 250 (94.8%) IFR significant points in [Naviair ENR 4.4, section 1](https://aim.naviair.dk/media/files/rrti13uyaia/EK_ENR_4_4_en.pdf) in the December 22, 2026 check.

| Source | Snapshot | Positions retained |
| --- | --- | ---: |
| [FAA NASR FIX](https://nfdc.faa.gov/webContent/28DaySub/extra/26_Nov_2026_FIX_CSV.zip) including cross-border records, excluding VFR-coded fixes | Nov 26, 2026 | 69,410 |
| [Transport Canada, Designated Airspace Handbook](https://www.navcanada.ca/en/dah20261029.pdf), TP 1820E, issue 324, section 2.2 | Oct 29, 2026 | 420 |
| [OurAirports navaids](https://ourairports.com/data/) | Dec 22, 2026 | 10,632 |
| [Global Aviation Waypoints](https://github.com/FayyazAK/Global-Aviation-Waypoints/tree/09f69d391125a04141a850a6c034b64b42ca023c) by Fayyaz Ali Khan, derived from OpenNav | Dec 2024 | 44,668 |
| [© EUROCONTROL FRA](https://www.eurocontrol.int/publication/free-route-airspace-fra-points-list-ecac-area), additional positions in EU airspaces | Nov 26, 2026 | 2,098 |

The Canadian handbook is published by NAV CANADA. © 2026 His Majesty the King in Right of Canada. This non-commercial extract of an official Government of Canada work is reproduced independently, without government affiliation or endorsement. The FAA source already includes 87 of the 507 positions.

To rebuild the embedded index, install `pypdf` for PDF extraction (`python3 -m pip install pypdf==6.21.4`) and run `python3 tools/update_waypoints.py fix.zip dah20261029.pdf navaids.csv global_aviation_waypoints.csv fra.xlsx`. The script merges nearby positions with the same identifier, preferring sources in table order. Check the source dates, DAH page boundaries and coverage when refreshing the snapshot. No Python packages are needed to open the map.

The index is not a current global AIRAC database. Lines connect points by great-circle segments; the map does not check ATS airways, procedures, airspace restrictions or NOTAMs.

> **For reference only.** The map does not account for actual weather, routing or runway suitability. Do not use it for flight planning or navigation.
