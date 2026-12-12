from flask import Flask, render_template, request, jsonify
from modules.trie import Trie
from modules.max_heap import top_k_suggestions
from modules.search_history import SearchHistory
import json
from pathlib import Path

app = Flask(__name__)
trie = Trie()
history = SearchHistory()
DATA_FILE = Path(__file__).parent / "data" / "words.json"

def load_words():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        words = json.load(file)
    for item in words:
        trie.insert(item["word"], item["frequency"])

load_words()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/suggest")
def suggest():
    prefix = request.args.get("q", "").strip().lower()
    user_id = request.args.get("user_id", "guest").strip() or "guest"
    if not prefix:
        return jsonify({"suggestions": [], "searched_prefix": ""})

    matches = trie.search_prefix(prefix)
    ranked = top_k_suggestions(matches, k=5)

    # Add a small personalization boost to words searched recently by this user.
    recent = set(history.get_recent(user_id))
    ranked.sort(key=lambda item: (item["word"] in recent, item["frequency"]), reverse=True)
    history.add_search(user_id, prefix)

    return jsonify({
        "suggestions": ranked[:5],
        "searched_prefix": prefix,
        "recent_searches": history.get_recent(user_id)
    })

@app.route("/history")
def get_history():
    user_id = request.args.get("user_id", "guest").strip() or "guest"
    return jsonify({"recent_searches": history.get_recent(user_id)})

if __name__ == "__main__":
    app.run(debug=True)
