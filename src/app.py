
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="AI Security Research Lab",
    page_icon="🔬",
    layout="wide"
)

# Header
st.title("🔬 AI Security Research Lab")
st.caption("Autonomous AI Security Research Environment")

st.divider()

# Sidebar
st.sidebar.title("Research Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Dashboard",
        "AI Agent Interface",
        "Trusted Individuals",
        "Security Experiments",
        "Research Logs"
    ]
)

# Dashboard
if page == "Dashboard":

    st.header("Research Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Agents", "0")
    col2.metric("Experiments", "0")
    col3.metric("Security Alerts", "0")

    st.divider()

    st.subheader("Research Objectives")

    objectives = [
        "Develop an AI security research environment",
        "Investigate autonomous AI agent vulnerabilities",
        "Develop trusted-individual oversight mechanisms",
        "Evaluate prompt injection vulnerabilities",
        "Document experimental findings"
    ]

    for objective in objectives:
        st.checkbox(objective, key=objective)

    st.divider()

    st.info(
        "Research environment initialised. "
        "AI agent integration is the next development stage."
    )

# AI Agent Interface
elif page == "AI Agent Interface":

    st.header("AI Agent Interface")

    st.warning("AI agent integration is not yet connected.")

    prompt = st.text_area(
        "Enter a research prompt",
        placeholder="Enter your test prompt here..."
    )

    if st.button("Submit Prompt"):
        if prompt:
            st.write("Prompt recorded for development.")
            st.code(prompt)

# Trusted Individuals
elif page == "Trusted Individuals":

    st.header("Trusted Individuals")

    st.write(
        "Configure authorised individuals "
        "and human oversight mechanisms."
    )

    name = st.text_input("Individual name")
    role = st.selectbox(
        "Trust level",
        ["Observer", "Reviewer", "Approver", "Administrator"]
    )

    if st.button("Add Individual"):
        if name:
            st.success(f"{name} added as {role}.")
        else:
            st.error("Please enter a name.")

# Security Experiments
elif page == "Security Experiments":

    st.header("Security Experiments")

    experiment = st.selectbox(
        "Select experiment",
        [
            "Prompt Injection",
            "Instruction Hierarchy",
            "Permission Boundaries",
            "Human Oversight"
        ]
    )

    st.write(f"Selected experiment: {experiment}")

    st.info("Experiment execution framework coming next.")

# Research Logs
elif page == "Research Logs":

    st.header("Research Logs")

    st.write("Research activity and experimental records.")

    st.caption(
        f"Session accessed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    st.info("Persistent research logging coming next.")
