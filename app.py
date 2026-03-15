import streamlit as st
import json
import random
import networkx as nx
import matplotlib.pyplot as plt

from word_processor import get_random_word
from question_generator import generate_question
from validation import validate_question
from pos_morphology import generate_morphological_forms


# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Lexifyd Tamil Polysemy Game",
    page_icon="🧠",
    layout="wide"
)

# -----------------------------
# PROFESSIONAL UI STYLE
# -----------------------------
st.markdown("""
<style>

.main {
background-color:#0e1117;
color:white;
}

.card{
background-color:#1c1f26;
padding:20px;
border-radius:12px;
box-shadow:0px 4px 15px rgba(0,0,0,0.4);
margin-bottom:15px;
}

.metric{
font-size:28px;
font-weight:bold;
color:#00e5ff;
}

.badge{
background-color:#00c853;
padding:6px 12px;
border-radius:8px;
font-size:14px;
}

.optionbox{
background-color:#ffffff;
color:#000000;
padding:10px;
border-radius:8px;
}

.sidebar .sidebar-content{
background-color:#111827;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# LOAD DATASET
# -----------------------------
def load_dataset():
    with open("dataset/sample_dataset.json", encoding="utf-8") as f:
        return json.load(f)

dataset = load_dataset()


# -----------------------------
# DATASET QUESTION
# -----------------------------
def get_dataset_question():

    q = random.choice(dataset)

    correct = q["correct_answer"]

    options = generate_morphological_forms(correct)

    if len(options) < 4:
        options = options + [correct]*(4-len(options))

    options = options[:4]

    random.shuffle(options)

    return {
        "word": q["input_word"],
        "sentence": q["generated_challenge"],
        "options": options,
        "answer": correct,
        "context": q["identified_context"]
    }


# -----------------------------
# SESSION VARIABLES
# -----------------------------
if "score" not in st.session_state:
    st.session_state.score = 0

if "total" not in st.session_state:
    st.session_state.total = 0

if "current_q" not in st.session_state:
    st.session_state.current_q = None

if "ai_output" not in st.session_state:
    st.session_state.ai_output = None


# -----------------------------
# SIDEBAR DASHBOARD
# -----------------------------
st.sidebar.title("📊 Dashboard")

st.sidebar.write("### Player Stats")

st.sidebar.metric("Score", st.session_state.score)
st.sidebar.metric("Questions", st.session_state.total)

if st.session_state.total > 0:
    acc = (st.session_state.score / st.session_state.total) * 100
else:
    acc = 0

st.sidebar.metric("Accuracy", f"{round(acc,2)} %")


# -----------------------------
# BADGE SYSTEM
# -----------------------------
badge = "Beginner"

if st.session_state.score >= 10:
    badge = "Tamil Master 🏆"
elif st.session_state.score >= 5:
    badge = "Polysemy Explorer ⭐"
elif st.session_state.score >= 3:
    badge = "Word Learner 📘"

st.sidebar.write("### Badge")
st.sidebar.success(badge)


# -----------------------------
# HEADER
# -----------------------------
st.title("🧠 Lexifyd: Context-Aware Tamil Polysemy Game")

st.write(
"AI powered Tamil word intelligence platform that challenges your understanding of **polysemy words through context**."
)


# -----------------------------
# GENERATE CHALLENGE
# -----------------------------
if st.button("🚀 Generate New Challenge"):

    word = get_random_word()

    llm_output = generate_question(word)

    if isinstance(llm_output, str) and validate_question(llm_output):

        st.session_state.ai_output = llm_output
        st.session_state.current_q = None

    else:

        q = get_dataset_question()

        st.session_state.current_q = q
        st.session_state.ai_output = None


# -----------------------------
# AI GENERATED OUTPUT
# -----------------------------
if st.session_state.ai_output:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🤖 AI Generated Challenge")

    st.code(st.session_state.ai_output)

    st.markdown('</div>', unsafe_allow_html=True)


# -----------------------------
# DATASET QUESTION PANEL
# -----------------------------
if st.session_state.current_q:

    q = st.session_state.current_q

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("📚 Word")
    st.write(q["word"])

    st.write("**Context:**", q["context"])

    forms = generate_morphological_forms(q["word"])

    if forms:
        st.write("Morphological Variations:", ", ".join(forms))

    st.subheader("🧩 Sentence Challenge")

    st.write(q["sentence"])

    selected = st.radio(
        "Choose the correct meaning:",
        q["options"]
    )

    if st.button("Submit Answer"):

        st.session_state.total += 1

        if selected == q["answer"]:

            st.success("✅ Correct! Excellent contextual understanding.")
            st.session_state.score += 1

        else:

            st.error("❌ Incorrect answer")

            st.info(f"Correct Answer: {q['answer']}")

    st.markdown('</div>', unsafe_allow_html=True)


# -----------------------------
# PERFORMANCE ANALYTICS
# -----------------------------
st.subheader("📈 Learning Analytics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Score", st.session_state.score)

with col2:
    st.metric("Total Questions", st.session_state.total)

with col3:
    st.metric("Accuracy", f"{round(acc,2)}%")


# -----------------------------
# SEMANTIC GRAPH VISUALIZATION
# -----------------------------
st.subheader("🕸 Semantic Word Network")

if st.button("Show Semantic Graph"):

    word = get_random_word()

    meanings = [
        "Meaning 1",
        "Meaning 2",
        "Meaning 3"
    ]

    G = nx.Graph()

    for m in meanings:
        G.add_edge(word, m)

    fig = plt.figure()

    nx.draw(
        G,
        with_labels=True,
        node_size=2500,
        font_size=10
    )

    st.pyplot(fig)