# import asyncio
# import threading

# if threading.current_thread() is not threading.main_thread():
#     try:
#         asyncio.get_running_loop()
#     except RuntimeError:
#         asyncio.set_event_loop(asyncio.new_event_loop())



# import streamlit as st
# from dotenv import load_dotenv
# from PyPDF2 import PdfReader
# from langchain.text_splitter import CharacterTextSplitter
# # from langchain.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_google_genai import GoogleGenerativeAIEmbeddings 
# from langchain.memory import ConversationBufferMemory
# from langchain.chains import ConversationalRetrievalChain
# from langchain_google_genai import ChatGoogleGenerativeAI
# from htmlTemplates import css, bot_template, user_template



# def get_pdf_text(pdf_docs):
#     text=""
#     for pdf in pdf_docs:
#         pdf_reader = PdfReader(pdf)
#         for page in pdf_reader.pages:
#             text += page.extract_text()
#     return text

# def get_text_chunks(text):
#     text_splitter = CharacterTextSplitter(
#         separator="\n",
#         chunk_size=1000,
#         chunk_overlap=200,
#         length_function=len
#     )
#     chunks = text_splitter.split_text(text)
#     return chunks
    

# # def get_vectorestore(text_chunks):
# #     embeddings = OpenAIEmbeddings()
# #     vectorestore = FAISS.from_texts(texts = text_chunks, embedding = embeddings)
# #     return vectorestore

# # using genai embeddings 
# def get_vectorstore(text_chunks):
#     embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
#     vectorstore = FAISS.from_texts(texts=text_chunks, embedding= embeddings)
#     return vectorstore


# def get_conversation_chain(vectorstore):
#     # memory for chatbot 
#     llm = ChatGoogleGenerativeAI(
#         model="gemini-2.5-flash",  # or "gemini-1.5-flash"
#         google_api_key="AIzaSyBy_0HwXShwZGoTNZmo7dP9s7OPLG-0lo0"
#     )
#     memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

#     # conversational_retrieval interact with vector store 
#     conversation_chain = ConversationalRetrievalChain.from_llm(
#         llm=llm,
#         retriever=vectorstore.as_retriever(),
#         memory=memory
#     )
#     return conversation_chain


# def handle_userinput(user_question):
#     response = st.session_state.conversation({'question': user_question})
#     st.session_state.chat_history = response['chat_history']

#     for i, message in enumerate(st.session_state.chat_history):
#         if i%2 == 0:
#             st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
#         else:
#             st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        



# def main():
#     load_dotenv()
#     # setting page configuration 
#     st.set_page_config(page_title="Chat with multiple PDFs", page_icon=":books:")

#     st.write(css, unsafe_allow_html=True)

#     if "conversation" not in st.session_state:
#         st.session_state.conversation = None

#     if "chat_history" not in st.session_state:
#         st.session_state.chat_history = None

#     st.header("Chat with multiple PDFs :books:")
#     user_question = st.text_input("Ask a question about your documents:")
#     if user_question:
#         handle_userinput(user_question)


#     # side for uploading pdf 
#     with st.sidebar:
#         st.subheader("Your documents")
#         pdf_docs = st.file_uploader("Upload Your PDFs here and click on Process", accept_multiple_files=True)
#         if st.button("Process"):
#             with st.spinner("Processing"):
#                 # get the pdf text
#                 raw_text = get_pdf_text(pdf_docs)
#                 # st.write(raw_text)


#                 # get the text chunks 
#                 text_chunks = get_text_chunks(raw_text)
#                 # st.write(text_chunks)



#                 # create vector store 
#                 vectorstore = get_vectorstore(text_chunks)

#                 # create conversation chain
#                 st.session_state.conversation = get_conversation_chain(vectorstore)
            
# if __name__ == '__main__':
#     main()




# Hugging face 

import asyncio
import threading

# Fix for async event loop issue in Streamlit
if threading.current_thread() is not threading.main_thread():
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())

import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from htmlTemplates import css, bot_template, user_template
import os


# ---------- Extract text from uploaded PDFs ----------
def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text


# ---------- Split text into smaller chunks ----------
def get_text_chunks(text):
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    return chunks


# ---------- Create FAISS vector store using HuggingFace embeddings ----------
def get_vectorstore(text_chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vectorstore


# ---------- Create conversation chain ----------
def get_conversation_chain(vectorstore):
    # Get API key from environment or Streamlit secrets
    api_key = os.getenv("GOOGLE_API_KEY") or st.secrets.get("GOOGLE_API_KEY", "")
    
    if not api_key:
        st.error("⚠️ Google API Key not found! Please set it in .env file or Streamlit secrets.")
        return None
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash-exp",
        google_api_key=os.getenv("API_KEY_NEW"),
        temperature=0.3
    )

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )

    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
        memory=memory,
        return_source_documents=True
    )
    return conversation_chain


# ---------- Handle user input ----------
def handle_userinput(user_question):
    if st.session_state.conversation is None:
        st.warning("⚠️ Please upload and process your PDFs first before asking a question.")
        return

    try:
        with st.spinner("Thinking..."):
            response = st.session_state.conversation({'question': user_question})
        
        st.session_state.chat_history = response['chat_history']

        # Display chat history
        for i, message in enumerate(st.session_state.chat_history):
            if i % 2 == 0:
                st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
            else:
                st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
    
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")


# ---------- Streamlit App ----------
def main():
    load_dotenv()
    st.set_page_config(page_title="Chat with multiple PDFs", page_icon="📚")
    st.write(css, unsafe_allow_html=True)

    # Initialize session state
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = None
    if "processed" not in st.session_state:
        st.session_state.processed = False

    st.header("Chat with multiple PDFs 📚")
    
    # User question input
    user_question = st.text_input(
        "Ask a question about your documents:",
        key="user_question",
        disabled=not st.session_state.processed
    )
    
    if user_question:
        handle_userinput(user_question)

    # ---------- Sidebar for uploading PDFs ----------
    with st.sidebar:
        st.subheader("Your Documents")
        pdf_docs = st.file_uploader(
            "Upload your PDFs here and click on 'Process'",
            accept_multiple_files=True,
            type=['pdf']
        )

        if st.button("Process", type="primary"):
            if not pdf_docs:
                st.warning("Please upload at least one PDF file.")
            else:
                with st.spinner("Processing your documents..."):
                    try:
                        # Step 1: Extract text
                        raw_text = get_pdf_text(pdf_docs)
                        
                        if not raw_text.strip():
                            st.error("No text could be extracted from the PDFs. Please check your files.")
                            return

                        # Step 2: Split text into chunks
                        text_chunks = get_text_chunks(raw_text)
                        st.info(f"Created {len(text_chunks)} text chunks")

                        # Step 3: Create vectorstore
                        vectorstore = get_vectorstore(text_chunks)

                        # Step 4: Create conversation chain
                        conversation = get_conversation_chain(vectorstore)
                        
                        if conversation:
                            st.session_state.conversation = conversation
                            st.session_state.processed = True
                            st.session_state.chat_history = None  # Reset chat history
                            st.success("✅ PDFs processed successfully! You can now ask questions.")
                            st.rerun()
                    
                    except Exception as e:
                        st.error(f"Error processing PDFs: {str(e)}")
                        st.session_state.processed = False
        
        # Display processing status
        if st.session_state.processed:
            st.success("✅ Documents are ready!")
        else:
            st.info("Upload PDFs and click Process to begin")
        
        # Clear conversation button
        if st.session_state.processed:
            if st.button("Clear Conversation", type="secondary"):
                st.session_state.chat_history = None
                st.session_state.conversation = None
                st.session_state.processed = False
                st.rerun()


if __name__ == '__main__':
    main()