import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
import random
import json

st.set_page_config(page_title="AI Interview Preparation System", layout="wide")

with open("questions.json", "r") as file:
    question_bank = json.load(file)

st.sidebar.title("AI Interview Preparation")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Student Profile",
        "Skill Assessment",
        "Dashboard",
        "AI Roadmap",
        "Interview Questions",
        "Progress Tracker"
    ]
)

if "scores" not in st.session_state:
    st.session_state.scores = {}

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "role" not in st.session_state:
    st.session_state.role = ""

if menu == "Home":
    st.title("🤖 AI Interview Preparation")
    st.markdown("""
### Crack Technical Interviews with AI Powered Analysis

Analyze your coding skills, detect weak areas,
generate interview questions and build a smart roadmap.
""")

    c1, c2, c3 = st.columns(3)
    c1.metric("Students Practicing", "100+")
    c2.metric("Questions", "500+")
    c3.metric("Success Rate", "87%")

    st.divider()

    a, b = st.columns(2)
    with a:
        st.info("📊 Skill Assessment")
        st.info("⚠ Weak Topic Detection")
        st.info("🛣 AI Learning Roadmap")
    with b:
        st.info("💡 Interview Questions")
        st.info("📈 Progress Tracking")
        st.info("🧠 AI Readiness Prediction")

elif menu == "Student Profile":
    st.title("👨‍🎓 Student Profile")

    name = st.text_input("Name")

    role = st.selectbox("Preferred Role", [
        "Frontend Developer",
        "Backend Developer",
        "Full Stack Developer",
        "Data Scientist",
        "Data Analyst",
        "AI/ML Engineer"
    ])

    st.selectbox("Branch", ["BCA", "MCA", "BSc(IT)", "MSc(IT)", "BTech"])
    st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "Final Year"])

    if st.button("Save Profile"):
        st.session_state.student_name = name
        st.session_state.role = role
        st.success("Profile Saved Successfully!")

elif menu == "Skill Assessment":

    st.title("📊 Skill Assessment")

    arrays = st.slider("Arrays", 0, 100, 50)
    linked = st.slider("Linked List", 0, 100, 50)
    stack = st.slider("Stack", 0, 100, 50)
    recursion = st.slider("Recursion", 0, 100, 50)
    trees = st.slider("Trees", 0, 100, 50)
    queue = st.slider("Queue", 0, 100, 50)
    dbms = st.slider("DBMS", 0, 100, 50)
    os = st.slider("Operating System", 0, 100, 50)

    if st.button("Analyze Skills"):
        st.session_state.scores = {
            "Arrays": arrays,
            "Linked List": linked,
            "Stack": stack,
            "Recursion": recursion,
            "Trees": trees,
            "Queue": queue,
            "DBMS": dbms,
            "Operating System": os
        }
        st.success("Skill Analysis Completed")

elif menu == "Dashboard":

    st.title("📈 Dashboard")

    if not st.session_state.scores:
        st.warning("Please complete Skill Assessment first.")
    else:
        scores = st.session_state.scores

        st.write("### Student")
        st.write(f"**Name:** {st.session_state.student_name or 'Not Provided'}")
        st.write(f"**Role:** {st.session_state.role or 'Not Selected'}")

        df = pd.DataFrame({
            "Topic": list(scores.keys()),
            "Scores": list(scores.values())
        })

        avg = sum(scores.values()) / len(scores)
        weak = [k for k, v in scores.items() if v < 50]
        strong = [k for k, v in scores.items() if v >= 75]

        c1, c2, c3 = st.columns(3)
        c1.metric("Average", f"{avg:.1f}%")
        c2.metric("Weak Topics", len(weak))
        c3.metric("Strong Topics", len(strong))

        st.subheader("Topic Performance")

        fig, ax = plt.subplots(figsize=(8,4))
        ax.bar(df["Topic"], df["Scores"])
        ax.set_ylim(0,100)
        ax.set_ylabel("Score")
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig)

        st.subheader("Progress")
        for t, s in scores.items():
            st.write(f"**{t} : {s}%**")
            st.progress(s/100)

        st.subheader("Weak Topics")
        if weak:
            for i in weak:
                st.error(i)
        else:
            st.success("No Weak Topics")

        st.subheader("Strong Topics")
        if strong:
            for i in strong:
                st.success(i)

elif menu == "AI Roadmap":

    st.title("🛣 AI Learning Roadmap")

    if not st.session_state.scores:
        st.warning("Complete Skill Assessment first.")
    else:
        scores = st.session_state.scores
        weak = [k for k,v in scores.items() if v<50]

        if not weak:
            st.success("Excellent Performance!")
        else:
            for topic in weak:
                st.subheader(topic)

                if topic=="Arrays":
                    st.write("Week 1: Array Basics")
                    st.write("Week 2: Sliding Window")
                    st.write("Week 3: Prefix Sum")
                    st.write("Week 4: LeetCode Practice")

                elif topic=="Linked List":
                    st.write("Week 1: Basics")
                    st.write("Week 2: Reverse Linked List")
                    st.write("Week 3: Fast & Slow Pointer")
                    st.write("Week 4: Interview Problems")

                elif topic=="Stack":
                    st.write("Week 1: Basics")
                    st.write("Week 2: Monotonic Stack")
                    st.write("Week 3: Expression Evaluation")
                    st.write("Week 4: Practice")

                elif topic=="Queue":
                    st.write("Week 1: Basics")
                    st.write("Week 2: Circular Queue")
                    st.write("Week 3: Priority Queue")
                    st.write("Week 4: Graph Applications")

                elif topic=="Trees":
                    st.write("Week 1: Traversals")
                    st.write("Week 2: Height")
                    st.write("Week 3: BST")
                    st.write("Week 4: Practice")

                elif topic=="Recursion":
                    st.write("Week 1: Basics")
                    st.write("Week 2: Factorial")
                    st.write("Week 3: Subsets")
                    st.write("Week 4: Backtracking")

                elif topic=="DBMS":
                    st.write("Week 1: SQL")
                    st.write("Week 2: Joins")
                    st.write("Week 3: Normalization")
                    st.write("Week 4: Transactions")

                elif topic=="Operating System":
                    st.write("Week 1: Process")
                    st.write("Week 2: Scheduling")
                    st.write("Week 3: Deadlock")
                    st.write("Week 4: Memory Management")

elif menu == "Interview Questions":

    st.title("💡 Interview Question Generator")

    # Get all topics from the JSON
    topics = [item["topic"] for item in question_bank]

    topic = st.selectbox("Select Topic", topics)

    difficulty = st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    if st.button("Generate Questions"):

        # Find the selected topic
        selected_topic = next(
            item for item in question_bank
            if item["topic"] == topic
        )

        questions = selected_topic["questions"]

        # If there are fewer than 3 questions, show all
        num_questions = min(3, len(questions))

        random_questions = random.sample(questions, num_questions)

        st.subheader(f"{difficulty} Level Questions")

        for i, q in enumerate(random_questions, start=1):
            st.write(f"**{i}. {q}**")

            
elif menu=="Progress Tracker":

    st.title("📈 Progress Tracker")

    if not st.session_state.scores:
        st.warning("Complete Skill Assessment first.")
    else:
        scores=st.session_state.scores

        df=pd.DataFrame({
            "Topic":list(scores.keys()),
            "Current Score":list(scores.values()),
            "Target":[100]*len(scores)
        })

        st.dataframe(df)

        avg=sum(scores.values())/len(scores)

        X=[[20],[35],[45],[55],[65],[75],[85],[95]]
        y=["Low","Low","Medium","Medium","Good","Good","Excellent","Excellent"]

        model=DecisionTreeClassifier()
        model.fit(X,y)

        pred=model.predict([[avg]])[0]

        st.subheader("Interview Readiness")
        st.success(pred)
