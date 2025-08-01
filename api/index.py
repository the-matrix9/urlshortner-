import json
import os
from flask import Flask, request, redirect, jsonify

app = Flask(__name__)
DB_FILE = os.path.join(os.path.dirname(__file__), '..', 'db.json')

def load_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, 'w') as f:
            json.dump({}, f)
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/')
def shorten():
    url = request.args.get('url')
    name = request.args.get('name')

    if not url or not name:
        return jsonify({"error": "Both 'url' and 'name' are required"}), 400

    db = load_db()

    if name in db and db[name] != url:
        return jsonify({"error": "Alias already taken"}), 409

    db[name] = url
    save_db(db)

    base = request.host_url.rstrip('/')
    return jsonify({"shorted_url": f"{base}/{name}"})

@app.route('/<alias>')
def redirect_url(alias):
    db = load_db()
    if alias in db:
        return redirect(db[alias])
    return jsonify({"error": "Alias not found"}), 404
