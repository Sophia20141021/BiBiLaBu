import os
from pathlib import Path

from flask import Flask, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("DATA_DIR", BASE_DIR / "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__, static_folder=None)


@app.get("/healthz")
def healthz():
    return "ok", 200


@app.get("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/vendor/<path:filename>")
def vendor(filename):
    return send_from_directory(BASE_DIR / "vendor", filename)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
