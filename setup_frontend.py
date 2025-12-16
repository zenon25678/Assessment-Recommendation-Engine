import os

html_code = r'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SHL Product Intelligence</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body>
    <div class="app-container">
        <aside class="sidebar">
            <div class="brand">
                <div class="logo-icon"><i class="fa-solid fa-brain"></i></div>
                <span class="brand-name">SHL<span class="highlight">.ai</span></span>
            </div>
            
            <nav class="main-nav">
                <button class="nav-item active" onclick="switchView('search')" id="nav-search">
                    <i class="fa-solid fa-magnifying-glass"></i>
                    <span>Search</span>
                </button>
                <button class="nav-item" onclick="switchView('chat')" id="nav-chat">
                    <i class="fa-solid fa-message"></i>
                    <span>Assistant</span>
                </button>
            </nav>
        </aside>

        <main class="main-content">
            <section id="view-search" class="view active">
                <header class="view-header">
                    <h1>Product Intelligence</h1>
                    <p>Find the perfect assessment tools for your talent needs.</p>
                </header>

                <div class="search-container">
                    <div class="search-box">
                        <i class="fa-solid fa-magnifying-glass search-icon"></i>
                        <input type="text" id="product-search" placeholder="Describe the role or skill..." autocomplete="off">
                        <button id="btn-search" class="primary-btn">Search</button>
                    </div>
                </div>

                <div class="results-area" id="search-results">
                    <div class="empty-state">
                        <h3>Ready to Explore</h3>
                        <p>Enter a job description to get AI-powered recommendations.</p>
                    </div>
                </div>
            </section>

            <section id="view-chat" class="view">
                <header class="view-header">
                    <h1>SHL Assistant</h1>
                    <p>Chat with our AI consultant.</p>
                </header>

                <div class="chat-interface">
                    <div class="chat-messages" id="chat-messages">
                        <div class="message system">
                            <div class="message-content">
                                <p>Hello! I'm your SHL AI Assistant. How can I help you today?</p>
                            </div>
                        </div>
                    </div>
                    <div class="chat-input-area">
                        <div class="input-wrapper">
                            <textarea id="chat-input" placeholder="Type your message..." rows="1"></textarea>
                            <button id="btn-send"><i class="fa-solid fa-paper-plane"></i></button>
                        </div>
                    </div>
                </div>
            </section>
        </main>
    </div>
    <script src="app.js"></script>
</body>
</html>'''

css_code = r'''
:root {
    --bg-dark: #0f172a;
    --bg-card: #1e293b;
    --text-primary: #f8fafc;
    --text-secondary: #94a3b8;
    --accent: #3b82f6;
    --accent-glow: rgba(59, 130, 246, 0.5);
    --border: #334155;
}

* { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Inter', sans-serif; }
body { background: var(--bg-dark); color: var(--text-primary); height: 100vh; overflow: hidden; }

.app-container { display: flex; height: 100%; }

/* Sidebar */
.sidebar { width: 260px; background: var(--bg-card); border-right: 1px solid var(--border); display: flex; flex-direction: column; padding: 20px; }
.brand { display: flex; align-items: center; gap: 12px; margin-bottom: 40px; }
.logo-icon { width: 32px; height: 32px; background: var(--accent); border-radius: 8px; display: flex; align-items: center; justify-content: center; }
.brand-name { font-family: 'Outfit', sans-serif; font-weight: 700; font-size: 1.2rem; }
.highlight { color: var(--accent); }

.nav-item { display: flex; align-items: center; gap: 12px; padding: 12px; width: 100%; background: none; border: none; color: var(--text-secondary); cursor: pointer; border-radius: 8px; transition: 0.2s; text-align: left; font-size: 0.95rem; }
.nav-item:hover, .nav-item.active { background: rgba(59, 130, 246, 0.1); color: var(--accent); }
.nav-item i { width: 20px; }

/* Main Content */
.main-content { flex: 1; position: relative; overflow: hidden; }
.view { display: none; height: 100%; padding: 40px; overflow-y: auto; animation: fadeIn 0.3s ease; }
.view.active { display: block; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

.view-header { margin-bottom: 40px; text-align: center; }
.view-header h1 { font-family: 'Outfit', sans-serif; font-size: 2.5rem; margin-bottom: 10px; background: linear-gradient(to right, #fff, #94a3b8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.view-header p { color: var(--text-secondary); font-size: 1.1rem; }

/* Search */
.search-box { display: flex; align-items: center; background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 8px 16px; margin: 0 auto 40px; max-width: 600px; box-shadow: 0 4px 20px rgba(0,0,0,0.2); transition: 0.3s; }
.search-box:focus-within { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent-glow); }
.search-icon { color: var(--text-secondary); margin-right: 12px; }
.search-box input { flex: 1; background: none; border: none; color: white; font-size: 1rem; padding: 8px; outline: none; }
.primary-btn { background: var(--accent); color: white; border: none; padding: 10px 24px; border-radius: 8px; cursor: pointer; font-weight: 600; transition: 0.2s; }
.primary-btn:hover { filter: brightness(1.1); }

.results-area { max-width: 800px; margin: 0 auto; }
.empty-state { text-align: center; color: var(--text-secondary); padding: 40px; border: 1px dashed var(--border); border-radius: 12px; }

.result-card { background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 20px; margin-bottom: 16px; transition: 0.2s; }
.result-card:hover { transform: translateY(-2px); border-color: var(--accent); }
.result-url { display: inline-block; margin-top: 10px; color: var(--accent); text-decoration: none; font-size: 0.9rem; }
.result-url:hover { text-decoration: underline; }

/* Chat */
.chat-interface { max-width: 800px; margin: 0 auto; display: flex; flex-direction: column; height: calc(100vh - 200px); background: var(--bg-card); border-radius: 16px; border: 1px solid var(--border); overflow: hidden; }
.chat-messages { flex: 1; padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 16px; }
.message { display: flex; }
.message.system { justify-content: flex-start; }
.message.user { justify-content: flex-end; }
.message-content { max-width: 80%; padding: 12px 16px; border-radius: 12px; font-size: 0.95rem; line-height: 1.5; }
.message.system .message-content { background: #334155; color: white; border-bottom-left-radius: 2px; }
.message.user .message-content { background: var(--accent); color: white; border-bottom-right-radius: 2px; }

.chat-input-area { padding: 20px; background: rgba(15, 23, 42, 0.5); border-top: 1px solid var(--border); }
.input-wrapper { display: flex; gap: 10px; align-items: flex-end; background: var(--bg-dark); padding: 10px; border-radius: 12px; border: 1px solid var(--border); }
.input-wrapper textarea { flex: 1; background: none; border: none; color: white; resize: none; outline: none; font-size: 0.95rem; max-height: 100px; }
#btn-send { background: none; border: none; color: var(--accent); cursor: pointer; padding: 8px; transition: 0.2s; }
#btn-send:hover { color: white; }
'''

js_code = r'''
// Simple state management
let state = {
    view: 'search',
    history: []
};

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
'''

os.makedirs('frontend', exist_ok=True)

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

with open('frontend/styles.css', 'w', encoding='utf-8') as f:
    f.write(css_code)

with open('frontend/app.js', 'w', encoding='utf-8') as f:
    f.write(js_code)
    
print("Frontend created successfully.")
