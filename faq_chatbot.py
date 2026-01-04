import streamlit as st

st.title("🤖 FAQ Chatbot")
st.write("Ask a question and get instant answers!")

faq = {
    "what is ai": "AI stands for Artificial Intelligence. It enables machines to think and act like humans.",
    "what is machine learning": "Machine Learning is a subset of AI that allows systems to learn from data.",
    "what is deep learning": "Deep Learning uses neural networks with multiple layers.",
    "what is iot": "IoT stands for Internet of Things. It connects physical devices to the internet.",
    "what is python": "Python is a popular programming language used in AI and data science."
}

user_question = st.text_input("Ask your question")

if user_question:
    question = user_question.lower()

    if question in faq:
        st.success(faq[question])
    else:
        st.warning("Sorry, I don't know the answer to that question.")
