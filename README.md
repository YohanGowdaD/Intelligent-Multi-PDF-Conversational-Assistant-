# 📚 Multi-PDF Chat Application

An AI-powered web application that allows users to upload multiple PDF documents and interact with their content through natural language questions.

Built with **Python**, **Streamlit**, **LangChain**, **HuggingFace**, **FAISS**, and **PyPDF2**, this project combines semantic search and conversational AI to deliver accurate, context-aware answers.

---

## 🚀 Features

- 📄 Upload multiple PDF files simultaneously.  
- 📝 Extract text and split into searchable chunks for efficient processing.  
- 🤖 Use HuggingFace embeddings for semantic search with FAISS.  
- 💬 Ask questions in natural language and receive intelligent answers powered by LangChain and Google Gemini AI.  
- 🖥️ Responsive Streamlit interface with conversation memory and interactive chat.  

---

## 🛠 Tech Stack

- **Language:** Python  
- **Framework:** Streamlit  
- **PDF Processing:** PyPDF2  
- **Embeddings:** HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`)  
- **Vector Search:** FAISS  
- **Conversational AI:** LangChain, Google Gemini AI  

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YohanGowdaD/Intelligent-Multi-PDF-Conversational-Assistant-.git
   cd multi-pdf-chat

2. **Create and activate a virtual environment**
    python -m venv venv
    source venv/bin/activate  # macOS/Linux
    venv\Scripts\activate     # Windows

3. **Install dependencies**
    pip install -r requirements.txt

4. **Add your Google API key in a .env file**
    API_KEY_NEW=your_google_api_key_here


**Running the App**
streamlit run app.py
