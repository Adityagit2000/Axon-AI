from app.rag.embeddings import get_embeddings
from app.database import supabase
from typing import List, Dict, Any
import json

class VectorStore:
    def __init__(self):
        self.embeddings = get_embeddings()

    def add_document(self, content: str, metadata: Dict[str, Any] = None):
        """
        Embeds the content and stores it in the Supabase 'documents' table.
        """
        if metadata is None:
            metadata = {}
            
        vector = self.embeddings.embed_query(content)
        
        # Insert into supabase
        response = supabase.table("documents").insert({
            "content": content,
            "metadata": metadata,
            "embedding": vector
        }).execute()
        return response.data

    def search(self, query: str, limit: int = 3) -> List[Dict[str, Any]]:
        """
        Embeds the query and performs a similarity search using pgvector.
        Requires a match_documents function in Supabase.
        """
        vector = self.embeddings.embed_query(query)
        
        # We assume you will create a matching function in supabase:
        # CREATE OR REPLACE FUNCTION match_documents (query_embedding vector(3072), match_threshold float, match_count int) ...
        # For simplicity without a custom function, we might just fetch and compute,
        # but supabase RPC is best.
        
        response = supabase.rpc(
            "match_documents",
            {
                "query_embedding": vector,
                "match_threshold": 0.5,
                "match_count": limit
            }
        ).execute()
        
        return response.data

vector_store = VectorStore()
