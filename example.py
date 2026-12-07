import bs4 # to do scrape

from langchain_chroma import Chroma # storage and embedding vector retrieval vectores recuperation
from langchain_community.document_loaders import WebBaseLoader # to load the page content
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Ollama integrations
from langchain_ollama import ChatOllama, OllamaEmbeddings

# configure local LLM
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# configure local embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# loading, splitting, and indexing the article content
loader = WebBaseLoader(
    web_paths=("https://lilianweng.github.io/posts/2023-06-23-agent",), # URL
    bs_kwargs=dict(
        parse_only=bs4.SoupStrainer(
            class_=("post-content", "post-title", "post-header") # data to get
        )
    ),
)
docs = loader.load()
print(docs)

# split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
splits = text_splitter.split_documents(docs)

# store embeddings in ChromaDB
vectorstore = Chroma.from_documents(
    documents=splits,
    embedding=embeddings
)

# create retriever
retriever = vectorstore.as_retriever()

# create RAG prompt
prompt = ChatPromptTemplate.from_template( """
Answer the question based only on the following context.

Context:
{context}

Question:
{question}

If you don't know the answer, say that you don't know.
"""
)

# format retrieved documents
def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )

# build RAG chain
rag_chain = (
    {"context": retriever | format_docs, "question" : 
    RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# ask a question
response = rag_chain.invoke(
    "What is task decomposition? "
)

print(response)