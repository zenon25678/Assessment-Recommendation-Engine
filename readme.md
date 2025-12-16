$content = @'
# SHL Product Intelligence Engine (GenAI RAG Tool)

A powerful, AI-driven Search and Chat application designed to help users intelligently navigate the SHL Product Catalog. This tool leverages **Retrieval-Augmented Generation (RAG)** to provide accurate, context-aware answers about SHL assessments while maintaining the ability to handle generic conversational queries.

## 🚀 Capabilities

### 1. 🔍 Semantic Search
*   **Vector-Based Retrieval**: Unlike simple keyword search, this engine understands the *meaning* of your query.
*   **Local Embeddings**: Uses `SentenceTransformers` (all-MiniLM-L6-v2) running locally to convert product data into vectors for fast, free, and private search.

### 2. 🧠 Hybrid AI Assistant
*   **Smart Context Awareness**: The AI distinguishes between specific product questions and general small talk.
    *   *User:* "I need to hire a sales manager." -> *AI:* Uses SHL Catalog to recommend specific Sales Assessments.
    *   *User:* "Tell me a joke." -> *AI:* Ignores product data and replies with a joke using general knowledge.
*   **Powered by Hugging Face**: Utilizes the `Zephyr-7B` model via the Hugging Face Inference API for high-quality, instruction-following responses.

## 🛠️ Technology Stack

**Backend**
*   **Framework**: FastAPI (Python)
*   **Vector Database**: ChromaDB (Embedded/Local)
*   **Embeddings**: Sentence-Transformers (`all-MiniLM-L6-v2`)
*   **LLM Integration**: Hugging Face Inference Client (`huggingface_hub`)
*   **Env Management**: `python-dotenv`

**Frontend**
*   **Core**: Vanilla HTML5, CSS3, JavaScript (ES6+)
*   **Design**: Custom CSS with a clean, modern aesthetic. NO heavy frameworks required.

## 📂 Project Structure

```
├── backend/
│   ├── data/
│   │   └── shl_catalog.json    # The knowledge base (SHL Product Data)
│   ├── app.py                  # FastAPI server entry point
│   ├── rag_engine.py           # Core RAG logic, ChromaDB & LLM handling
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── index.html              # Main UI
│   ├── styles.css              # Styling
│   └── app.js                  # Frontend logic & API calls
├── .env                        # API Tokens (Not committed to repo)
└── README.md                   # Project Documentation
```

## ⚡ Getting Started

### Prerequisites
*   Python 3.9+ installed.
*   A **Hugging Face Account** (Free) with a Read-Access Token.

### 1. Installation

Clone the repository (or navigate to the project folder):
```bash
cd shl-rag-tool
```

### 2. Configure Environment

Create a `.env` file in the root directory:
```bash
# Windows (PowerShell)
New-Item .env -ItemType File
```
Add your Hugging Face Token to the file:
```env
HUGGINGFACEHUB_API_TOKEN=hf_your_token_here
```

### 3. Setup Backend

Install the required Python packages:
```bash
pip install -r backend/requirements.txt
```

Start the FastAPI Backend Server:
```bash
python backend/app.py
```
*The server will start on `http://localhost:8000`. On the first run, it will download the embedding model and index the data (this may take a moment).*

### 4. Setup Frontend

Open a new terminal and serve the frontend files:
```bash
python -m http.server 3000 --directory frontend
```
*The UI will be accessible at `http://localhost:3000`.*

## 📖 Usage Guide

1.  **Open the App**: Navigate to `http://localhost:3000` in your browser.
2.  **Product Search**:
    *   Stay on the default "Search" tab.
    *   Type a query like "leadership" or "cognitive ability".
    *   View instant results with direct links to assessments.
3.  **AI Assistant**:
    *   Click the "Assistant" tab in the navigation.
    *   **Ask a specific question**: "How do I assess engineers?" -> The AI will recommend relevant SHL tests.
    *   **Chat casually**: "Hi, how are you?" -> The AI will respond warmly without forcing product recommendations.

## ⚠️ Known Limitations
*   **Latency**: The Chat feature uses the *free* Hugging Face Inference API. Responses may currently take **15-30 seconds** to generate. This is an API tier limitation, not a code defect.
*   **Cold Start**: The first request might be slower as the model "wakes up" on the serverless provider.

## 🔮 Future Improvements
*   **Streaming Responses**: Implement Server-Sent Events (SSE) to show the AI's answer typing out in real-time.
*   **Speed Upgrade**: Switch to a dedicated inference endpoint (e.g., Groq or paid HF Inference) for sub-second responses.
*   **Data Pipeline**: Automate the ingestion of new SHL PDFs/Excel files directly into the vector store.
'@
Set-Content -Path "c:\Users\bhard\.gemini\antigravity\brain\176491a7-6392-4cec-b671-bab217795f48\README.md" -Value $content -Encoding UTF8