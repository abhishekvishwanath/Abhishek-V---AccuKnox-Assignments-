from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# 1. Load + split documents
docs = PyPDFLoader("printer_manual.pdf").load()
chunks = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(docs)

# 2. Embed + store, expose as retriever
retriever = FAISS.from_documents(chunks, OpenAIEmbeddings()).as_retriever(search_kwargs={"k": 4})

# 3. Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a support assistant. Answer only from the context.\n\nContext:\n{context}"),
    ("human", "{question}"),
])

# 4. LLM + output parser, chained with LCEL
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
format_docs = lambda ds: "\n\n".join(d.page_content for d in ds)
chain = ({"context": retriever | format_docs, "question": RunnablePassthrough()}
         | prompt | llm | StrOutputParser())

print(chain.invoke("How do I fix a paper jam?"))
