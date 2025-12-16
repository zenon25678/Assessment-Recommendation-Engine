import os
from dotenv import load_dotenv

# Load from current directory or explicitly from root if needed
load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from rag_engine import RAGEngine

app = FastAPI(title='SHL RAG Tool')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

rag = None

@app.on_event('startup')
async def startup_event():
    global rag
    # Initialize RAG engine
    rag = RAGEngine(data_path='backend/data/shl_catalog.json')

class QueryRequest(BaseModel):
    query: str

@app.get('/api/health')
async def health():
    return {'status': 'ok'}

@app.post('/api/search')
async def search_endpoint(request: QueryRequest):
    if not rag or not rag.collection:
        raise HTTPException(status_code=503, detail='RAG Engine not ready')
    
    results = rag.search(request.query)
    formatted = []
    if results['documents']:
        for i in range(len(results['documents'][0])):
            formatted.append({
                'content': results['documents'][0][i],
                'url': results['metadatas'][0][i]['url']
            })
    return {'results': formatted}

@app.post('/api/chat')
async def chat_endpoint(request: QueryRequest):
    # Check for hf_client instead of openai_client
    if not rag or not rag.hf_client:
        # Fallback to just search if no HF Token
        if rag and rag.collection:
             search_res = rag.search(request.query)
             return {
                 'answer': 'I found some relevant assessments but cannot generate a full answer without a Hugging Face API Token. Please check the sources.',
                 'sources': [m['url'] for m in search_res['metadatas'][0]]
             }
        raise HTTPException(status_code=503, detail='RAG Engine not ready')
    
    search_res = rag.search(request.query)
    answer = rag.generate_response(request.query, search_res)
    
    return {
        'answer': answer,
        'sources': [m['url'] for m in search_res['metadatas'][0]]
    }

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
