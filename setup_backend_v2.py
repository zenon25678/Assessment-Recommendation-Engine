import os
import json

rag_engine_code = r'''import os
import json

try:
    import chromadb
    from chromadb.utils import embedding_functions
    from openai import OpenAI
    HAS_DEPS = True
except ImportError:
    print("Warning: Missing dependencies (chromadb/openai). Running in MOCK mode.")
    HAS_DEPS = False

class RAGEngine:
    def __init__(self, data_path="backend/data/shl_catalog.json"):
        self.data_path = data_path
        self.mock_data = []
        
        if HAS_DEPS:
            self.client = chromadb.Client()
            api_key = os.environ.get("OPENAI_API_KEY")
            if not api_key:
                 print("Warning: OPENAI_API_KEY not found. RAG will fail.")
                 self.openai_client = None
            else:
                self.openai_client = OpenAI(api_key=api_key)
                self.embedding_fn = embedding_functions.OpenAIEmbeddingFunction(
                    api_key=api_key,
                    model_name="text-embedding-3-small"
                )
                self.collection = self.client.create_collection(
                    name="shl_products",
                    embedding_function=self.embedding_fn,
                    get_or_create=True
                )
                self._load_and_index()
        else:
            self._load_mock_data()

    def _load_mock_data(self):
        if os.path.exists(self.data_path):
            with open(self.data_path, "r", encoding="utf-8") as f:
                self.mock_data = json.load(f)

    def _load_and_index(self):
        if not os.path.exists(self.data_path):
            return

        with open(self.data_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        ids = []
        documents = []
        metadatas = []
        
        for idx, item in enumerate(data):
            doc_text = item.get("Query", "")
            url = item.get("Assessment_url", "")
            if doc_text and url:
                ids.append(str(idx))
                documents.append(doc_text)
                metadatas.append({"url": url})

        if documents and self.collection.count() == 0:
            self.collection.add(ids=ids, documents=documents, metadatas=metadatas)

    def search(self, query, k=3):
        if HAS_DEPS and hasattr(self, "collection") and self.collection:
            return self.collection.query(query_texts=[query], n_results=k)
        else:
            # Mock search: simple keyword matching
            results = []
            q_lower = query.lower()
            if not self.mock_data: self._load_mock_data()
            
            for item in self.mock_data:
                if q_lower in item.get("Query", "").lower():
                    results.append(item)
            
            # Formatting to look like chroma result
            # Cap at k
            results = results[:k]
            # Ensure we have something
            if not results and self.mock_data:
                 results = self.mock_data[:k] # Fallback to first items

            docs = [r.get("Query") for r in results]
            metas = [{"url": r.get("Assessment_url")} for r in results]
            return {"documents": [docs], "metadatas": [metas]}

    def generate_response(self, query, search_results):
        if HAS_DEPS and hasattr(self, "openai_client") and self.openai_client:
            docs = search_results["documents"][0]
            metas = search_results["metadatas"][0]
            # avoid f-string complexity in this generator script
            context_str = ""
            for d, m in zip(docs, metas):
                context_str += f"Scenario: {d}\nUrl: {m['url']}\n\n"
            
            try:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": "Recommend SHL products based on context."},
                        {"role": "user", "content": f"Context:\n{context_str}\n\nQuery: {query}"}
                    ]
                )
                return response.choices[0].message.content
            except Exception as e:
                return f"Error generating AI response: {e}"
        
        return "I found some products that might match your needs (AI response unavailable without dependencies or API Key)."
'''

with open("backend/rag_engine.py", "w", encoding="utf-8") as f:
    f.write(rag_engine_code)

print("Backend updated to be resilient.")
