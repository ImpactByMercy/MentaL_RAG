import os
import numpy as np
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import chromadb

#load embedding model once
model = SentenceTransformer('BAAI/bge-small-en-v1.5')

def normalize_embeddings(embeddings):
    norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    return (embeddings/norms).tolist()
def extract_text(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text
def chunk_text(text, size=300):
    words= text.split()
    chunks = []
    for i in range(0,len(words), size):
        chunks.append("".join(words[i:i+size]))
    return chunks

# create chroma client 
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="mental_health_documents",
    metadata= {"description": "A collection of mental health related documents"}
)

# FOLDER containing pdf files 
PDF_FOLDER = "./documents"

all_chunks = []
all_embeddings = []
all_ids = []
all_metadatas = []

doc_id_counter = 0

for filename in os.listdir(PDF_FOLDER):
    if filename.endswith(".pdf"):
        file_path = os.path.join(PDF_FOLDER, filename)
        print(f"Processing:{filename}")

        text = extract_text(file_path)
        chunks = chunk_text(text)
        embeddings = model.encode(chunks)
        normalized_embeddings = normalize_embeddings(embeddings)

        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_embeddings.append(normalized_embeddings[i])
            all_ids.append(f"{filename}_{i}")
            all_metadatas.append({"source": filename})

            doc_id_counter += 1

# add everything at once
collection.add(
    ids=all_ids,
    embeddings=all_embeddings,
    metadatas=all_metadatas,
    documents=all_chunks
)

print('All documents have been processed and added to the ChromaDB collection.')