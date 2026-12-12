import heapq

def top_k_suggestions(words, k=5):
    """
    Return up to k highest-frequency words using a heap.
    The negative frequency turns Python's min-heap into a max-heap.
    """
    heap = [(-item["frequency"], item["word"]) for item in words]
    heapq.heapify(heap)
    results = []
    for _ in range(min(k, len(heap))):
        frequency, word = heapq.heappop(heap)
        results.append({"word": word, "frequency": -frequency})
    return results
