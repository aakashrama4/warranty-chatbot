const HISTORY_KEY = "warranty-chat-history";
const QUERY_CACHE_KEY = "warranty-query-cache";
const MAX_HISTORY_ITEMS = 8;

function safeParse(json, fallback) {
    try {
        return JSON.parse(json) || fallback;
    } catch (error) {
        return fallback;
    }
}

function getStoredHistory() {
    return safeParse(localStorage.getItem(HISTORY_KEY), []);
}

function saveHistory(history) {
    localStorage.setItem(HISTORY_KEY, JSON.stringify(history));
    renderHistoryList();
}

function getCachedQueryResult(query) {
    const cache = safeParse(localStorage.getItem(QUERY_CACHE_KEY), {});
    return cache[query.toLowerCase()] || null;
}

function setCachedQueryResult(query, payload) {
    const cache = safeParse(localStorage.getItem(QUERY_CACHE_KEY), {});
    cache[query.toLowerCase()] = payload;
    localStorage.setItem(QUERY_CACHE_KEY, JSON.stringify(cache));
}

function renderHistoryList() {
    const historyList = document.getElementById("historyList");
    if (!historyList) return;

    const entries = getStoredHistory();
    historyList.innerHTML = "";

    if (!entries.length) {
        const emptyState = document.createElement("div");
        emptyState.className = "history-item muted-history";
        emptyState.textContent = "No recent chats yet";
        historyList.appendChild(emptyState);
        return;
    }

    entries.slice(0, MAX_HISTORY_ITEMS).forEach((entry) => {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "history-item";
        button.textContent = entry.title || "Recent session";
        button.addEventListener("click", () => {
            const input = document.getElementById("userInput");
            input.value = entry.title || "";
            input.focus();
        });
        historyList.appendChild(button);
    });
}

function addChatToHistory(prompt, answer, chart) {
    const history = getStoredHistory();
    const entry = {
        title: prompt,
        answer,
        timestamp: new Date().toISOString()
    };

    const filtered = history.filter((item) => item.title !== prompt || item.timestamp !== entry.timestamp);
    filtered.unshift(entry);
    saveHistory(filtered.slice(0, MAX_HISTORY_ITEMS));
}

function resetChatSession() {
    const chatBox = document.getElementById("chatBox");
    if (!chatBox) return;

    chatBox.innerHTML = `
        <div class="welcome-card">
            <div class="welcome-icon">✦</div>
            <div>
                <h3>Welcome back</h3>
                <p>Ask anything about warranty trends, dealer performance, or failing part categories.</p>
            </div>
        </div>
    `;
    const input = document.getElementById("userInput");
    if (input) input.value = "";
    chatBox.scrollTop = 0;
}

function setQuestion(button) {
    const input = document.getElementById("userInput");
    input.value = button.innerText.trim();
    input.focus();
}

function appendUserMessage(text) {
    const chatBox = document.getElementById("chatBox");
    if (!chatBox) return;

    const wrapper = document.createElement("div");
    wrapper.className = "message user-message";
    wrapper.textContent = text;
    chatBox.appendChild(wrapper);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function appendLoadingMessage() {
    const chatBox = document.getElementById("chatBox");
    if (!chatBox) return null;

    const loadingId = "loading-" + Date.now();
    const wrapper = document.createElement("div");
    wrapper.className = "message bot-message";
    wrapper.id = loadingId;
    wrapper.innerHTML = '<div class="loading-dots" aria-label="Loading"><span></span><span></span><span></span></div>';
    chatBox.appendChild(wrapper);
    chatBox.scrollTop = chatBox.scrollHeight;
    return loadingId;
}

function normalizeChart(chart) {
    if (!chart) return null;
    if (typeof chart === "string") {
        return chart.trim() ? chart : null;
    }
    if (chart && typeof chart === "object" && Array.isArray(chart.data)) {
        return chart;
    }
    return null;
}

function renderBotResponse(answer, chartData) {
    const chatBox = document.getElementById("chatBox");
    if (!chatBox) return;

    const botDiv = document.createElement("div");
    botDiv.className = "message bot-message";

    if (answer) {
        const answerDiv = document.createElement("div");
        answerDiv.innerHTML = marked.parse(answer);
        botDiv.appendChild(answerDiv);
    }

    const chart = normalizeChart(chartData);
    if (chart && typeof chart === "object") {
        const chartDiv = document.createElement("div");
        chartDiv.className = "chart-container";
        botDiv.appendChild(chartDiv);

        if (typeof Plotly !== "undefined") {
            Plotly.newPlot(chartDiv, chart.data || [], chart.layout || {}, {
                responsive: true,
                displaylogo: false
            });
        }
    } else if (typeof chart === "string") {
        const chartDiv = document.createElement("div");
        chartDiv.className = "chart-container";
        chartDiv.innerHTML = chart;
        botDiv.appendChild(chartDiv);

        const scripts = chartDiv.getElementsByTagName("script");
        Array.from(scripts).forEach((script) => {
            const newScript = document.createElement("script");
            newScript.text = script.text;
            document.body.appendChild(newScript);
            script.remove();
        });
    }

    chatBox.appendChild(botDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function renderStoredHistory() {
    const history = getStoredHistory();
    if (!history.length) {
        return;
    }

    const chatBox = document.getElementById("chatBox");
    const welcomeCard = chatBox.querySelector(".welcome-card");
    if (welcomeCard) {
        welcomeCard.remove();
    }

    history.slice(0, MAX_HISTORY_ITEMS).forEach((entry) => {
        appendUserMessage(entry.title);
        renderBotResponse(entry.answer, null);
    });
}

async function sendQuery() {
    const input = document.getElementById("userInput");
    const query = input.value.trim();

    if (!query) {
        input.focus();
        return;
    }

    const cached = getCachedQueryResult(query);
    if (cached) {
        const chatBox = document.getElementById("chatBox");
        const welcomeCard = chatBox.querySelector(".welcome-card");
        if (welcomeCard) {
            welcomeCard.remove();
        }
        appendUserMessage(query);
        renderBotResponse(cached.answer, cached.chart);
        addChatToHistory(query, cached.answer, cached.chart);
        renderHistoryList();
        input.value = "";
        return;
    }

    const chatBox = document.getElementById("chatBox");
    const welcomeCard = chatBox.querySelector(".welcome-card");
    if (welcomeCard) {
        welcomeCard.remove();
    }

    appendUserMessage(query);
    input.value = "";

    const loadingId = appendLoadingMessage();

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query })
        });

        const data = await response.json();
        if (document.getElementById(loadingId)) {
            document.getElementById(loadingId).remove();
        }

        renderBotResponse(data.answer, data.chart);
        addChatToHistory(query, data.answer, data.chart);
        setCachedQueryResult(query, { answer: data.answer, chart: data.chart });
        renderHistoryList();
    } catch (error) {
        if (document.getElementById(loadingId)) {
            document.getElementById(loadingId).remove();
        }
        renderBotResponse("### Request failed\n\n- The dashboard could not reach the analysis service.\n- Please try again in a moment.", null);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    renderHistoryList();
    renderStoredHistory();

    const sendButton = document.getElementById("sendButton");
    if (sendButton) {
        sendButton.addEventListener("click", sendQuery);
    }

    const input = document.getElementById("userInput");
    if (input) {
        input.addEventListener("keydown", (event) => {
            if (event.key === "Enter") {
                sendQuery();
            }
        });
    }

    const clearHistoryBtn = document.getElementById("clearHistoryBtn");
    if (clearHistoryBtn) {
        clearHistoryBtn.addEventListener("click", () => {
            localStorage.removeItem(HISTORY_KEY);
            localStorage.removeItem(QUERY_CACHE_KEY);
            resetChatSession();
            renderHistoryList();
        });
    }

    const newChatBtn = document.getElementById("newChatBtn");
    if (newChatBtn) {
        newChatBtn.addEventListener("click", () => {
            resetChatSession();
        });
    }
});
