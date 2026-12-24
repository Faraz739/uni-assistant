# University Help Desk Chatbot

A RAG chatbot that answers from university policy documents (FAISS + Groq + Streamlit).

## Run locally

1. pip install -r requirements.txt
2. Create .streamlit/secrets.toml containing: GROQ_API_KEY = "your-key"
3. streamlit run app.py

## Deploy on Streamlit Cloud

Push to GitHub, create an app with app.py as the main file,
and add GROQ_API_KEY under the app's Secrets.

## Updating policies

Rebuild index.faiss and chunks.json, replace them in vector_store, and push.
