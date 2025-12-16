// Simple state management
let state = {
    view: 'search',
    history: []
};

// Clear chat on load to prevent stale state issues
document.addEventListener('DOMContentLoaded', () => {
    const messagesContainer = document.getElementById('chat-messages');
    if (messagesContainer) {
        messagesContainer.innerHTML = '';
        addMessage('Hello! I am your SHL Assistant. How can I help you today?', 'system');
    }
});
function switchView(viewName) {
    state.view = viewName;
    document.querySelectorAll('.view').forEach(el => el.classList.remove('active'));
    document.getElementById(`view-${viewName}`).classList.add('active');
    
    document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
    document.getElementById(`nav-${viewName}`).classList.add('active');
}

// Search Functionality
const searchInput = document.getElementById('product-search');
const searchBtn = document.getElementById('btn-search');
const resultsArea = document.getElementById('search-results');

async function performSearch() {
    const query = searchInput.value.trim();
    if (!query) return;
    
    resultsArea.innerHTML = '<div class="empty-state"><p>Searching...</p></div>';
    
    try {
        const response = await fetch('http://localhost:8000/api/search', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query })
        });
        
        const data = await response.json();
        renderResults(data.results);
    } catch (error) {
        console.error('Search error:', error);
        resultsArea.innerHTML = '<div class="empty-state" style="color: #ef4444"><p>Connection error. Is the backend running?</p></div>';
    }
}

function renderResults(results) {
    if (!results || results.length === 0) {
        resultsArea.innerHTML = '<div class="empty-state"><p>No results found.</p></div>';
        return;
    }
    
    resultsArea.innerHTML = results.map(item => `
        <div class="result-card">
            <p>${item.content}</p>
            <a href="${item.url}" target="_blank" class="result-url">
                <i class="fa-solid fa-external-link-alt"></i> View Product
            </a>
        </div>
    `).join('');
}

searchBtn.addEventListener('click', performSearch);
searchInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') performSearch();
});

// Chat Functionality
const chatInput = document.getElementById('chat-input');
const sendBtn = document.getElementById('btn-send');
const messagesContainer = document.getElementById('chat-messages');

async function sendMessage() {
    const text = chatInput.value.trim();
    if (!text) return;
    
    addMessage(text, 'user');
    chatInput.value = '';
    
    // Loading state
    const loadingId = addMessage('Thinking...', 'system', true);
    
    try {
        const response = await fetch('http://localhost:8000/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query: text })
        });
        
        const data = await response.json();
        removeMessage(loadingId);
        
        // Format answer with markdown-ish link detection could affect this, but for now plain text
        // Note: The backend returns markdown, we might want to parse it or just display nicely
        // For now, let's just display text
        let finalHtml = data.answer.replace(/\n/g, '<br>');
        
        addMessage(finalHtml, 'system');
        
    } catch (error) {
        removeMessage(loadingId);
        addMessage('Sorry, I encountered a connection error.', 'system');
    }
}

function addMessage(text, type, isLoading = false) {
    const id = Date.now();
    const div = document.createElement('div');
    div.className = `message ${type} ${isLoading ? 'loading' : ''}`;
    div.id = `msg-${id}`;
    div.innerHTML = `<div class="message-content">${text}</div>`;
    messagesContainer.appendChild(div);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    return id;
}

function removeMessage(id) {
    const el = document.getElementById(`msg-${id}`);
    if (el) el.remove();
}

sendBtn.addEventListener('click', sendMessage);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

