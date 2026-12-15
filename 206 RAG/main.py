import os
from data_loader import all_loader
from splitter import split_documents, EmbeddingManager, VectorStore
from rag import RAGRetriever, AdvancedRAGPipeline
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY is not set")


if __name__ == "__main__":
    # Load documents
    all_docs = all_loader(".", encoding="utf-8")

    # Split documents into chunks
    all_chunks = split_documents(all_docs)

    # Generate embeddings
    embedding_manager = EmbeddingManager()

    texts = [chunk.page_content for chunk in all_chunks]
    embeddings = embedding_manager.generate_embeddings(texts)

    # Store documents and embeddings
    vector_store = VectorStore()
    vector_store.add_documents(all_chunks, embeddings)

    # Initialize RAG components
    rag_retriever = RAGRetriever(vector_store, embedding_manager)

    llm = init_chat_model("google_genai:gemini-3.5-flash-lite")

    adv_rag = AdvancedRAGPipeline(rag_retriever, llm)

    # Ask a question
    result = adv_rag.query("federated learning")

    print(result["answer"])