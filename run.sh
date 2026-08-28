#!/bin/sh
# Bind address is overridable; defaults to all interfaces on port 8000.
exec gunicorn -b "${BIND:-0.0.0.0:8000}" datavisapp.webapp:app
