"""Day 5: build a searchable Chroma index from rental-policy PDFs."""
from pathlib import Path
from uuid import uuid4
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

def build_policy_index(pdf_directory: str = "rental_policies"):
    root = Path(pdf_directory)
    pdfs = list(root.glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(f"Add owner-approved policy PDFs to {root.resolve()}")
    docs = []
    for pdf in pdfs:
        for page in PyPDFLoader(str(pdf)).load():
            page.metadata["source_file"] = pdf.name
            docs.append(page)
    chunks = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(docs)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    store = Chroma(collection_name="rentverse_policies", embedding_function=embeddings,
                   persist_directory="./chroma_db")
    store.add_documents(chunks, ids=[str(uuid4()) for _ in chunks])
    return store

if __name__ == "__main__":
    vectorstore = build_policy_index()
    print("Policy index ready. Enter questions; type exit to stop.")
    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() in {"exit", "quit"}: break
        matches = vectorstore.similarity_search(question, k=4)
        if not matches:
            print("No supporting policy document was found.")
            continue
        for doc in matches:
            print(f"\n[Source: {doc.metadata.get('source_file')} | Page: {doc.metadata.get('page')}]")
            print(doc.page_content[:1600])
