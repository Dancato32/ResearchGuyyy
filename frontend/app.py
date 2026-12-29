import streamlit as st

from agent.brain import start_research


st.set_page_config(
    page_title="ResearchMate AI",
    page_icon="🔬",
    layout="wide"
)

st.title("ResearchMate AI")
st.write("Your personal AI research assistant.")

st.divider()

topic = st.text_input(
    "What would you like to research?",
    placeholder="Example: Artificial Intelligence in Education"
)

if st.button("Start Research", type="primary"):

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        with st.spinner("ResearchMate is working..."):

            state = start_research(topic.strip())

        st.success("Research completed!")

        st.subheader("Research Questions")

        for number, question in enumerate(
            state.questions,
            start=1
        ):
            st.write(f"{number}. {question}")

        st.subheader("Research Report")

        st.text(state.report)

        st.info(
            "This version uses simulated research data. "
            "Its findings have not been verified against real sources."
        )