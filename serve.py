# serve.py — local development wrapper (safe static serving; app.py is untouched)
# Serves ONLY index.html, audio/* (if you add your own clips) and root image
# files. Everything else — app.py, config.json, serve.py, data/*, dotfiles —
# returns 404.
from flask import abort, send_from_directory
from app import app


@app.get("/")
def home():
    return send_from_directory(".", "index.html")


@app.get("/<path:path>")
def asset(path):
    if path == "index.html":
        return send_from_directory(".", path)
    if path.startswith("audio/") and ".." not in path:
        return send_from_directory(".", path)
    if "/" not in path and path.lower().endswith((".jpg", ".jpeg", ".png")):
        return send_from_directory(".", path)
    abort(404)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
