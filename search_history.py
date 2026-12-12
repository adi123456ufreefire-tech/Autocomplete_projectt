from collections import defaultdict, deque

class SearchHistory:
    """Hash map: user ID -> recent searches."""

    def __init__(self, limit=8):
        self.limit = limit
        self.history = defaultdict(lambda: deque(maxlen=self.limit))

    def add_search(self, user_id, query):
        query = query.strip().lower()
        if query:
            searches = self.history[user_id]
            if not searches or searches[-1] != query:
                searches.append(query)

    def get_recent(self, user_id):
        return list(reversed(self.history[user_id]))
