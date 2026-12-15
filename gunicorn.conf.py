"""Settings for gunicorn, the web server used on Railway and Render.

gunicorn reads this file by itself when it starts in this folder, so the settings apply no matter which exact
start command the host uses (Procfile, railpack.json, or the host's own detection).
"""
import os

# Railway tells the app which port to listen on through the PORT variable. 0.0.0.0 = reachable from outside the container.
bind = f"0.0.0.0:{os.getenv('PORT', '8000')}"
workers = int(os.getenv("WEB_CONCURRENCY", "2"))  # 2 copies of the app, each handling 4 requests at once
threads = 4
timeout = 120  # seconds a worker may stay silent; start-up can wait for the database for a while
accesslog = "-"  # write the request log to the console, where Railway shows it
errorlog = "-"
if os.path.isdir("/dev/shm"):
    worker_tmp_dir = "/dev/shm"  # keeps gunicorn's heartbeat files in memory (recommended inside containers)
