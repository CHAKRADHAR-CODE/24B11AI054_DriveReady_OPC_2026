"""Day 5: retrieve owner-approved rental policy passages using RAG."""
from pathlib import Path
from uuid import uuid4
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

def build_policy_index(pdf_directory="rental_policies", persist_directory="rentverse_policy_db"):
    folder=Path(pdf_directory)
    pdfs=sorted(folder.glob("*.pdf"))
    if not pdfs: raise FileNotFoundError(f"Add owner-approved PDF policy documents to {folder.resolve()}")
    pages=[]
    for path in pdfs:
        for page in PyPDFLoader(str(path)).load():
            page.metadata["source_file"]=path.name
            pages.append(page)
    chunks=RecursiveCharacterTextSplitter(chunk_size=900,chunk_overlap=120).split_documents(pages)
    embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    store=Chroma(collection_name="rentverse_policy",embedding_function=embeddings,persist_directory=persist_directory)
    store.add_documents(chunks,ids=[str(uuid4()) for _ in chunks])
    return store

def retrieve_policy(store,question,k=4):
    if not question.strip(): raise ValueError("Enter a policy question.")
    return store.similarity_search(question,k=k)

if __name__=="__main__":
    try:
        db=build_policy_index()
        print("RentVerse policy search ready. Type exit to stop.")
        while True:
            q=input("\nQuestion: ").strip()
            if q.lower() in {"exit","quit"}: break
            for doc in retrieve_policy(db,q):
                print(f"\nSource: {doc.metadata.get('source_file')} | Page: {doc.metadata.get('page','unknown')}\n{doc.page_content}")
    except FileNotFoundError as exc: print(exc)
