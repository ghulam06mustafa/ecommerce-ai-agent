# 🛒 ShopBot AI — E-commerce AI Agent

A fully functional E-commerce AI Agent built with **FastAPI**, **Ollama (LLaMA 3.2)**, and **LangGraph**. The agent intelligently decides whether to search products, check orders, apply discounts, read uploaded PDFs, or search the web — all based on the customer's question.

---

## 🚀 Features

- 🛍️ **Product Search** — Search products by name or category
- 📦 **Order Tracking** — Check order status by order ID
- 💰 **Discount Calculator** — Calculate price after discount
- 🔄 **Return Policy** — Instant return & refund policy answers
- 📄 **PDF RAG** — Upload product catalog PDF and ask questions from it
- 🔍 **Web Search** — DuckDuckGo search for general queries
- 🧠 **Memory** — Remembers full conversation history per session
- ⚡ **100% Local** — Powered by Ollama, no API key needed

---

## 📸 Screenshots

### Welcome Screen
![Welcome](3.png)

### Product Search + Memory
![Chat](1.png)

### Multi-tool Usage
![Tools](2.png)

---

## 🗂️ Project Structure

```
ecom-ai-agent/
├── frontend/
│   └── index.html
└── backend/
    ├── main.py
    ├── requirements.txt
    └── .env
```

---

## ⚙️ Setup & Installation

### 1. Install Ollama
Download from: https://ollama.com/download

Then pull the model:
```bash
ollama pull llama3.2
```

### 2. Clone the repository
```bash
git clone https://github.com/ghulam06mustafa/ecommerce-ai-agent.git
cd ecommerce-ai-agent
```

### 3. Create virtual environment
```bash
cd backend
py -3.11 -m venv ecomagent
ecomagent\Scripts\activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the backend
```bash
uvicorn main:app --reload
```

### 6. Open frontend
Open `frontend/index.html` in your browser.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| FastAPI | Backend API |
| Ollama (LLaMA 3.2) | Local LLM |
| LangGraph | Agent framework |
| LangChain | RAG pipeline |
| FAISS | Vector store |
| HuggingFace Embeddings | PDF embeddings |
| DuckDuckGo Search | Web search tool |
| HTML/CSS/JS | Frontend UI |

---

## 🤖 How the Agent Works

```
User Message
     ↓
Agent Thinks — which tool do I need?
     ↓
Search Products? → search_products tool
Check Order?    → check_order_status tool
Discount?       → apply_discount tool
Return Policy?  → get_return_policy tool
Web Query?      → search_web tool
PDF Question?   → RAG retriever
     ↓
Save to Memory → Return Reply
```

---

## 📬 Contact

Built by **Ghulam Mustafa** — AI Agent Developer
🔗 LinkedIn: [Ghulam Mustafa](https://www.linkedin.com/in/ghulam-mustafa-90133067/)
🐙 GitHub: [ghulam06mustafa](https://github.com/ghulam06mustafa/ecommerce-ai-agent)
