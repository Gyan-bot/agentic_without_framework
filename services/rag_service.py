from typing import List


# 🔹 Simple in-memory knowledge base
DOCUMENTS = [
    "Elon Musk is the CEO of Tesla.",
    "Tesla is an electric vehicle company.",
    "Python is a programming language.",
    "OpenAI develops large language models.",
]


def simple_retriever(query: str, top_k: int = 2) -> List[str]:
    """
    Very simple keyword-based retriever.
    Returns top_k most relevant documents.
    """
    query = query.lower()
    
    scored_docs = []
    
    for doc in DOCUMENTS:
        score = sum(word in doc.lower() for word in query.split())
        scored_docs.append((score, doc))
    
    # Sort by score descending
    scored_docs.sort(reverse=True, key=lambda x: x[0])
    
    # Return top_k docs with score > 0
    return [doc for score, doc in scored_docs if score > 0][:top_k]


def build_context(query: str) -> str:
    """
    Builds context string from retrieved documents.
    """
    docs = simple_retriever(query)
    
    if not docs:
        return ""
    
    context = "\n".join(docs)
    
    return f"CONTEXT:\n{context}\n"