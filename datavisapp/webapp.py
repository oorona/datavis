# `app` is the WSGI entry point (gunicorn datavisapp.webapp:app); importing
# `views` is what registers the routes on it. Neither is unused.
from . import app, views  # noqa: F401
