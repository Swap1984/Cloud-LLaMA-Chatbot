import os
import requests
import faiss
import numpy as np
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
MODEL_URL = "https://router.huggingface.co/hf-inference/models/sentence-transformers/all-MiniLM-L6-v2"

HEADERS = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}

def embed_text(texts):
    response = requests.post(
        MODEL_URL,
        headers=HEADERS,
        json={"inputs": texts}
    )
    response.raise_for_status()
    return np.array(response.json(), dtype="float32")

def load_documents(folder="data/documents"):
    docs = []
    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        if file.endswith(".pdf"):
            reader = PdfReader(path)
            for page in reader.pages:
                docs.append(page.extract_text())
        elif file.endswith(".txt"):
            with open(path, "r", encoding="utf-8") as f:
                docs.append(f.read())
    return docs

docs = load_documents()
embeddings = embed_text(docs)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

os.makedirs("vectorstore/faiss_index", exist_ok=True)
faiss.write_index(index, "vectorstore/faiss_index/index.faiss")

np.save("vectorstore/faiss_index/docs.npy", docs)

print("✅ Documents indexed successfully")
