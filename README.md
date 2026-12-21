<div align="center">

# Aircraft Range Map

Compare six aircraft on an interactive globe and see which destinations are within reach.

**[Download the offline map](https://github.com/Hepper85/aircraft-range-map/archive/refs/heads/main.zip)** · [Quick start](#quick-start) · [Aircraft](#aircraft) · [Map views](#map-views)

![Range comparison from Esbjerg: the Pilatus PC-24 reaches 2,123 NM and the PC-12 reaches 1,850 NM in the selected configuration.](docs/aircraft-range-map.webp)

</div>

## Quick start

Unzip the [download](https://github.com/Hepper85/aircraft-range-map/archive/refs/heads/main.zip) and open **`index.html`** in a browser. The file includes the map, terrain, aircraft data, 48,062 airports and airfields, and 7,342 cities. It works offline without an account, API key or build step.

1. **Pick a departure.** Click the globe or search by city, airport, ICAO or IATA code, or coordinates.
2. **Choose an aircraft.** Adjust the available load and cruise settings. On a phone, open **Settings** first.
3. **Compare ranges.** The solid outline belongs to the first aircraft. Long dashes show the second aircraft’s range. The smaller time rings apply to the first aircraft.
4. **Measure a route.** Select **Measure distance** and enter a destination to see the great-circle distance and range margin.

**Try it:** Leave the departure at Esbjerg (`EKEB`), select the PC-24 and turn on **Compare**. Add four passengers and watch the two outlines move. Then measure the route to Reykjavik (`BIRK`).

## Aircraft

| Manufacturer | Models | Range inputs |
| --- | --- | --- |
| Pilatus | PC-12 · PC-24 | Passengers, cargo and cruise profile |
| Cessna | Citation CJ3 Gen3 · CJ4 Gen3 | Total occupants at high-speed cruise, or ferry range |
| Embraer | Phenom 100EX · 300EV | Fixed reference loads; adjustable speed for time estimates |
| Custom | Your own aircraft | Range and optional cruise speed |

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

Range figures come from Pilatus, Textron Aviation and Embraer. Geography and terrain come from [Natural Earth](https://www.naturalearthdata.com/) and [World Atlas](https://github.com/topojson/world-atlas); airport data comes from [OurAirports](https://ourairports.com/data/). Open **About the calculations** in the app for the source links, assumptions and third-party licenses.

> **For reference only.** The map does not account for actual weather, routing or runway suitability. Do not use it for flight planning or navigation.
