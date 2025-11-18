import os
import argparse
import shutil
import chromadb

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA

CHROMA_DB_DIR = "chroma_db"
DATA_PATH = "data/speech.txt"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
OLLAMA_MODEL = "mistral"

def load_and_split_documents(file_path: str):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Data file not found at: {file_path}")
        
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()

    splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separator="\n"
    )
    return splitter.split_documents(documents)

def setup_embeddings():
    print("Initializing Embeddings...")
    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": False}
    )

def get_vectorstore(embeddings, rebuild: bool = False):
    if rebuild and os.path.exists(CHROMA_DB_DIR):
        print(f"Removing existing {CHROMA_DB_DIR}...")
        shutil.rmtree(CHROMA_DB_DIR, ignore_errors=True)

    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    collection_name = "speech_collection"

    if rebuild:
        print("Creating new vector store...")
        existing_collections = [c.name for c in client.list_collections()]
        if collection_name in existing_collections:
            client.delete_collection(collection_name)
            
        vectorstore = Chroma(
            client=client,
            collection_name=collection_name,
            embedding_function=embeddings,
        )
        
        docs = load_and_split_documents(DATA_PATH)
        vectorstore.add_documents(docs)
    else:
        print("Loading existing vector store...")
        vectorstore = Chroma(
            client=client,
            collection_name=collection_name,
            embedding_function=embeddings,
        )

    return vectorstore

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true", help="Force rebuild the vector database")
    args = parser.parse_args()

    try:
        embeddings = setup_embeddings()
        vectorstore = get_vectorstore(embeddings, rebuild=args.rebuild)
        
        retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

        print("Initializing Ollama...")
        llm = Ollama(model=OLLAMA_MODEL, temperature=0.1)

        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True
        )

        print("\nReady. Ask questions (type 'exit' to quit):\n")

        while True:
            query = input("Question: ").strip()
            if query.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            if not query:
                continue

            print("Thinking...")
            result = qa_chain.invoke({"query": query})
            print("\nAnswer:", result["result"])

            print("\nSources:")
            if "source_documents" in result:
                for i, doc in enumerate(result["source_documents"]):
                    print(f"[{i+1}] {doc.page_content[:200]}...\n")

    except Exception as e:
        print(f"\nError Details: {str(e)}")

if __name__ == "__main__":
    main()