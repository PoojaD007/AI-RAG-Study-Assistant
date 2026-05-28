import streamlit as st

from src.rag_engine import RAGEngine

st.set_page_config(page_title="AI RAG Study Assistant", page_icon="📚")
st.title("📚 AI RAG Study Assistant")
st.write("Ask questions from documents stored in `data/docs/`.")

@st.cache_resource
def load_engine():
    engine = RAGEngine(docs_path="data/docs")
    engine.load_documents()
    return engine

engine = load_engine()
question = st.text_input("Enter your question")
top_k = st.slider("Number of source chunks", 1, 5, 3)

if st.button("Ask") and question:
    result = engine.answer(question, top_k=top_k)
    st.subheader("Answer")
    st.write(result["answer"])

    st.subheader("Sources")
    for item in result["sources"]:
        with st.expander(f"{item['source']} | score={item['score']}"):
            st.write(item["text"])
