from flask import Flask, request, jsonify, redirect

app = Flask(__name__)

db = {}  # in-memory dictionary

@app.route('/')
def home():
    url = request.args.get('url')
    name = request.args.get('name')

    if not url or not name:
        return jsonify({"error": "Both 'url' and 'name' are required"}), 400

    if name in db and db[name] != url:
        return jsonify({"error": "Alias already taken"}), 409

    db[name] = url
    base = request.host_url.rstrip('/')
    return jsonify({"shorted_url": f"{base}/{name}"})


@app.route('/<alias>')
def redirect_url(alias):
    if alias in db:
        return redirect(db[alias])
    return jsonify({"error": "Alias not found"}), 404
