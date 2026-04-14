import streamlit as st
from research_runner import run_research

st.set_page_config(page_title="Retail Research AI", layout="wide")

st.title("🛍 Autonomous Retail Researcher Agent")

st.write("AI agent that researches retail industry trends automatically.")

topic = st.text_input("Enter Retail Research Topic")

if st.button("Run Research"):

    if topic:

        with st.spinner("Researching the internet..."):

            result = run_research(topic)

        st.subheader("Research Summary")

        st.markdown(result)

    else:
        st.warning("Please enter a topic.")