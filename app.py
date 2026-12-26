from pathlib import Path

import streamlit as st

from faq_engine import FAQEngine, load_faqs

st.set_page_config(page_title="FAQ Chatbot", page_icon="💬", layout="centered")

st.title("💬 FAQ Chatbot")
st.caption("Ask a question and get an answer from the local knowledge base.")

@st.cache_resource
def get_engine():
    return FAQEngine(load_faqs(Path(__file__).parent / "data" / "faqs.json"))

engine = get_engine()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! Ask me anything covered by the sample FAQ knowledge base."}
    ]

with st.sidebar:
    st.header("About")
    st.write("A local FAQ search assistant powered by TF-IDF similarity.")
    st.metric("FAQs loaded", len(engine.faqs))
    st.caption("Edit data/faqs.json to customize the knowledge base.")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your question...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    result = engine.ask(prompt)
    response = result["answer"]
    if result.get("matched"):
        response += f"\n\n*Category: {result.get('category', 'General')} · Match confidence: {result['score']:.0%}*"
    elif result.get("related"):
        response += "\n\n**Related questions:**\n" + "\n".join(f"- {question}" for question in result["related"])
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()
