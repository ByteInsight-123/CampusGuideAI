"""Document storage and search (the RAG retrieval part)."""
import hashlib
import io

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from pypdf import PdfReader

import config


def get_collection(embedding_function=None, path=None):
    client = chromadb.PersistentClient(path=str(path or config.DB_PATH))
    return client.get_or_create_collection(
        name=config.COLLECTION_NAME,
        embedding_function=embedding_function or DefaultEmbeddingFunction(),
    )


def split_text(text):
    """Overlapping chunks that start and end on whole words."""
    text = " ".join(text.split())
    start = 0
    while start < len(text):
        end = min(start + config.CHUNK_SIZE, len(text))
        if end < len(text):
            space = text.rfind(" ", start + config.CHUNK_SIZE // 2, end)
            if space != -1:
                end = space
        yield text[start:end].strip()
        if end == len(text):
            break
        start = end - config.CHUNK_OVERLAP
        space = text.find(" ", start, end)
        if space != -1:
            start = space + 1


def index_pdf(collection, name, data):
    """Add or replace a PDF. Returns (status, chunk_count)."""
    file_hash = hashlib.sha256(data).hexdigest()
    same = collection.get(where={"file_hash": file_hash}, include=["metadatas"])
    if same["ids"]:
        return "duplicate of " + same["metadatas"][0]["source"], 0

    chunks = {}  # id -> (text, metadata); a dict cannot hold duplicates
    seen = set()
    for page_number, page in enumerate(PdfReader(io.BytesIO(data)).pages, start=1):
        for chunk in split_text(page.extract_text() or ""):
            if chunk.lower() in seen:
                continue
            seen.add(chunk.lower())
            key = hashlib.sha256(f"{name}|{chunk}".encode()).hexdigest()
            chunks[key] = (chunk, {"source": name, "page": page_number, "file_hash": file_hash})
    if not chunks:
        return "empty", 0

    old_ids = set(collection.get(where={"source": name})["ids"])
    ids = list(chunks)
    for i in range(0, len(ids), 100):
        batch = ids[i:i + 100]
        collection.upsert(ids=batch,
                          documents=[chunks[k][0] for k in batch],
                          metadatas=[chunks[k][1] for k in batch])
    stale = list(old_ids - set(ids))
    if stale:
        collection.delete(ids=stale)
    return "added", len(ids)


def list_documents(collection):
    counts = {}
    for meta in collection.get(include=["metadatas"])["metadatas"]:
        name = (meta or {}).get("source", "Unknown")
        counts[name] = counts.get(name, 0) + 1
    return counts


def delete_document(collection, name):
    collection.delete(where={"source": name})


def search(collection, query, k=config.TOP_K):
    """Top k passages, with identical text removed."""
    total = collection.count()
    if not total:
        return []
    found = collection.query(query_texts=[query], n_results=min(k * 2, total))
    results, seen = [], set()
    for text, meta in zip(found["documents"][0], found["metadatas"][0]):
        key = " ".join(text.lower().split())
        if key in seen:
            continue
        seen.add(key)
        meta = meta or {}
        results.append({"text": text, "source": meta.get("source", "Unknown"),
                        "page": meta.get("page", "?")})
    return results[:k]
