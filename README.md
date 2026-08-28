# datavis — Health Parameters Comparison Tool

An interactive narrative visualization that asks whether the world's most
expensive health care system buys the outcomes it costs. It plots health
spending per capita against four health outcomes for 217 World Bank country and aggregate codes across
2000–2015, and lets you play the years forward to watch countries move.

Built as the final project for **CS 498: Data Visualization** (University of
Illinois). The data comes from the World Bank's **World Development
Indicators (WDI)** database.

## The argument it makes

The United States spends more per capita on health care than any other
country, and has done so for the entire period covered. The visualization
walks through four scenes that test what that money returns:

1. **Life expectancy vs. cost** — the top of the curve is flat. Japan reaches
   a higher life expectancy for a fraction of the spend, and low-income
   countries like Rwanda improve sharply without large budgets.
2. **Infant mortality vs. cost** — Singapore and the Czech Republic post
   lower infant death rates than the US; Liberia closes ground fast.
3. **Neonatal mortality vs. cost** — the same shape, with Estonia and
   Belarus below the US and Pakistan an outlier on the high side.
4. **Out-of-pocket expense vs. cost** — the US and Switzerland, both
   insurance-based systems, cost individuals the most directly; France and
   subsidised systems like Qatar show what a national scheme does to the
   personal share.

## What you can do with it

- **Step through the four scenes** with the numbered tabs; the axes,
  scales, title, and narrative commentary re-fit to each dataset.
- **Scrub the year** from 2000 to 2015 on a slider and watch points animate
  along their trajectories.
- **Recolor the field** by World Bank income group or by geographic region.
- **Follow specific countries** — pick them from a dropdown to pin them with
  a three-letter code label and a larger marker, or clear the selection.
- **Inspect any point** via a tooltip with the country and both values.

Each scene ships with a written interpretation rather than leaving the
reader to infer one, which is what makes it a *narrative* visualization
rather than a plain scatter plot explorer.

## Indicators used

| Code | Indicator |
|---|---|
| `SH.XPD.CHEX.PC.CD` | Current health expenditure per capita (current US$) — the shared X axis |
| `SP.DYN.LE00.IN` | Life expectancy at birth |
| `SP.DYN.IMRT.IN` | Infant mortality rate (under 1 year) |
| `SH.DYN.NMRT` | Neonatal mortality rate (under 28 days) |
| `SH.XPD.OOPC.PC.CD` | Out-of-pocket health expenditure per capita |

## Tech stack

- **D3.js v5** for every scale, axis, transition, legend, and mark — no
  charting library sits in between.
- **Flask** serving the page and the static bundle; **gunicorn** in front of
  it for deployment, with a `Procfile` for Heroku-style platforms.
- **A single pre-baked JSON dataset** (1,085 country × indicator records,
  each holding a 16-element year array) rather than a live API call, so the
  visualization loads in one request and scrubs without network latency.
  The WDI extract was reshaped with shell tooling at authoring time.

## Documentation

- [Installation and running](docs/INSTALLATION.md)
- [Architecture](docs/ARCHITECTURE.md)
