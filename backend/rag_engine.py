import os
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    import chromadb
    from chromadb.utils import embedding_functions
    from huggingface_hub import InferenceClient
    from sentence_transformers import SentenceTransformer
    HAS_DEPS = True
except ImportError as e:
    logger.warning(f"Missing dependencies: {e}. Running in MOCK mode.")
    HAS_DEPS = False

class RAGEngine:
    def __init__(self, data_path="backend/data/shl_catalog.json"):
        self.data_path = data_path
        self.mock_data = []
        self.collection = None
        self.hf_client = None
        self.has_deps = HAS_DEPS
        
        # Check if running from app main or test
        if not os.path.exists(self.data_path) and os.path.exists("data/shl_catalog.json"):
            self.data_path = "data/shl_catalog.json"

        if self.has_deps:
            try:
                self.chroma_client = chromadb.Client()
                
                # Check for HF Token - prioritizing HUGGINGFACEHUB_API_TOKEN
                self.hf_token = os.environ.get("HUGGINGFACEHUB_API_TOKEN") or os.environ.get("HF_TOKEN")
                if not self.hf_token:
                     logger.warning("HUGGINGFACEHUB_API_TOKEN not found. RAG generation will fail.")
                else:
                    self.hf_client = InferenceClient(token=self.hf_token)

                # Initialize Sentence Transformer for Embeddings
                logger.info("Initializing SentenceTransformer...")
                # We use the built-in Chroma embedding function for Sentence Transformers
                # This automatically downloads the model if needed
                self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

                self.collection = self.chroma_client.create_collection(
                    name="shl_products",
                    embedding_function=self.embedding_fn,
                    get_or_create=True
                )
                self._load_and_index()
                
            except Exception as e:
                logger.error(f"Failed to initialize ChromaDB/HF: {e}")
                self.has_deps = False
                self._load_mock_data()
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
        
        # Check if empty (count == 0) to avoid re-indexing every restart
        if self.collection.count() > 0:
             return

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

        if documents:
            logger.info(f"Indexing {len(documents)} documents...")
            self.collection.add(ids=ids, documents=documents, metadatas=metadatas)

    def search(self, query, k=3):
        if self.has_deps and self.collection:
            return self.collection.query(query_texts=[query], n_results=k)
        else:
            return self._mock_search(query, k)

    def _mock_search(self, query, k=3):
        results = []
        q_lower = query.lower()
        if not self.mock_data: self._load_mock_data()
        
        for item in self.mock_data:
            if q_lower in item.get("Query", "").lower():
                results.append(item)
        
        results = results[:k]
        if not results and self.mock_data:
                results = self.mock_data[:k] 

        docs = [r.get("Query") for r in results]
        metas = [{"url": r.get("Assessment_url")} for r in results]
        return {"documents": [docs], "metadatas": [metas]}

    def generate_response(self, query, search_results):
        if self.has_deps and self.hf_client:
            docs = search_results["documents"][0]
            metas = search_results["metadatas"][0]
            
            # Prepare context, but we will label it clearly so the model knows it''s reference material
            context_str = ""
            for d, m in zip(docs, metas):
                context_str += f"- Product Scenario: {d}\n  Link: {m['url']}\n"
            
            # Detailed System Prompt to "train" the behavior
            system_prompt = (
                "You are an expert, helpful AI Assistant for SHL, a leader in talent assessment. "
                "You have access to a specific 'Product Context' containing SHL assessments. "
                "\n\n"
                "YOUR INSTRUCTIONS:\n"
                "1. **Analyze the User Query**.\n"
                "2. **Check the Product Context**: Does it contain information relevant to the query?\n"
                "3. **If YES (Relevant Context)**: Answer using the Context to recommend specific SHL products.\n"
                "4. **If NO (Unrelated/Generic)**: Answer naturally and warmly using your general knowledge. **DO NOT** mention that you are ignoring the context or that the query is unrelated. Just answer the user''s question directly (e.g., if they say ''Hi'', just say ''Hello! How can I help you today?'').\n"
                "5. **Be Concise**: Keep answers short and professional."
            )

            # User message combines context and query
            user_content = f"Product Context:\n{context_str}\n\nUser Query: {query}"

            try:
                # Using chat_completion with system prompt for better instruction following
                response = self.hf_client.chat_completion(
                    model="HuggingFaceH4/zephyr-7b-beta", 
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_content}
                    ],
                    max_tokens=400,
                    temperature=0.4
                )
                return response.choices[0].message.content
            except Exception as e:
                return f"Error generating AI response: {e}"
        
        return "I found some products that might match your needs (Simulated Response due to missing Token or Deps)."
