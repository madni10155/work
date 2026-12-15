"""Railway starts a Flask app it detects with `gunicorn main:app`. This file makes that name work.

The real app lives in app.py (and wsgi.py builds it for a web server). Nothing else to do here.
"""
from wsgi import app  # noqa: F401  (gunicorn looks for the name `app` in this file)
