from typing import List, Dict, Optional
import chromadb
from chromadb.config import Settings
from autonomous_customer_support.config import CHROMA_DB_PATH


class KnowledgeBaseTool:

    """
    Knowledge Base Tool (RAG Retriever)

    Assumes your ingestion stored chunks in ChromaDB collection: bell_faqs
    with metadata fields:
      - doc_id
      - category
      - service
      - language 
      """

    def __init__(self,collection_name:str="bell_faqs"):
        self.client = chromadb.PersistentClient(
            path=CHROMA_DB_PATH,
            setting=Settings(anonymized_telemetry=False)
        )

        self.collection = self.client.get_or_create_collection(collection_name)
    

    def detect_language(self, text: str) -> str:
        """
        Very simple language detector.
        For production: replace with fastText or langdetect.
        """
        french_markers = ["bonjour", "facture", "internet", "annuler", "itinérance", "service", "problème"]
        text_lower = text.lower()

        score = sum(1 for w in french_markers if w in text_lower)
        return "fr" if score >= 2 else "en"
    
    def guess_service(self, text: str) -> str:
        """
        Guess Bell service based on keywords.
        Returns: mobility, internet, tv, home_phone, general
        """
        t = text.lower()

        if any(k in t for k in ["wifi", "modem", "fibe", "internet", "router", "home hub"]):
            return "internet"

        if any(k in t for k in ["mobile", "cell", "data", "roaming", "sim", "5g", "lte", "plan"]):
            return "mobility"

        if any(k in t for k in ["tv", "receiver", "remote", "channels", "bell tv", "fibe tv"]):
            return "tv"

        if any(k in t for k in ["home phone", "landline", "voicemail", "call forwarding"]):
            return "home_phone"

        return "general"
    
    def _format_results(self, results: Dict) -> List[Dict]:
        """
        Convert ChromaDB response into a clean structure.
        """
        
        formatted = []

        if not results or "documents" not in results:
            return formatted

        docs = results["documents"][0]
        ids = results["ids"][0]
        metadatas = results.get("metadatas", [[]])[0]

        for i in range(len(docs)):
            metadata = metadatas[i] if metadatas and i < len(metadatas) else {}

            formatted.append({
                "chunk_id": ids[i],
                "doc_id": metadata.get("doc_id", ids[i]),
                "category": metadata.get("category", "unknown"),
                "service": metadata.get("service", "unknown"),
                "language": metadata.get("language", "unknown"),
                "content": docs[i]
            })

        return formatted

    def search(
        self,
        query: str,
        top_k: int = 5,
        language: Optional[str] = None,
        service: Optional[str] = None,
        category: Optional[str] = None
    ) -> List[Dict]:
        """
        Hybrid metadata-based retrieval.
        If filters return no results, fallback to global search.
        """
        if language is None:
            language = self.detect_language(query)

        if service is None:
            service = self.guess_service(query)

        where_filter = {}

        if language:
            where_filter["language"] = language

        if service and service != "general":
            where_filter["service"] = service

        if category:
            where_filter["category"] = category

        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=top_k,
                where=where_filter if where_filter else None
            )

            docs = self._format_results(results)

            if len(docs) > 0:
                return docs

        except Exception as e:
            print(f"[KB WARNING] Filtered query failed: {e}")

        
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )

        return self._format_results(results)
    

    def build_context_block(self, sources: List[Dict]) -> str:
        """
        Builds a clean RAG context block that your agents can cite.
        """
        if not sources:
            return "NO_SOURCES_FOUND"

        block = "\n\n".join([
            f"[SOURCE: {s['doc_id']} | service={s['service']} | category={s['category']} | lang={s['language']}]\n{s['content']}"
            for s in sources
        ])

        return block
