# Ecommerce AI Agent

# step 1
# Importing Libraries
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import shutil

from dotenv import load_dotenv
import os

from langchain_ollama import ChatOllama
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import SystemMessage, HumanMessage

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from langgraph.prebuilt import create_react_agent
from duckduckgo_search import DDGS
import datetime
from langchain_core.tools import tool
import json



# step 2
# setup
load_dotenv()
app=FastAPI()
llm=ChatOllama(model="llama3.2")
app.add_middleware(CORSMiddleware, allow_origins=["*"],allow_credentials=True,allow_headers=["*"],allow_methods=["*"])


# step 3
# RAG setup
splitter=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
embeddings=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore=None
retriever=None

# step4
# Memory
store={}
def chat_history(session_id: str):
    if session_id not in store:
        store[session_id]=InMemoryChatMessageHistory()
    return store[session_id]
    


# Step 5 - Ecommerce Data
products = [
    {"id": 1, "name": "Nike Air Max", "category": "shoes", "price": 120, "stock": 10},
    {"id": 2, "name": "Adidas T-Shirt", "category": "clothing", "price": 35, "stock": 25},
    {"id": 3, "name": "Samsung Galaxy S24", "category": "electronics", "price": 999, "stock": 5},
    {"id": 4, "name": "Sony Headphones", "category": "electronics", "price": 199, "stock": 15},
    {"id": 5, "name": "Levi's Jeans", "category": "clothing", "price": 60, "stock": 20},
]

orders = [
    {"order_id": "ORD001", "customer": "Ali", "product": "Nike Air Max", "status": "shipped", "delivery": "2 days"},
    {"order_id": "ORD002", "customer": "Sara", "product": "Samsung Galaxy S24", "status": "processing", "delivery": "5 days"},
    {"order_id": "ORD003", "customer": "Ahmed", "product": "Sony Headphones", "status": "delivered", "delivery": "delivered"},
]


# Step 6 - Ecommerce Tools

@tool
def search_products(query: str) -> str:
    """Search products by name or category"""
    results = [p for p in products if query.lower() in p["name"].lower() or query.lower() in p["category"].lower()]
    if results:
        return json.dumps(results)
    return "No products found"

@tool
def check_order_status(order_id: str) -> str:
    """Check order status by order ID"""
    order = next((o for o in orders if o["order_id"] == order_id), None)
    if order:
        return json.dumps(order)
    return "Order not found"

@tool
def apply_discount(price: float, discount_percent: float) -> str:
    """Calculate price after discount"""
    final = price - (price * discount_percent / 100)
    return f"Price after {discount_percent}% discount: ${final:.2f}"

@tool
def get_return_policy() -> str:
    """Get store return and refund policy"""
    return "Our return policy: 30 days return on all items. Item must be unused. Refund processed in 5-7 business days."

@tool
def search_web(query: str) -> str:
    """Search web for general queries"""
    results = DDGS().text(query, max_results=3)
    return "\n".join([r["body"] for r in results])


# step 7
# tools
tools=[search_web,get_return_policy,apply_discount,check_order_status,search_products]
agent=create_react_agent(llm,tools)


# step 8
# Request model

class ChatRequest(BaseModel):
    message: str
    session_id: str="default"


# step 9
# Routes

@app.get("/")
def home():
    return{"response": "Ai working "}


@app.post("/upload")
async def upload_pdf(file: UploadFile=File(...)):
    global vectorstore, retriever

    try:
        file_path=f"uploaded_{file.filename}"
        with open(file_path,"wb")as f:
            shutil.copyfileobj(file.file,f)
        
        loader=PyPDFLoader(file_path)
        docs=loader.load()

        chunks=splitter.split_documents(docs)
        vectorstore=FAISS.from_documents(chunks,embeddings)
        retriever=vectorstore.as_retriever()

        return{"message":f"{file.filename} uploaded successfully"}
        

        # return

    except Exception as e:
        return {"error":f"error {str(e)}"}

# Step 10 - Chat Route
@app.post("/chat")
def chat(req: ChatRequest):
    try:
        history = chat_history(req.session_id)

        context = ""
        if retriever is not None:
            results = retriever.invoke(req.message)
            context = "\n".join([doc.page_content for doc in results])

        system = f"""You are a helpful ecommerce assistant for our online store.
You have access to tools to help customers:
- Search products by name or category
- Check order status by order ID
- Apply discounts on prices
- Explain return policy
- Search web for general queries

If document context is provided, use it to answer.
Always be friendly and helpful like a shop assistant.

Document Context:
{context}"""

        messages = {"messages": [SystemMessage(content=system)] + 
                    list(history.messages) + 
                    [HumanMessage(content=req.message)]}

        response = agent.invoke(messages)
        reply = response["messages"][-1].content

        history.add_user_message(req.message)
        history.add_ai_message(reply)

        return {"reply": reply}

    except Exception as e:
        return {"reply": f"Error: {str(e)}"}


# Step 11 - Run
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)