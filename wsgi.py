"""Entry point for a real web server (used when the site is hosted online):

    gunicorn wsgi:app        (Railway, Render)
    wsgi:app                 (Vercel, set in pyproject.toml)

`python app.py` is still the way to run it on your own computer.

If the site cannot start (wrong database address, missing SECRET_KEY, Atlas not letting the host in...)
every page shows the reason in plain text, instead of the host's empty "500" error page.
"""
import os
import time
import traceback

from pymongo.errors import PyMongoError

from app import create_app


def build_app():
    """create_app(), trying a few times when the database does not answer yet.

    On a host, the website and its database often start at the same moment and the database is a little slower.
    Only connection problems are retried. A settings mistake (missing SECRET_KEY...) fails at once and is shown below.
    """
    tries = max(1, int(os.getenv("STARTUP_TRIES", "4")))
    for attempt in range(1, tries + 1):
        try:
            return create_app()
        except PyMongoError as e:
            if attempt == tries:
                raise
            print(f"database not ready (attempt {attempt}/{tries}): {type(e).__name__}. Trying again in 3 seconds...", flush=True)
            time.sleep(3)


try:
    app = build_app()
except Exception as e:  # noqa: BLE001 - we want to show *any* start-up problem
    traceback.print_exc()  # the full details also go to the host's log
    from flask import Flask, jsonify

    _reason = f"{type(e).__name__}: {e}"[:400]
    app = Flask(__name__)

    @app.route("/", defaults={"path": ""})
    @app.route("/<path:path>")
    def start_failed(path):
        return jsonify(error="The site could not start.", reason=_reason), 500
