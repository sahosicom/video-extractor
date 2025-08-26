# app.py
from flask import Flask, request, jsonify
from yt_dlp import YoutubeDL
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/api/info", methods=["GET"])
def info():
    url = request.args.get("url")
    if not url:
        return jsonify({"error": "missing url parameter"}), 400

    ydl_opts = {"quiet": True, "no_warnings": True}
    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    formats = []
    for f in info.get("formats", []):
        # Sadece HTTP/HTTPS URL içeren formatları alıyoruz
        if f.get("url") and f.get("protocol","").startswith(("http","https","m3u8","https_dash")):
            formats.append({
                "format_id": f.get("format_id"),
                "ext": f.get("ext"),
                "format_note": f.get("format_note"),
                "height": f.get("height"),
                "tbr": f.get("tbr"),
                "filesize": f.get("filesize") or f.get("filesize_approx"),
                "url": f.get("url")
            })

    return jsonify({
        "title": info.get("title"),
        "id": info.get("id"),
        "formats": formats
    })

@app.route("/")
def index():
    return "Video extractor running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
