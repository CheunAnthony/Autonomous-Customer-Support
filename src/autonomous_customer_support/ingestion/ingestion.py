import json
from pathlib import Path
from dotenv import load_dotenv
from typing import List, Dict
import chromadb
from chromadb.config import Settings
from autonomous_customer_support.utils.central_logging import setup_logging,get_logger
from autonomous_customer_support.config import CHROMA_DB_PATH, OPENAI_API_KEY
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import OpenAI




DATASET_PATH = Path("./data/data.jsonl")

setup_logging()
logger = get_logger("ingestion")

load_dotenv(override=True)

if  OPENAI_API_KEY:
    logger.info("Openai api key has been set")
else:
    message = "Missing Openai api key"
    logger.error(message)
    raise ValueError(message)


def load_jsonl(file_path: Path):
    docs = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            docs.append(json.loads(line))
    return docs

def embed_texts(client: OpenAI, texts: List[str]) -> List[List[float]]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    return [item.embedding for item in response.data]


def ingest():
    if not DATASET_PATH.exists():
        message = f"Dataset not found: {DATASET_PATH}"
        logger.error(message)
        raise FileNotFoundError(message)

    docs = load_jsonl(DATASET_PATH)
    logger.info(f"Loaded {len(docs)} base documents.")

    # Splitter (chunking)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=50
    )

    # OpenAI client
    openai_client = OpenAI(api_key=OPENAI_API_KEY)

    # ChromaDB
    chroma_client = chromadb.PersistentClient(
        path=CHROMA_DB_PATH,
        settings=Settings(anonymized_telemetry=False)
    )

    collection = chroma_client.get_or_create_collection(
        name="bell_faqs"
    )

    chunk_ids = []
    chunk_texts = []
    chunk_metadatas = []

    for doc in docs:
        doc_id = doc["id"]
        text = doc["text"]

        chunks = splitter.split_text(text)

        for i, chunk in enumerate(chunks):
            chunk_ids.append(f"{doc_id}_chunk_{i}")
            chunk_texts.append(chunk)
            chunk_metadatas.append({
                "doc_id": doc_id,
                "category": doc.get("category", "unknown"),
                "service": doc.get("service", "unknown"),
                "language": doc.get("language", "en")
            })


    # Embed chunks in batches
    batch_size = 50
    all_embeddings = []

    for i in range(0, len(chunk_texts), batch_size):
        batch = chunk_texts[i:i + batch_size]
        batch_embeddings = embed_texts(openai_client, batch)
        all_embeddings.extend(batch_embeddings)

    collection.add(
        ids=chunk_ids,
        documents=chunk_texts,
        metadatas=chunk_metadatas,
        embeddings=all_embeddings
    )

    logger.info("✅ Ingestion completed successfully.")

if __name__ == "__main__":
    ingest()