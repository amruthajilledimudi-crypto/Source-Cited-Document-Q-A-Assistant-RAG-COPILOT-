
import hashlib
from functools import lru_cache

import pymupdf
import chromadb
from sentence_transformers import SentenceTransformer


# ==========================================
# EMBEDDING MODEL
# ==========================================

@lru_cache(maxsize=1)
def get_embedding_model():

    print("Loading embedding model...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Embedding model loaded!")

    return model


# ==========================================
# CHROMADB CONFIGURATION
# ==========================================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}
)


# ==========================================
# TEXT CHUNKING
# ==========================================

def split_text(text, chunk_size=1000, overlap=150):

    chunks = []

    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks


# ==========================================
# PDF PROCESSING
# ==========================================

def process_pdf(file_name, pdf_bytes, session_id="default"):

    print(f"Processing PDF: {file_name}")

    if not pdf_bytes:
        raise ValueError("The uploaded PDF is empty.")

    file_hash = hashlib.sha256(pdf_bytes).hexdigest()

    try:

        pdf = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

    except Exception as e:

        raise ValueError(f"Unable to open PDF: {e}")

    documents = []
    metadatas = []
    ids = []

    try:

        for page_number, page in enumerate(pdf):

            text = page.get_text()

            if not text.strip():
                continue

            chunks = split_text(text)

            for chunk_number, chunk in enumerate(chunks):

                doc_id = hashlib.sha1(
                    (
                        session_id
                        + file_hash
                        + str(page_number)
                        + str(chunk_number)
                        + chunk
                    ).encode("utf-8")
                ).hexdigest()

                documents.append(chunk)

                metadatas.append({
                    "source": file_name,
                    "page": page_number + 1,
                    "session_id": session_id
                })

                ids.append(doc_id)

    finally:

        pdf.close()

    if not documents:

        raise ValueError(
            "No readable text found in this PDF. "
            "If it is scanned, OCR processing is required."
        )

    print(f"Extracted {len(documents)} chunks")

    # ======================================
    # GENERATE AND STORE EMBEDDINGS
    # ======================================

    model = get_embedding_model()

    batch_size = 32

    for start in range(0, len(documents), batch_size):

        end = start + batch_size

        batch_docs = documents[start:end]
        batch_ids = ids[start:end]
        batch_metadata = metadatas[start:end]

        embeddings = model.encode(
            batch_docs,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        collection.upsert(
            ids=batch_ids,
            documents=batch_docs,
            metadatas=batch_metadata,
            embeddings=embeddings.tolist()
        )

        print(
            f"Stored {min(end, len(documents))}/"
            f"{len(documents)} chunks"
        )

    print("PDF stored successfully!")

    return len(documents)


# ==========================================
# SEARCH DOCUMENTS
# ==========================================

def search_documents(question, number=5, session_id="default"):

    # Get only documents belonging to this session

    stored = collection.get(
        where={"session_id": session_id},
        include=["metadatas"]
    )

    total_documents = len(stored["ids"])

    if total_documents == 0:
        return []

    model = get_embedding_model()

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=min(number, total_documents),
        where={"session_id": session_id},
        include=["documents", "metadatas", "distances"]
    )

    sources = []

    for i, document in enumerate(results["documents"][0]):

        metadata = results["metadatas"][0][i]

        sources.append({
            "text": document,
            "source": metadata["source"],
            "page": metadata["page"],
            "distance": results["distances"][0][i]
        })

    return sources


# ==========================================
# COUNT SESSION DOCUMENTS
# ==========================================

def count_session_documents(session_id):

    stored = collection.get(
        where={"session_id": session_id},
        include=["metadatas"]
    )

    return len(stored["ids"])


# ==========================================
# CLEAR SESSION DOCUMENTS
# ==========================================

def clear_session_documents(session_id):

    stored = collection.get(
        where={"session_id": session_id},
        include=["metadatas"]
    )

    ids = stored["ids"]

    if ids:

        collection.delete(ids=ids)

        print(
            f"Deleted {len(ids)} chunks "
            f"for session {session_id}"
        )

    return len(ids)