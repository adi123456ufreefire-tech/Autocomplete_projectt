const searchInput = document.getElementById("searchInput");
const userIdInput = document.getElementById("userId");
const suggestionsList = document.getElementById("suggestions");
const historyList = document.getElementById("history");
const statusText = document.getElementById("status");
let debounceTimer;

async function loadSuggestions() {
  const query = searchInput.value.trim();
  const userId = userIdInput.value.trim() || "guest";
  if (!query) {
    suggestionsList.innerHTML = "";
    statusText.textContent = "Suggestions will appear as you type.";
    await loadHistory();
    return;
  }
  statusText.textContent = "Finding the best matches...";
  try {
    const response = await fetch(`/suggest?q=${encodeURIComponent(query)}&user_id=${encodeURIComponent(userId)}`);
    const data = await response.json();
    suggestionsList.innerHTML = "";
    if (!data.suggestions.length) {
      statusText.textContent = `No words found for "${query}".`;
    } else {
      statusText.textContent = `Top ${data.suggestions.length} suggestions for "${query}"`;
      data.suggestions.forEach(item => {
        const li = document.createElement("li");
        const word = document.createElement("strong");
        const frequency = document.createElement("span");
        word.textContent = item.word;
        frequency.className = "frequency";
        frequency.textContent = `Frequency: ${item.frequency}`;
        li.append(word, frequency);
        suggestionsList.appendChild(li);
      });
    }
    renderHistory(data.recent_searches || []);
  } catch (error) {
    statusText.textContent = "Could not connect to the server. Is Flask running?";
  }
}

async function loadHistory() {
  const userId = userIdInput.value.trim() || "guest";
  try {
    const response = await fetch(`/history?user_id=${encodeURIComponent(userId)}`);
    const data = await response.json();
    renderHistory(data.recent_searches || []);
  } catch (error) {
    renderHistory([]);
  }
}

function renderHistory(items) {
  historyList.innerHTML = "";
  if (!items.length) {
    const li = document.createElement("li");
    li.className = "muted";
    li.textContent = "No searches yet.";
    historyList.appendChild(li);
    return;
  }
  items.forEach(item => {
    const li = document.createElement("li");
    li.textContent = item;
    historyList.appendChild(li);
  });
}

searchInput.addEventListener("input", () => {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(loadSuggestions, 120);
});
userIdInput.addEventListener("change", () => {
  suggestionsList.innerHTML = "";
  loadHistory();
});
loadHistory();
