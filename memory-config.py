# backend/memory/vector_store.py
"""
Pinecone Vector Store - Agent memory retention
"""

from typing import List, Dict, Any, Optional
from pinecone import Pinecone, ServerlessSpec
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
import logging
import os

logger = logging.getLogger(__name__)


class PineconeMemoryStore:
    """
    Vector database for contextual memory retention across agent sessions
    """
    
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        self.index_name = "agentic-ai-memory"
        self.pc = None
        self.vector_store = None
    
    async def initialize(self):
        """Initialize Pinecone connection"""
        try:
            self.pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
            
            # Create index if doesn't exist
            if self.index_name not in self.pc.list_indexes().names():
                self.pc.create_index(
                    name=self.index_name,
                    dimension=1536,  # text-embedding-3-small dimension
                    metric="cosine",
                    spec=ServerlessSpec(
                        cloud="aws",
                        region="us-east-1"
                    )
                )
                logger.info(f"Created Pinecone index: {self.index_name}")
            
            index = self.pc.Index(self.index_name)
            self.vector_store = PineconeVectorStore(
                index=index,
                embedding=self.embeddings,
                text_key="content"
            )
            
            logger.info("Pinecone memory store initialized")
            
        except Exception as e:
            logger.error(f"Failed to initialize Pinecone: {str(e)}")
            raise
    
    async def store(
        self,
        content: str,
        session_id: str,
        metadata: Optional[Dict[str, Any]] = None
    ):
        """Store content in vector database"""
        try:
            enhanced_metadata = {
                "session_id": session_id,
                **(metadata or {})
            }
            
            await self.vector_store.aadd_texts(
                texts=[content],
                metadatas=[enhanced_metadata]
            )
            
            logger.info(f"Stored content for session: {session_id}")
            
        except Exception as e:
            logger.error(f"Failed to store content: {str(e)}")
            raise
    
    async def search(
        self,
        query: str,
        session_id: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """Search for relevant context from memory"""
        try:
            results = await self.vector_store.asimilarity_search_with_score(
                query=query,
                k=top_k,
                filter={"session_id": session_id}
            )
            
            formatted_results = [
                {
                    "content": doc.page_content,
                    "score": score,
                    "metadata": doc.metadata
                }
                for doc, score in results
            ]
            
            logger.info(f"Retrieved {len(formatted_results)} results for query")
            return formatted_results
            
        except Exception as e:
            logger.error(f"Search failed: {str(e)}")
            return []
    
    async def close(self):
        """Cleanup resources"""
        logger.info("Closing Pinecone connection")


# backend/config.py
"""
Configuration settings
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # API Keys
    OPENAI_API_KEY: str
    PINECONE_API_KEY: str
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    # Models
    LLM_MODEL: str = "gpt-4"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # Pinecone
    PINECONE_INDEX: str = "agentic-ai-memory"
    PINECONE_ENVIRONMENT: str = "us-east-1"
    
    # Performance
    MAX_RETRIES: int = 3
    TIMEOUT_SECONDS: int = 300
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
