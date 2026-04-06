import os
port = int(os.environ.get("PORT", 8501))

import streamlit as st

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Hallucination Challenge", page_icon="🧠", layout="centered")

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #1f4037, #99f2c8);
}

.block-container {
    background-color: rgba(255,255,255,0.95);
    padding: 2rem;
    border-radius: 15px;
}

h1, h2, h3 {
    color: #1f4037;
    text-align: center;
}

.stButton>button {
    background: linear-gradient(90deg, #36d1dc, #5b86e5);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 16px;
}

.stRadio > div {
    justify-content: center;
}
</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.title("🧠 AI Hallucination Challenge")
st.write("Identify whether the AI made a mistake 👇")

# ------------------ DATA ------------------
questions = {
    "How does DNS work?": {
        "response": """
1. The browser sends a request to a DNS resolver  
2. The resolver queries multiple servers to find the IP  
3. The root server stores all domain-to-IP mappings permanently  
4. The browser connects to the returned IP  
        """,
        "answer": "3"
    },

    "How does HTTP work?": {
        "response": """
1. Client sends an HTTP request  
2. Server processes the request  
3. HTTP is always persistent by default without headers  
4. Server sends back a response  
        """,
        "answer": "3"
    },

    "What is a database index?": {
        "response": """
1. It is a data structure like B-tree  
2. It allows faster lookups  
3. Indexes always improve write performance  
4. It uses additional storage  
        """,
        "answer": "3"
    },

    "How does caching work?": {
        "response": """
1. Data is stored in memory  
2. Reduces backend load  
3. Cache always contains the latest data  
4. Improves response time  
        """,
        "answer": "3"
    },

    "What is REST API?": {
        "response": """
1. REST stands for Representational State Transfer  
2. It uses standard HTTP methods like GET, POST, PUT, DELETE  
3. It is stateless by design  
4. It separates client and server concerns  
        """,
        "answer": "None"
    },

    "What is a load balancer?": {
        "response": """
1. It distributes incoming traffic across servers  
2. It improves availability and reliability  
3. It helps prevent overload on a single server  
4. It can work at different layers like L4 and L7  
        """,
        "answer": "None"
    },

    "How does HTTPS work?": {
        "response": """
1. HTTPS uses TLS for encryption  
2. It ensures secure communication  
3. It encrypts only the response, not the request  
4. It uses certificates for authentication  
        """,
        "answer": "3"
    },

    "What is Docker?": {
        "response": """
1. Docker is used for containerization  
2. Containers share the host OS kernel  
3. Each container runs a full independent OS  
4. It helps in consistent deployment  
        """,
        "answer": "3"
    }
}

# ------------------ SESSION STATE ------------------
if "generated" not in st.session_state:
    st.session_state.generated = False

if "score" not in st.session_state:
    st.session_state.score = 0

if "prev_question" not in st.session_state:
    st.session_state.prev_question = ""

# ------------------ SELECT QUESTION ------------------
question = st.selectbox("📌 Choose a concept:", ["-- Select --"] + list(questions.keys()))

# Reset when question changes
if question != st.session_state.prev_question:
    st.session_state.generated = False
    st.session_state.prev_question = question

# ------------------ GENERATE ------------------
if st.button("🚀 Generate Explanation"):
    if question != "-- Select --":
        st.session_state.generated = True
    else:
        st.warning("Please select a concept first!")

# ------------------ DISPLAY ------------------
if st.session_state.generated and question != "-- Select --":
    data = questions[question]

    st.subheader("🤖 AI Generated Explanation")
    st.info(data["response"])

    # ------------------ USER INPUT ------------------
    user_choice = st.radio(
        "🔍 Which option is incorrect?",
        ["1", "2", "3", "4", "No hallucination"]
    )

    # ------------------ SUBMIT ------------------
    if st.button("✅ Submit Answer"):
        correct = data["answer"]

        if (user_choice == correct) or (user_choice == "No hallucination" and correct == "None"):
            st.success("🎉 Correct! Well spotted.")
            st.session_state.score += 1
        else:
            if correct == "None":
                st.error("❌ Incorrect. There was NO hallucination.")
            else:
                st.error(f"❌ Incorrect. The right answer was option {correct}.")

# ------------------ SCORE ------------------
st.markdown("---")
st.subheader(f"🏆 Score: {st.session_state.score}")