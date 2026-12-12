class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0
        self.word = None


class Trie:
    """Trie for efficient prefix-based word retrieval."""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency=1):
        word = word.lower().strip()
        if not word:
            return
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end = True
        node.word = word
        node.frequency += int(frequency)

    def search_prefix(self, prefix):
        prefix = prefix.lower().strip()
        if not prefix:
            return []
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._collect(node, results)
        return results

    def _collect(self, node, results):
        if node.is_end:
            results.append({"word": node.word, "frequency": node.frequency})
        for child in node.children.values():
            self._collect(child, results)
