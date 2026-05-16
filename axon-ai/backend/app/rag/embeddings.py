from langchain_community.embeddings import OllamaEmbeddings
from app.config import settings

def get_embeddings():
    """
    Returns the Ollama embeddings model.
    Ensure 'nomic-embed-text' or the chosen model is pulled in the local Ollama instance.
    """
    return OllamaEmbeddings(
        model="nomic-embed-text",
        base_url=settings.ollama_base_url
    )
