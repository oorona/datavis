# Architecture

The application is a thin Flask shell around a single-page D3 visualization.
All rendering logic lives in the browser; the server does nothing but hand
over one HTML page and the static bundle.

```
datavis/
├── datavisapp/
│   ├── __init__.py            # creates the Flask app object
│   ├── webapp.py              # WSGI entry point; imports views to register routes
│   ├── views.py               # two routes, both rendering templates
│   ├── templates/
│   │   ├── layout.html        # the whole UI: chart div, scene tabs, year slider, legend, country picker
│   │   ├── home.html          # extends layout
│   │   └── about.html         # extends layout
│   └── static/
│       ├── javascripts/ds.js  # the entire visualization (~695 lines of D3)
│       ├── css/mapstyle.css   # layout and chart styling (imports style.css)
│       ├── css/style.css      # base rules
│       ├── introduction.html  # standalone project write-up
│       └── data/wditablearray.json  # the pre-baked WDI extract
├── Procfile                   # web: gunicorn datavisapp.webapp:app
├── run.sh / rundebug.sh
└── requirements.txt
```

## Server side

`datavisapp/__init__.py` constructs the `Flask` object. `views.py` imports it
and attaches `/` and `/about/`. `webapp.py` re-exports `app` and imports
`views` purely for its route-registration side effect — that is the module
gunicorn and `FLASK_APP` point at. The import looks unused to a linter and is
marked `# noqa: F401` for that reason.

There is no database, session, form handling, or API layer. `Flask-WTF` is
listed in `requirements.txt` but nothing imports it.

## Data format

`wditablearray.json` is a flat array of 1,085 records, one per
(country × indicator) pair:

```json
{
  "Years":  ["", "", 16.24, 17.49, ...],   // 16 slots, 2000–2015; "" = missing
  "CCode":  "AFG",
  "CName":  "Afghanistan",
  "IGroup": "Low income",
  "Region": "South Asia",
  "SCode":  "SH.XPD.CHEX.PC.CD",
  "SName":  "Current health expenditure per capita (current US$)"
}
```

The shape is deliberately normalized and abbreviated: one row per series
instead of one row per country-year-indicator, and short keys, to keep the
payload small enough to ship as a single static file. Sparse or unreliable
years before 2000 were dropped at extract time.

## Client side (`ds.js`)

### Load and reshape

`d3.json("/static/data/wditablearray.json")` fires on script load, then
`transformData()` folds the flat array into a `Map` keyed by country code.
Each value is a small positional array — code, name, income group, region, a
completeness flag, and a nested `Map` of indicator code to that country's
16-year series. A scene switch is therefore a map lookup per country rather
than a scan of 1,085 records. The completeness flag is set false as soon as
any year in any of the country's series is empty, which is how aggregates
and sparse reporters get held out of the drawn set.

`getData(year, setX, setY)` projects that structure into the `curData` array
of plottable points for the current frame.

### Drawing and transitions

`drawData(year, setX, setY, customDur)` is the single render path — every
control funnels back through it:

- `updateXAxis()` / `updateYAxis()` rebuild the scales and axes for the
  active indicator pair. Scales are cached in a `scales` map so the domain
  stays stable across years and points move rather than rescale under the
  reader.
- `colorDef()` resolves a point's fill from the active legend mode using one
  of three ordinal scales — `countryColorScale` (`d3.schemeCategory10`),
  `incomeColorScale` (World Bank income groups), `regionColorScale`
  (geographic regions).
- Selected countries render at radius 12 with a three-letter code label;
  everything else at radius 7.

Three transition durations encode intent: 5000 ms for a scene change
(`durationSet`), 200 ms for a year step (`durationYear`), and 300 ms for a
selection change (`durationSelect`).

### Narrative layer

`titleMap` and `commentsMap` hold the per-scene heading and the written
interpretation. `updateTitle()` and `updateComments()` swap them whenever
`transitionData()` moves to a new indicator, so the prose and the marks
change together.

### Interaction wiring

The controls in `layout.html` call into `ds.js` directly through inline
handlers:

| Control | Handler |
|---|---|
| Scene tabs 1–4 | `transitionData(curSetX, <indicatorCode>)` |
| Year slider | `drawData(this.value, curSetX, curSetY)` |
| Legend dropdown | `updateLegend(value)` |
| Country dropdown | `selectCountry(code)` |
| Clear button | `clearCountySelection()` |

Module state (`curYear`, `curSetX`, `curSetY`, `curColor`,
`selectCountries`) lives in top-level variables, which is what lets any
control re-render from the current frame without re-deriving the others.
