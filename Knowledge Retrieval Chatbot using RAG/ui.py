import streamlit as st
from app import load_corpus, process_query_full

st.set_page_config(page_title="🧠 InsightMate AI Assistant", layout="wide", page_icon="🤖")

st.markdown("""
<style>
body { background-color: #0b132b; color: #fefefe; font-family: 'Poppins', sans-serif; }
.stApp { background: linear-gradient(135deg, #0b132b, #1c2541); }
h1, h2, h3, h4, h5 { color: #5bc0be; font-weight: 600; }
.sidebar .sidebar-content { background-color: #1c2541 !important; color: white; }
.stButton>button {
    background: linear-gradient(90deg, #5bc0be, #3a506b);
    color: white;
    border-radius: 12px;
    padding: 10px 20px;
    font-size: 17px;
    font-weight: bold;
    border: none;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #3a506b, #5bc0be);
    transform: scale(1.05);
}
.response-box {
    background-color: #1c2541;
    color: #ffffff;
    padding: 16px;
    border-left: 5px solid #5bc0be;
    border-radius: 10px;
    margin-top: 12px;
    box-shadow: 0 4px 10px rgba(91,192,190,0.2);
    animation: fadeIn 1s ease-in-out;
}
@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

st.title("🧠 InsightMate: Intelligent Knowledge Chatbot")
st.caption("GenC Next+++ Edition — Advanced offline AI assistant for retrieval, summarization, and sentiment analysis")

corpus = load_corpus()
st.sidebar.title("🧩 Control Panel")
mode = st.sidebar.radio("Select Mode", ["Project Info", "Chatbot", "Knowledge Upload", "About Developer"])

if mode == "Project Info":
    st.header("📘 Project Overview")
    st.markdown("""
    **Objective:**  
    Build a next-gen offline AI chatbot that performs semantic query understanding, automatic summarization, and emotional tone analysis.

    **Features:**  
    - 🧠 Smart context-aware retrieval  
    - ✂️ Text summarization with BART  
    - 💬 GPT-based answer generation  
    - 💭 Sentiment analysis with VADER  
    - ⚙️ Fully local inference (no internet APIs)

    **Applications:**  
    Ideal for internal FAQ bots, academic assistants, project query handling, and enterprise AI systems.
    """)

elif mode == "Knowledge Upload":
    st.header("📂 Upload New Knowledge Base (.txt)")
    file = st.file_uploader("Upload your text file", type=["txt"])
    if file:
        with open("data/knowledge.txt", "a", encoding="utf-8") as f:
            f.write("\n\n" + file.read().decode("utf-8"))
        st.success("✅ Knowledge base updated successfully!")

elif mode == "Chatbot":
    st.header("💬 GenC Next+++ Chat Mode")

    col1, col2 = st.columns(2)
    with col1:
        k = st.slider("Context Passages (k)", 1, 6, 3)
    with col2:
        temp = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.6)

    query = st.text_input("Ask your question 👇", placeholder="e.g., What is Computer Vision?")
    if st.button("🚀 Generate Answer"):
        if query.strip():
            with st.spinner("🤖 Processing... Please wait..."):
                res = process_query_full(query, corpus, k, temp)
            st.markdown(f"<div class='response-box'><b>Answer:</b><br>{res['answer']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='response-box'><b>Summary:</b><br>{res['summary']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='response-box'><b>Sentiment:</b><br>{res['sentiment']}</div>", unsafe_allow_html=True)
        else:
            st.warning("⚠️ Please enter a question first.")

elif mode == "About Developer":
    st.header("👨‍💻 About the Developer")
    st.markdown("""
    **Developer:** Rochit R  
    **Department:** AIML, Sri Krishna College of Technology  
    **Focus Areas:** Data Science | NLP | Machine Learning | AI Systems  
    **Objective:** To innovate in intelligent automation and data-driven decision-making.  
    """)