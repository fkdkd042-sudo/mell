import os
import json
from flask import Flask, render_template, request, jsonify

# Настраиваем пути к папкам templates и static
app = Flask(__name__, 
            template_folder=os.path.abspath('templates'), 
            static_folder=os.path.abspath('static'))

# Загружаем базу мемов
with open("memes.json", "r", encoding="utf-8") as f:
    MEMES = json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/match", methods=["POST"])
def match():
    data = request.get_json() or {}
    text = (data.get("text") or "").strip().lower()
    
    if not text:
        return jsonify({"error": "empty"}), 400

    # Ищем мем по ключевым словам (корням)
    for meme in MEMES:
        for trigger in meme["triggers"]:
            if trigger.lower() in text:
                return jsonify({
                    "matched": True,
                    "id": meme["id"],
                    "file": meme["file"],
                    "label": meme.get("label", meme["id"]),
                    "reaction": meme.get("reaction"), 
                    "score": 1.0
                })

    # Если ничего не нашли
    return jsonify({"matched": False, "score": 0.0})

if __name__ == "__main__":
    # Render сам передает нужный порт через переменную окружения PORT
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
