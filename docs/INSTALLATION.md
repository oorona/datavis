# Installation

## Requirements

- Python 3.8 or newer
- An internet connection at page load — D3 v5 is pulled from
  `https://d3js.org/d3.v5.js` rather than vendored

## Setup

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` pins nothing beyond the three direct dependencies:
`Flask`, `Flask-WTF`, and `gunicorn`.

## Run in development

```sh
./rundebug.sh
```

which is just:

```sh
export FLASK_APP=datavisapp.webapp
python -m flask run
```

Serves on <http://127.0.0.1:5000>. Add `--debug` for reloading.

## Run with gunicorn

```sh
./run.sh
```

Binds `0.0.0.0:8000` by default. Override with the `BIND` environment
variable:

```sh
BIND=127.0.0.1:9000 ./run.sh
```

## Deploy to a Heroku-style platform

The `Procfile` declares the web process:

```
web: gunicorn datavisapp.webapp:app
```

No environment variables, database, or API keys are required — the dataset
is committed as a static asset.

## Routes

| Route | Serves |
|---|---|
| `/` | The visualization |
| `/about/` | The same layout (the template's content block is unused) |
| `/static/introduction.html` | The written project write-up, opened by the "About the Visualization" button |
