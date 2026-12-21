# serve.py — local development launcher.
# app.py now serves index.html and the 9 allow-listed *.jpg sprite files itself
# (safe static routes, used by Render.com / gunicorn), so this file only starts
# the development server: python serve.py  →  http://127.0.0.1:5000
from app import app

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
