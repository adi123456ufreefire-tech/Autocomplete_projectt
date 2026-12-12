# Smart Autocomplete Engine

A runnable autocomplete demo built with Python, Flask, a Trie, a max-heap, and a hash-map-based recent-search store.

## Features
- Trie insertion and prefix search.
- Max-heap ranking by word frequency; displays up to five matches.
- Hash map from User ID to recent searches.
- Browser interface updates as the user types.
- Sample word-frequency dataset in `data/words.json`.

## Requirements
- Python 3.9 or newer
- Internet is not required after Python and Flask are installed.

## Setup in VS Code (Windows)

1. Extract the ZIP file.
2. Open the extracted `SmartAutocompleteEngine` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   ```

5. Activate it:

   ```bash
   venv\\Scripts\\activate
   ```

6. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

7. Run the application:

   ```bash
   python app.py
   ```

8. Open this address in your browser:

   `http://127.0.0.1:5000`

## Try it
- Enter a User ID such as `student01`.
- Type `pro`, `app`, `data`, or `py`.
- Change the User ID to see a separate recent-search list.

## Project structure

```text
SmartAutocompleteEngine/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── words.json
├── modules/
│   ├── __init__.py
│   ├── trie.py
│   ├── max_heap.py
│   └── search_history.py
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Notes for the assignment
- The Trie retrieves all words sharing the entered prefix.
- The heap ranks those matches by frequency. Python's `heapq` is a min-heap, so negative frequencies are used to implement max-heap behavior.
- `SearchHistory` uses a dictionary (hash map) whose key is the User ID and whose value is a bounded deque of recent searches.
- This demo keeps history in memory; restarting the Flask server clears it. For a production system, use persistent storage such as SQLite or Redis.
- The sample dataset is illustrative. Add more `{ "word": "...", "frequency": number }` entries to `data/words.json` to expand it.
