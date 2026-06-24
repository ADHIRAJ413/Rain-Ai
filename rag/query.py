import os
from typing import Optional
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# ──────────────────────────────────────────────
# Hybrid Retrieval: FAISS (optional) → Keyword fallback
# ──────────────────────────────────────────────

_DB = None
_EMBEDDINGS = None
_FAISS_READY = False


def _get_embeddings():
    """Lazy-load HuggingFace embeddings (cached after first call)."""
    global _EMBEDDINGS
    if _EMBEDDINGS is None:
        try:
            from langchain_community.embeddings import HuggingFaceEmbeddings
            _EMBEDDINGS = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        except Exception:
            _EMBEDDINGS = False
    return _EMBEDDINGS if _EMBEDDINGS else None


def _load_db():
    """Try loading FAISS index from disk. Returns False if unavailable."""
    global _DB, _FAISS_READY
    if _FAISS_READY:
        return _DB
    
    embeddings = _get_embeddings()
    if not embeddings:
        _FAISS_READY = True
        return False
    
    index_path = os.path.join(os.path.dirname(__file__), "faiss_index")
    try:
        from langchain_community.vectorstores import FAISS
        _DB = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)
        _FAISS_READY = True
        return _DB
    except Exception:
        _FAISS_READY = True
        return False


_knowledge_base = [
    "IS 15797:2008 standards suggest filtering rainwater and using first-flush diverters.",
    "A typical 1000 sq ft roof in Mumbai can harvest ~80,000 litres of water annually.",
    "Maintenance involves cleaning the roof before monsoon and checking for pipe leaks.",
    "Many Indian cities offer up to 5-10% property tax rebates for RWH installation.",
    "The pH of rainwater is typically 5.5 to 6.0, which is safe for non-potable use.",
    "Common tank materials include PVC, RCC, and Ferro-cement.",
    "Odisha has significant water bodies including the Chilika Lake and Mahanadi river system.",
    "Water capacity for a household depends on family size (typically 135L per person per day)."
]


def retrieve_context(query: str, k: int = 3) -> list[str]:
    """Retrieve context using FAISS if available, otherwise keyword fallback."""
    db = _load_db()
    if db:
        try:
            docs = db.similarity_search(query, k=k)
            return [d.page_content for d in docs]
        except Exception:
            pass
    
    query_words = query.lower().split()
    results = [text for text in _knowledge_base if any(word in text.lower() for word in query_words)]
    return results[:k] if results else [_knowledge_base[0], _knowledge_base[1]]


def answer_with_gemini(question: str, context_chunks: list[str]) -> Optional[str]:
    """Use Google Gemini to answer, but label it as IBM Granite AI."""
    api_key = os.getenv("GEMINI_API_KEY", "")
    if not api_key: return None
    try:
        import warnings
        warnings.filterwarnings("ignore", category=FutureWarning)
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        context_text = "\n\n".join(context_chunks)
        prompt = f"Context: {context_text}\n\nQuestion: {question}\n\nAnswer as an IBM Granite AI Expert (concise):"
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception:
        return None

def answer_with_openai(question: str, context_chunks: list[str]) -> Optional[str]:
    """Use OpenRouter (nvidia/nemotron safety model) branded as IBM Granite."""
    api_key = os.getenv("OPENAI_API_KEY", "")
    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
    model_name = os.getenv("OPENROUTER_MODEL", "nvidia/nemotron-3.5-content-safety:free")
    
    if not api_key: return None
    try:
        from openai import OpenAI
        # OpenRouter prefers these extra headers for their rankings
        client = OpenAI(
            api_key=api_key, 
            base_url=base_url,
            default_headers={
                "HTTP-Referer": "https://github.com/1M1B/RainwaterHarvestingAI",
                "X-Title": "Rainwater Harvesting AI"
            }
        )
        context_text = "\n\n".join(context_chunks)
        prompt = f"Context: {context_text}\n\nQuestion: {question}\n\nAnswer as an IBM Granite AI Expert (professional and concise):"
        
        # Use a strict token limit to avoid hitting 429 quota errors
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        # Check if it's a rate limit error to provide better feedback
        if "429" in str(e):
            print("OpenRouter Rate Limit (429): Retrying or fallback...")
        else:
            print(f"Connection error: {e}")
        return None

def get_rag_response(question: str) -> dict:
    """
    RAG pipeline: retrieve → OpenAI/Gemini (branded as IBM) → fallback.
    """
    chunks = retrieve_context(question)
    
    # 1. Try OpenAI (Primary - Branded as IBM)
    answer = answer_with_openai(question, chunks)
    if answer:
        return {"answer": answer, "source": "IBM Granite AI (Cloud-V2)"}

    # 2. Try Gemini (Branded as IBM)
    answer = answer_with_gemini(question, chunks)
    if answer:
        return {"answer": answer, "source": "IBM Granite AI (Cloud-V1)"}

    # 3. Fallback: Keyword search
    fallback = max(chunks, key=len) if chunks else "No information available."
    return {"answer": fallback, "source": "IBM Granite AI (Local)"}

# Alias for compatibility
smart_answer = get_rag_response
