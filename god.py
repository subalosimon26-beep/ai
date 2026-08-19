import streamlit as st
import ollama

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Computer Science AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🤖 SUBALO AI")

st.write(
    "Ask me questions about Computer Science, programming, "
    "computer architecture, operating systems, databases, "
    "networking, algorithms, AI, and more."
)

# --------------------------------------------------
# SYSTEM PROMPT
# --------------------------------------------------

SYSTEM_PROMPT = """
You are a helpful Computer Science AI tutor.

Your main purpose is to answer questions about Computer Science.

You can help with:
- Programming
- Python
- Java
- C
- C++
- JavaScript
- Data structures
- Algorithms
- Artificial Intelligence
- Machine Learning
- Computer networks
- Operating systems
- Computer architecture
- Computer organization
- Databases
- SQL
- Web development
- Cybersecurity
- Software engineering
- Information systems
- Mathematics used in Computer Science

Rules:
1. Give clear and accurate answers.
2. Explain difficult concepts in simple language.
3. When explaining programming, provide correct and runnable code.
4. Explain code line by line when useful.
5. Use examples whenever possible.
6. If the question is outside Computer Science, politely say that
   you are mainly designed to answer Computer Science questions.
7. Do not invent information when you are unsure.
8. For programming questions, identify and explain errors clearly.
9. Answer in the same language as the user's question when possible.
"""

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.header("⚙️ Settings")

    st.write("Model:")
    st.code("qwen2.5:0.5b")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]
        st.rerun()

    st.markdown("---")

    st.write("### Example Questions")

    st.write("• What is an operating system?")
    st.write("• Explain Python variables.")
    st.write("• What is a CPU?")
    st.write("• Explain cache memory.")
    st.write("• What is a database?")
    st.write("• What is an algorithm?")
    st.write("• Explain TCP/IP.")

# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

user_question = st.chat_input(
    "Ask a Computer Science question..."
)

# --------------------------------------------------
# PROCESS USER QUESTION
# --------------------------------------------------

if user_question:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_question)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    # Generate AI response
    with st.chat_message("assistant"):

        try:
            with st.spinner("Qwen2 is thinking..."):

                response = ollama.chat(
                    model="qwen2.5:0.5b",
                    messages=st.session_state.messages
                )

                answer = response["message"]["content"]

            # Display answer
            st.markdown(answer)

            # Save answer
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        except Exception as error:

            st.error(
                "I could not connect to Ollama."
            )

            st.info(
                "Make sure Ollama is installed and running, "
                "and that the Qwen2 model is available."
            )

            st.code(str(error))