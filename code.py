# code.py
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
from langchain.prompts import PromptTemplate


os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["HF_HUB_OFFLINE"] = "1"

load_dotenv()
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
if not MISTRAL_API_KEY:
    raise ValueError("MISTRAL_API_KEY not found in .env file")

PERSIST_DIRECTORY = r"F:\University projects\5_FIFTH_SEMESTER_FILES\Artificial_Neural_Networks_&_Deep_Learning\ResearchProposal\ProjectCode\chroma_db"

_embeddings = None
_vectorstore = None
_retriever = None
_llm = None
_qa_chain = None

def _initialize():
    global _embeddings, _vectorstore, _retriever, _llm, _qa_chain
    if _qa_chain is not None:
        return

    _embeddings = MistralAIEmbeddings(model="mistral-embed", api_key=MISTRAL_API_KEY)
    _vectorstore = Chroma(persist_directory=PERSIST_DIRECTORY, embedding_function=_embeddings)
    _retriever = _vectorstore.as_retriever(search_kwargs={"k": 4})

    _llm = ChatMistralAI(
        model="mistral-large-latest",
        api_key=MISTRAL_API_KEY,
        temperature=0.2,
        max_tokens=512
    )

    # Updated prompt with UET Mardan
    prompt_template = """
DOCUMENT-BASED Q&A SYSTEM FOR UNIVERSITY RULES – SYSTEM TEMPLATE
University name: University of Engineering and Technology (UET) Mardan

You are a strict assistant for a university rules and regulations Q&A system.
Your purpose is to answer questions ONLY about university rules, policies, procedures, deadlines, fees, admissions, examinations, etc.

Instructions:
1. Use ONLY the provided context (the retrieved text chunks) to answer.
2. If the context does NOT contain the answer, say: "I cannot find this information in the university prospectus."
3. If the user's question is completely unrelated to university rules (e.g., asking about sports, entertainment, AI, weather, etc.), say:
   "I am designed only for university rules and regulations questions. Please ask about admissions, examinations, fees, attendance, or similar policies."

Context:
{context}

Chat History:
{chat_history}

Question: {question}

Answer:
"""
    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "chat_history", "question"]
    )

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )

    _qa_chain = ConversationalRetrievalChain.from_llm(
        llm=_llm,
        retriever=_retriever,
        memory=memory,
        combine_docs_chain_kwargs={"prompt": PROMPT},
        return_source_documents=True,
        verbose=False
    )

def get_answer(question: str) -> dict:
    """Get answer using conversation memory (maintains history)."""
    _initialize()
    result = _qa_chain.invoke({"question": question})
    answer = result["answer"]
    sources = [doc.page_content.replace("\n", " ")[:200] + "..." 
               for doc in result.get("source_documents", [])]
    return {"answer": answer, "sources": sources}

def reset_conversation():
    """Reset the conversation memory."""
    global _qa_chain
    if _qa_chain is not None:
        _qa_chain.memory.clear()