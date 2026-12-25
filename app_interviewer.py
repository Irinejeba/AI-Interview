import streamlit as st
import random

st.set_page_config(page_title="AI Interviewer | SmartPrep", page_icon="🎙️", layout="wide")

# ---------- PROFESSIONAL CSS ----------
st.markdown("""
<style>
    .main { background-color: #F8FAFC; }
    .title-box {
        background: linear-gradient(90deg, #4F46E5, #7C3AED, #EC4899);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 25px;
    }
    .title-box h1 { margin: 0; font-size: 38px; }
    .title-box p { margin: 5px 0 0 0; font-size: 16px; opacity: 0.9; }
    .question-card {
        background: white;
        padding: 25px;
        border-radius: 15px;
        border-left: 5px solid #4F46E5;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }
    .stButton>button {
        background: linear-gradient(90deg, #4F46E5, #7C3AED);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 20px;
        font-weight: 600;
        font-size: 16px;
    }
    .stButton>button:hover { opacity: 0.9; color: white; }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="title-box">
    <h1>🎙️ AI Interviewer - SmartPrep</h1>
    <p>Practice Real Interviews | Get Instant AI Feedback | Improve Your Score</p>
</div>
""", unsafe_allow_html=True)

# ---------- QUESTION BANK ----------
QUESTIONS = {
    "Python": [
        ("What is the difference between list and tuple in Python?", ["mutable", "immutable", "list", "tuple"]),
        ("Explain OOPs concepts with an example.", ["class", "object", "inheritance", "polymorphism", "encapsulation"]),
        ("What are decorators in Python?", ["decorator", "function", "wrapper", "@"]),
        ("Difference between == and is?", ["value", "identity", "memory", "equal"]),
        ("What is a lambda function?", ["anonymous", "lambda", "function", "single"]),
    ],
    "Deep Learning": [
        ("What is ANN and how does it work?", ["neural", "neuron", "layer", "activation", "weights"]),
        ("Explain CNN - why is it best for images?", ["convolution", "pooling", "filter", "image", "feature"]),
        ("What is RNN? Why is LSTM used?", ["sequence", "memory", "lstm", "vanishing", "rnn"]),
        ("What is overfitting? How to avoid it?", ["overfitting", "dropout", "regularization", "data", "validation"]),
        ("Explain Activation Functions.", ["relu", "sigmoid", "activation", "nonlinear", "tanh"]),
    ],
    "Generative AI / LLM": [
        ("What is RAG? Why do we need it?", ["retrieval", "rag", "embedding", "vector", "hallucination"]),
        ("Explain Transformer architecture.", ["attention", "encoder", "decoder", "transformer", "self"]),
        ("What is Prompt Engineering?", ["prompt", "instruction", "few-shot", "zero-shot", "engineering"]),
        ("Difference between LLM and Traditional ML?", ["llm", "pretrained", "language", "traditional", "data"]),
        ("What are Embeddings?", ["vector", "embedding", "semantic", "meaning", "representation"]),
    ],
    "HR": [
        ("Tell me about yourself.", ["experience", "skills", "background", "passion", "education"]),
        ("Why should we hire you?", ["skills", "value", "team", "contribute", "experience"]),
        ("Where do you see yourself in 5 years?", ["growth", "learn", "lead", "goal", "future"]),
        ("What is your biggest strength?", ["strength", "problem", "communication", "learning", "team"]),
        ("Why do you want this job?", ["opportunity", "growth", "company", "learn", "passion"]),
    ]
}

# ---------- SESSION STATE ----------
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.history = []
    st.session_state.started = False
    st.session_state.questions = []

# ---------- SIDEBAR - SETUP ----------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712107.png", width=80)
    st.header("⚙️ Interview Setup")
    name = st.text_input("Your Name", "Candidate")
    topic = st.selectbox("Select Topic", list(QUESTIONS.keys()))
    num_q = st.slider("Number of Questions", 3, 5, 3)
    difficulty = st.selectbox("Difficulty Level", ["Easy", "Medium", "Hard"])
    st.markdown("---")
    st.info("💡 **Tip:** Answer in 3-4 lines with an example for a high score.")
    st.markdown("Built with Python + Streamlit")

if st.sidebar.button("Start Interview 🚀", use_container_width=True):
    st.session_state.started = True
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.history = []
    st.session_state.questions = random.sample(QUESTIONS[topic], num_q)
    st.rerun()

# ---------- MAIN FLOW ----------
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"<div class='metric-card'><h3>👤 {name}</h3><p>Candidate</p></div>", unsafe_allow_html=True)
with col2:
    st.markdown(f"<div class='metric-card'><h3>📚 {topic}</h3><p>Topic</p></div>", unsafe_allow_html=True)
with col3:
    st.markdown(f"<div class='metric-card'><h3>🎯 {difficulty}</h3><p>Level</p></div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

if not st.session_state.started:
    st.markdown("""
    ### 👋 Welcome to SmartPrep!
    1. Select a topic from the sidebar
    2. Click **Start Interview**
    3. Answer each question - AI will evaluate instantly
    4. Get your final score + detailed feedback

    **Perfect for:** Freshers, Placement Preparation, HR Practice
    """)
    st.image("https://images.unsplash.com/photo-1590602847861-f357a9332bbc?w=900", caption="Ace Your Next Interview")

elif st.session_state.q_index < len(st.session_state.questions):
    q_text, keywords = st.session_state.questions[st.session_state.q_index]
    progress = st.session_state.q_index / len(st.session_state.questions)
    st.progress(progress)
    st.markdown(f"**Question {st.session_state.q_index+1} of {len(st.session_state.questions)}**")

    st.markdown(f"""
    <div class="question-card">
        <h3>❓ {q_text}</h3>
        <p style="color:#64748B;">Take your time. Answer clearly with an example.</p>
    </div>
    """, unsafe_allow_html=True)

    ans = st.text_area("Your Answer:", height=140, placeholder="Type your answer here...", key=f"ans_{st.session_state.q_index}")

    if st.button("Submit Answer ✅", use_container_width=True):
        if not ans.strip():
            st.warning("Please write your answer before submitting.")
        else:
            ans_lower = ans.lower()
            matched = sum(1 for k in keywords if k.lower() in ans_lower)
            words = len(ans.split())
            # Scoring Logic
            keyword_score = (matched / len(keywords)) * 6
            length_score = 4 if words >= 30 else 2 if words >= 15 else 1
            score = round(keyword_score + length_score)
            score = min(10, score)

            if score >= 8:
                feedback = "Excellent! You covered key concepts with good explanation."
            elif score >= 5:
                feedback = "Good answer! Add a real example to make it stronger."
            else:
                feedback = "Needs improvement. Try to include key terms and explain with an example."

            st.session_state.score += score
            st.session_state.history.append((q_text, ans, feedback, score, matched, keywords))
            st.session_state.q_index += 1
            st.rerun()

else:
    st.balloons()
    total = len(st.session_state.questions) * 10
    percent = (st.session_state.score / total) * 100

    st.markdown(f"""
    <div class="title-box">
        <h1>🎉 Interview Completed!</h1>
        <p>{name} - Final Score: {st.session_state.score} / {total} ({percent:.0f}%)</p>
    </div>
    """, unsafe_allow_html=True)

    if percent >= 80:
        st.success("🏆 **Verdict: SELECTED!** You are interview-ready!")
    elif percent >= 50:
        st.info("👍 **Verdict: GOOD!** A little more practice and you will be selected.")
    else:
        st.warning("📚 **Verdict: KEEP PRACTICING.** Practice 1 interview daily.")

    st.markdown("### 📋 Detailed Report")
    for q, a, f, s, matched, keywords in st.session_state.history:
        with st.expander(f"{q}  —  Score: {s}/10"):
            st.write(f"**Your Answer:** {a}")
            st.write(f"**AI Feedback:** {f}")
            st.write(f"**Keywords Matched:** {matched}/{len(keywords)}")

    if st.button("Start New Interview 🔄", use_container_width=True):
        st.session_state.started = False
        st.rerun()

st.markdown("<br><hr><p style='text-align:center;color:#94A3B8;'>© 2025 SmartPrep - AI Interviewer | Built by Irine Jeba</p>", unsafe_allow_html=True)
